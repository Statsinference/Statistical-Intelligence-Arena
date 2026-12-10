"""Validate contribution files as data, without executing submitted Python."""

import argparse
import base64
import json
import os
import re
import sys
from pathlib import Path
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener


from check_real_data_definition import MAX_DEFINITION_BYTES, validate_definition as _validate_definition


MAX_MARKDOWN_BYTES = 32_768
MAX_API_BYTES = 16 * 1024 * 1024
MAX_PR_BODY_LENGTH = 65_536
TRACK_SECTIONS = {
    "simulated-dgp": ("Variables and data-generating process", "Data-generating process and estimand"),
    "real-data": ("Target estimand and reference estimate",),
}
SUBMISSION_PATH = re.compile(
    r"data-submissions/(simulated-dgp|real-data)/submissions/"
    r"(?:(?P<directory>[a-z0-9]+(?:-[a-z0-9]+)*)/)?"
    r"(?P<dataset>[a-z0-9]+(?:-[a-z0-9]+)*)\.md\Z"
)
REPOSITORY = re.compile(r"[a-zA-Z0-9-]+/[a-zA-Z0-9_.-]+\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
PLACEHOLDER = re.compile(r"\[\s*(?:todo|tbd|replace)\b", re.I)
DAG_SECTION = "DAG and identification"
CAUSAL_DOMAINS = frozenset({"ate", "cate", "mediation", "iv", "proximal", "did", "synthetic_control"})
PRIMARY_DOMAIN = re.compile(r" {0,3}[-*][ \t]+\*\*Primary domain\.?\*\*[ \t]*(.*)", re.I)
VARIABLES_SECTION = "Variables and data-generating process"
HEADING = re.compile(r" {0,3}(#{1,6})[ \t]+(.+?)\s*$")
FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")
EDGE_FIELD = re.compile(r" {0,3}-[ \t]+\*\*(DAG edges|Structural parents)\.\*\*(.*)")
NODE = r"[A-Za-z][A-Za-z0-9_]*"
DIRECTED_EDGE = re.compile(rf"({NODE})\s*->\s*({NODE})")
MERMAID_LABEL = r'[^"\[\]<>`\n]+'
MERMAID_TEXT = rf'(?:"{MERMAID_LABEL}"|{NODE})'
MERMAID_SHAPE = rf'(?:\(\(\s*{MERMAID_TEXT}\s*\)\)|\[\s*{MERMAID_TEXT}\s*\]|\(\s*{MERMAID_TEXT}\s*\))'
MERMAID_CLASS = rf'(?:[:][:][:]{NODE})?'
MERMAID_NODE = rf'({NODE})({MERMAID_SHAPE})?{MERMAID_CLASS}'
MERMAID_LINE = re.compile(rf"{MERMAID_NODE}(?:[ \t]*-->[ \t]*{MERMAID_NODE})?")
BLOCK_EDGE = re.compile(rf"({NODE})[ \t]*-->[ \t]*({NODE})")
BLOCK_ITEM = rf'(?:space(?::([1-9][0-9]*))?|({NODE})({MERMAID_SHAPE}){MERMAID_CLASS})'
BLOCK_ROW = re.compile(rf"{BLOCK_ITEM}(?:[ \t]+{BLOCK_ITEM})*")
BLOCK_CELL = re.compile(BLOCK_ITEM)
CASE_NOTATION = re.compile(r"\*\*Case file notation\.\*\*[ \t]+(.+)")
MATH_TOKEN = re.compile(rf"\\[A-Za-z]+|{NODE}")
NOISE_ID = re.compile(r"epsilon(?:_.*)?$", re.I)
PREVIEW_SECTION = "Causal design preview"


class ValidationError(ValueError):
    """A submission could not be verified."""


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, new_url):
        return None


def required_sections(track, *, legacy=False):
    if track == "real-data" and not legacy:
        return ("Dataset overview", "Origin and collection", "Data contents",
                "Sharing and available materials")
    return (
        "Research question",
        "Study design and data source",
        DAG_SECTION,
        *TRACK_SECTIONS[track],
        "Benchmark comparison",
        "Materials and access",
    )


def parse_declared_edges(value, field):
    inline = re.fullmatch(r"`([^`]+)`", value.strip())
    if not inline:
        raise ValidationError(f"Write {field} as one inline code span containing comma-separated "
                              "arrows such as `X -> Y`, or `none`.")
    contents = inline.group(1).strip()
    edges = set()
    if contents == "none":
        return edges
    for arrow in contents.split(","):
        match = DIRECTED_EDGE.fullmatch(arrow.strip())
        if not match:
            raise ValidationError(f"Invalid arrow in {field}. Use `X -> Y` with node IDs starting "
                                  "with a letter and containing only ASCII letters, digits, or underscores.")
        parent, child = edge = match.groups()
        if parent == child:
            raise ValidationError(f"{field} contains a self-arrow `{parent} -> {child}`.")
        if edge in edges:
            raise ValidationError(f"{field} repeats `{parent} -> {child}`.")
        edges.add(edge)
    return edges


def validate_simulated_structure(seen_structure, populated_structure, declarations, *, require_dag=False):
    if not seen_structure:
        raise ValidationError(f"Add a `### Structural equations` subsection under `{VARIABLES_SECTION}`.")
    if not populated_structure:
        raise ValidationError("Fill the Structural equations subsection with its equations or explanation.")
    if not declarations and not require_dag:
        return
    for field, location in (("DAG edges", DAG_SECTION), ("Structural parents", "Structural equations")):
        if field not in declarations:
            raise ValidationError(f"Add `- **{field}.**` under `{location}`, followed by an inline edge list.")
    dag, parents = declarations["DAG edges"], declarations["Structural parents"]
    if dag != parents:
        missing = []
        for edges, field in ((dag - parents, "Structural parents"), (parents - dag, "DAG edges")):
            if edges:
                arrows = ", ".join(f"{parent} -> {child}" for parent, child in sorted(edges))
                missing.append(f"Missing from {field}: `{arrows}`.")
        raise ValidationError("The declared edge lists must match. " + " ".join(missing))


def markdown_items(lines):
    """Yield visible text lines and fenced Mermaid/math blocks, without rendering."""
    fence = kind = ""
    block = []
    for line in lines:
        marker = FENCE.fullmatch(line)
        if fence == "$$":
            if line.rstrip().endswith("$$"):
                block.append(line.rstrip()[:-2])
                yield "math", "\n".join(block)
                fence = ""
            else:
                block.append(line)
        elif fence:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                yield kind, "\n".join(block)
                fence = ""
            else:
                block.append(line)
        elif marker:
            fence, kind = marker[1], marker[2].strip()
            kind = kind if kind in ("math", "mermaid") else "code"
            block = []
        elif re.match(r" {0,3}\$\$", line):
            content = line.strip()[2:]
            if content.endswith("$$"):
                yield "math", content[:-2]
            else:
                fence, block = "$$", [content]
        else:
            yield "text", line
    if fence:
        raise ValidationError("Close the Markdown diagram and Structural equations blocks with matching delimiters.")


def declares_causal_domain(lines):
    in_research_question = False
    for kind, value in markdown_items(lines):
        if kind != "text":
            continue
        if heading := HEADING.fullmatch(value):
            if len(heading[1]) <= 2:
                title = re.sub(r"\s+#+$", "", heading[2])
                in_research_question = heading[1] == "##" and title == "Research question"
        if in_research_question and (field := PRIMARY_DOMAIN.fullmatch(value)):
            if field[1].strip().strip("`").casefold() in CAUSAL_DOMAINS:
                return True
    return False


def check_dag_node(node, shape):
    label = None
    if shape:
        for opening, closing in (('[', ']'), ('((', '))'), ('(', ')')):
            if shape.startswith(opening) and shape.endswith(closing):
                label = shape[len(opening):-len(closing)].strip().strip('"')
                break
    if NOISE_ID.fullmatch(node) or (label and label.lower().endswith("(noise)")):
        raise ValidationError("Keep noise terms in Structural equations and omit them from the DAG.")
    if label and label != node and not re.fullmatch(rf"{node} \([^()]+\)", label):
        raise ValidationError("Use the same variable ID in each Mermaid DAG label, such as 'X'.")


def dag_graph_lines(graph):
    """Extract graph statements; presentation settings do not affect edge comparison."""
    lines = [line.strip() for line in graph.splitlines() if line.strip()]
    if lines and lines[0] == "---":
        try:
            end = lines.index("---", 1)
        except ValueError as exc:
            raise ValidationError("Close the Mermaid DAG configuration with '---'.") from exc
        lines = lines[end + 1:]
    # Mermaid init directives, like YAML frontmatter, configure presentation.
    lines = re.sub(r"%%\{.*?\}%%", "", "\n".join(lines), flags=re.S).splitlines()
    result = []
    for line in lines:
        start, quoted = 0, False
        for index, char in enumerate(line):
            if char == '"':
                quoted = not quoted
            elif not quoted and line[index:index + 2] == "%%":
                line = line[:index]
                break
            elif not quoted and char == ";":
                result.append(line[start:index].strip())
                start = index + 1
        result.append(line[start:].strip())
    return [line for line in result if line and not re.match(r"(?:classDef|class|style|linkStyle)\s", line)]


def parse_dag_grid(lines):
    columns = re.fullmatch(r"columns ([1-9][0-9]*)", lines[0]) if lines else None
    if not columns:
        raise ValidationError("Start the Mermaid DAG grid with a column count, such as 'columns 5'.")
    columns = int(columns[1])
    nodes, edges = set(), set()
    for line in lines[1:]:
        if edge := BLOCK_EDGE.fullmatch(line):
            edges.add(edge.groups())
            continue
        if edges or not BLOCK_ROW.fullmatch(line):
            raise ValidationError("In the Mermaid DAG grid, place each node or spacer before the arrow list.")
        width = 0
        for cell in BLOCK_CELL.finditer(line):
            span, node, label = cell.groups()
            width += int(span or 1)
            if node:
                check_dag_node(node, label)
                if node in nodes:
                    raise ValidationError("Declare each Mermaid DAG node once in the grid.")
                nodes.add(node)
        if width != columns:
            raise ValidationError("Fill the declared columns in every Mermaid DAG grid row with nodes or spacers.")
    if not nodes or any(parent not in nodes or child not in nodes for parent, child in edges):
        raise ValidationError("Declare at least one Mermaid DAG node and declare both endpoints of every arrow.")
    return edges


def parse_preview_dag(graph):
    lines = dag_graph_lines(graph)
    if lines and lines[0] == "block-beta":
        return parse_dag_grid(lines[1:])
    if not lines or not re.fullmatch(r"(?:flowchart|graph)\s+(?:LR|RL|TD|TB|BT)", lines[0]):
        raise ValidationError("Start the Mermaid DAG with 'block-beta' or a flowchart direction.")
    edges = set()
    has_node = False
    for line in lines[1:]:
        match = MERMAID_LINE.fullmatch(line)
        if not match:
            raise ValidationError("Use one Mermaid DAG edge per line such as `X --> Y`, or a standalone node.")
        parent, parent_label, child, child_label = match.groups()
        check_dag_node(parent, parent_label)
        if child:
            check_dag_node(child, child_label)
        has_node = True
        if child:
            edges.add((parent, child))
    if not has_node:
        raise ValidationError("Include at least one variable in the Mermaid DAG.")
    return edges


def translate_case_notation(edges, equations, aliases):
    """Project existing notation onto the PR's convention without changing the equations."""
    renames = dict(aliases)
    case_symbols = {symbol for edge in edges for symbol in edge}
    case_symbols.update(
        token for equation in equations for token in MATH_TOKEN.findall(equation) if not token.startswith("\\")
    )
    translated = {renames.get(symbol, symbol) for symbol in case_symbols}
    if len(renames) != len(aliases) or not renames.keys() <= case_symbols or len(translated) != len(case_symbols):
        raise ValidationError("Case file notation must map existing symbols one-to-one.")

    graph = {(renames.get(parent, parent), renames.get(child, child)) for parent, child in edges}
    for noise in {parent for parent, _ in graph if NOISE_ID.fullmatch(parent)}:
        if any(child == noise for _, child in graph) or sum(parent == noise for parent, _ in graph) != 1:
            raise ValidationError("Only omit a noise source with a single outgoing edge from the DAG.")
    graph = {(parent, child) for parent, child in graph if not NOISE_ID.fullmatch(parent)}

    def math_replace(match):
        original = match[0]
        renamed = renames.get(original)
        if renamed is None:
            return original
        if NOISE_ID.fullmatch(renamed):
            _, separator, index = renamed.partition("_")
            if "_" in index:
                index = "{" + index + "}"
            return rf"\epsilon{separator}{index}"
        return renamed

    return graph, [MATH_TOKEN.sub(math_replace, equation) for equation in equations]


def validate_pr_preview(body, case_edges, structural_lines, *, require_dag=False):
    if not isinstance(body, str) or len(body) > MAX_PR_BODY_LENGTH:
        raise ValidationError("Use a Markdown PR description that contains the Causal design preview.")
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", body, flags=re.S)
    found = False
    in_preview = False
    section = None
    sections = []
    graphs, formulas = [], []
    aliases = None
    for kind, value in markdown_items(text.splitlines()):
        if kind == "text" and (heading := HEADING.fullmatch(value)):
            level, title = heading.groups()
            title = re.sub(r"\s+#+$", "", title)
            if len(level) <= 2:
                in_preview = level == "##" and title == PREVIEW_SECTION
                section = None
                if in_preview:
                    if found:
                        raise ValidationError("Include one Causal design preview in the PR description.")
                    found = True
            elif in_preview and level == "###":
                section = title
                sections.append(title)
        if in_preview and section is None and kind == "text" and (alias := CASE_NOTATION.fullmatch(value.strip())):
            if aliases is not None:
                raise ValidationError("Declare Case file notation at most once.")
            aliases = parse_declared_edges(alias[1], "Case file notation")
        if in_preview and section == "DAG" and kind == "mermaid":
            graphs.append(value)
        if in_preview and section == "Structural equations" and kind == "math":
            formulas.append(" ".join(value.split()))

    if not found:
        raise ValidationError("Add `## Causal design preview` to the PR description using the Simulated DGP PR template.")
    if require_dag and sections != ["DAG", "Structural equations"]:
        raise ValidationError("For a causal inference domain, include `### DAG` then `### Structural equations` once each.")
    if sections not in (["DAG", "Structural equations"], ["Structural equations"]):
        raise ValidationError("In the Causal design preview, include `### Structural equations` once, "
                              "optionally preceded by `### DAG`.")
    if len(graphs) > 1:
        raise ValidationError("Include at most one visible Mermaid block under the PR preview DAG heading.")
    if require_dag and not graphs:
        raise ValidationError("For a causal inference domain, include one visible Mermaid block under the PR preview DAG heading.")
    graph_edges = parse_preview_dag(graphs[0]) if graphs else None
    if graph_edges is not None and case_edges is None:
        raise ValidationError("When including a preview DAG, declare both DAG edges and Structural parents in the Case file.")
    expected = [" ".join(value.split()) for kind, value in markdown_items(structural_lines) if kind == "math"]
    if not expected or not all(expected):
        raise ValidationError("Write the Case file Structural equations in nonempty display math blocks.")
    if aliases:
        case_edges, expected = translate_case_notation(case_edges or set(), expected, aliases)
    if graph_edges is not None and graph_edges != case_edges:
        missing = ", ".join(f"{src} -> {dst}" for src, dst in sorted(case_edges - graph_edges))
        extra = ", ".join(f"{src} -> {dst}" for src, dst in sorted(graph_edges - case_edges))
        raise ValidationError("The PR preview DAG must match the Case file DAG. "
                              f"Missing arrows: `{missing or 'none'}`. Extra arrows: `{extra or 'none'}`.")
    if formulas != expected:
        raise ValidationError("Copy every display math block from the Case file Structural equations into the PR preview, "
                              "in the same order and with the same math content.")


def validate_markdown(raw, track, *, pr_body=None, allow_legacy=True):
    if len(raw) > MAX_MARKDOWN_BYTES:
        raise ValidationError("Use a Markdown summary of at most 32 KiB.")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise ValidationError("Save the proposal as UTF-8 Markdown.") from exc
    if any(ord(ch) < 32 and ch not in "\t\r\n" for ch in text):
        raise ValidationError("The proposal contains a non-text control character.")

    # Ignore hidden comments and headings inside fenced blocks. Fence contents can
    # still supply section text, such as a Mermaid DAG.
    text = re.sub(r"<!--.*?(?:-->|\Z)", "", text, flags=re.S)
    if PLACEHOLDER.search(text):
        raise ValidationError("Replace every [TODO: ...] placeholder before submitting.")
    lines = text.splitlines()
    first = next((line.strip() for line in lines if line.strip()), "")
    if not re.fullmatch(r"#\s+\S.*", first):
        raise ValidationError("Start the proposal with a Markdown H1 title (# Title).")

    require_dag = track == "simulated-dgp" and declares_causal_domain(lines)

    # Preserve existing six-section cases; new entries use the dataset schema.
    legacy = False
    if track == "real-data" and allow_legacy:
        visible_h2 = []
        for kind, value in markdown_items(lines):
            heading = HEADING.fullmatch(value) if kind == "text" else None
            if heading and heading[1] == "##":
                visible_h2.append(re.sub(r"\s+#+$", "", heading[2]))
        legacy = "Research question" in visible_h2 and "Dataset overview" not in visible_h2
    required = required_sections(track, legacy=legacy)
    populated = dict.fromkeys(required, False)
    seen = []
    current = None
    fence = ""
    title_count = 0
    simulated = track == "simulated-dgp"
    in_structure = seen_structure = populated_structure = False
    structure_start, structure_end = 0, len(lines)
    math_fence = False
    declarations = {}
    for index, line in enumerate(lines):
        marker = FENCE.fullmatch(line)
        if marker:
            run, suffix = marker.groups()
            if not fence:
                fence = run
                math_fence = in_structure and suffix.strip() == "math"
                continue
            if run.startswith(fence) and not suffix.strip():
                fence = ""
                math_fence = False
                continue
        if not fence and not line.startswith(("    ", "\t")):
            heading = HEADING.fullmatch(line)
            if heading:
                level, title = heading.groups()
                title = re.sub(r"\s+#+$", "", title)
                if len(level) <= 2:
                    if in_structure:
                        structure_end = index
                    if level == "#":
                        title_count += 1
                    current = title if level == "##" and title in required else None
                    if current:
                        seen.append(current)
                    in_structure = False
                    continue
                if simulated:
                    if level == "###":
                        if in_structure:
                            structure_end = index
                        in_structure = current == VARIABLES_SECTION and title == "Structural equations"
                        if in_structure:
                            if seen_structure:
                                raise ValidationError("Use the Structural equations subsection once.")
                            seen_structure = True
                            structure_start = index + 1
                    continue
            if simulated:
                declared = EDGE_FIELD.fullmatch(line)
                if declared:
                    field, value = declared.groups()
                    if ((field == "DAG edges" and current == DAG_SECTION)
                            or (field == "Structural parents" and in_structure)):
                        if field in declarations:
                            raise ValidationError(f"Declare {field} exactly once.")
                        declarations[field] = parse_declared_edges(value, field)
                elif in_structure and re.search(r"\w", line):
                    populated_structure = True
        elif math_fence and not (HEADING.fullmatch(line) or EDGE_FIELD.fullmatch(line)) and re.search(r"\w", line):
            populated_structure = True
        if current and re.search(r"\w", line):
            populated[current] = True
    if fence:
        raise ValidationError("Close all fenced Markdown code or diagram blocks.")
    if title_count != 1:
        raise ValidationError("Use exactly one Markdown H1 title.")
    expected_sections = [title for title in required
                         if not (simulated and not require_dag and title == DAG_SECTION and title not in seen)]
    if seen != expected_sections:
        raise ValidationError("Use each of the required section headings once, in template order. "
                              "Required headings are " + ", ".join(expected_sections) + ".")
    empty_sections = [title for title in expected_sections
                      if not populated[title] and not (simulated and not require_dag and title == DAG_SECTION)]
    if empty_sections:
        raise ValidationError("Fill the following sections. " + ", ".join(empty_sections) + ".")
    if simulated:
        validate_simulated_structure(seen_structure, populated_structure, declarations, require_dag=require_dag)
        if pr_body is not None:
            validate_pr_preview(pr_body, declarations.get("DAG edges"), lines[structure_start:structure_end],
                                require_dag=require_dag)


def in_submission_area(path, path_prefix=""):
    normalized = str(path).replace("\\", "/").lower()
    if not normalized.startswith(path_prefix):
        return False
    parts = normalized.removeprefix(path_prefix).split("/")
    if parts[0] != "data-submissions":
        return False
    if "submissions" in parts[1:]:
        return True
    # Treat a proposal beside a track's guides as a submission so
    # the canonical path check can point the contributor to submissions/.
    return (
        len(parts) == 3
        and parts[1] in TRACK_SECTIONS
        and parts[2].endswith(".md")
        and parts[2] not in {"readme.md", "template.md", "example.md"}
    )


def validate_definition(raw, dataset_id):
    try:
        _validate_definition(raw, dataset_id)
    except ValueError as exc:
        raise ValidationError(str(exc)) from exc


def validate_real_package(files, dataset_id):
    expected = {f"{dataset_id}.md", "dataset.py"}
    if set(files) != expected:
        raise ValidationError("The dataset folder must contain only " + f"{dataset_id}.md and dataset.py.")
    validate_markdown(files[f"{dataset_id}.md"], "real-data", allow_legacy=False)
    validate_definition(files["dataset.py"], dataset_id)


def check_real_changes(changes, read_real_package, path_prefix):
    pattern = re.compile(re.escape(path_prefix) + r"data-submissions/real-data/submissions/"
                         r"(?P<dataset>[a-z0-9]+(?:-[a-z0-9]+)*)/(?P<file>[^/]+)\Z")
    parsed = [pattern.fullmatch(item.get("filename", "")) for item in changes]
    if not all(parsed) or len({match["dataset"] for match in parsed}) != 1:
        raise ValidationError("Use one website/data-submissions/real-data/submissions/<dataset-id>/ folder "
                              "per PR, containing <dataset-id>.md and dataset.py.")
    dataset_id = parsed[0]["dataset"]
    folder = changes[0]["filename"].rsplit("/", 1)[0]
    proposal_path = f"{folder}/{dataset_id}.md"
    if len(proposal_path.removeprefix(path_prefix)) > 180:
        raise ValidationError("Use a shorter dataset ID in the submissions path.")
    statuses = {}
    for item, match in zip(changes, parsed):
        name = match["file"]
        if name in statuses or item.get("previous_filename"):
            raise ValidationError("Update contribution files in place, without renaming them.")
        statuses[name] = item.get("status")
        if name == f"{dataset_id}.zip" and item.get("status") == "removed":
            continue  # A source definition can replace its own historical archive.
        if name not in {f"{dataset_id}.md", "dataset.py"} or item.get("status") not in {"added", "modified"}:
            raise ValidationError("Include only the proposal and dataset.py; remove an old matching ZIP when migrating.")
    if not {f"{dataset_id}.md", "dataset.py"}.intersection(statuses):
        raise ValidationError("Update the proposal or dataset.py in this contribution.")
    if statuses.get(f"{dataset_id}.md") == "added" and "dataset.py" not in statuses:
        raise ValidationError("A new proposal must include dataset.py in the same PR.")
    if statuses.get("dataset.py") == "added" and f"{dataset_id}.md" not in statuses:
        raise ValidationError("Include the proposal when introducing dataset.py.")
    if read_real_package is None:
        raise ValidationError("The checker must inspect both source files at the PR head.")
    validate_real_package(read_real_package(proposal_path, changes), dataset_id)
    return True


def check_changes(changes, read_markdown, *, path_prefix="", pr_body=None, read_real_package=None):
    generated = tuple(path_prefix + f"data-submissions/real-data/{name}/"
                      for name in ("raw-cache", "data-warehouse"))
    if any(file.get("status") != "removed" and file.get("filename", "").startswith(generated) for file in changes):
        raise ValidationError("Downloaded caches and generated data packages stay local; submit the proposal and dataset.py.")
    touched = any(
        in_submission_area(file.get(field, ""), path_prefix)
        for file in changes for field in ("filename", "previous_filename")
    )
    if not touched:
        return False
    if any(file.get(field, "").startswith(path_prefix + "data-submissions/real-data/submissions/")
           for file in changes for field in ("filename", "previous_filename")):
        return check_real_changes(changes, read_real_package, path_prefix)
    if len(changes) != 1:
        raise ValidationError("A contribution PR should add or update exactly one proposal Markdown file.")
    file = changes[0]
    filename = file.get("filename", "")
    relative = filename.removeprefix(path_prefix) if filename.startswith(path_prefix) else ""
    match = SUBMISSION_PATH.fullmatch(relative)
    if not match or len(relative) > 180 or match.group(1) != "simulated-dgp" or match.group("directory"):
        raise ValidationError(f"Use {path_prefix}data-submissions/<track>/submissions/ with "
                              "<dataset-id>/<dataset-id>.md for real data or <dataset-id>.md for simulations.")
    if file.get("status") not in ("added", "modified") or file.get("previous_filename"):
        raise ValidationError("Add or update one proposal in place.")
    validate_markdown(read_markdown(file), match.group(1), pr_body=pr_body)
    return True


def get_api(token):
    opener = build_opener(NoRedirects())

    def get(path):
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "StatArena-data-check"}
        if token:
            headers["Authorization"] = f"Bearer {token}"
        request = Request(f"https://api.github.com/{path}", headers=headers)
        with opener.open(request, timeout=15) as response:
            data = response.read(MAX_API_BYTES + 1)
        if len(data) > MAX_API_BYTES:
            raise ValidationError("Could not inspect the full GitHub API response.")
        return json.loads(data)

    return get


def repository_name(value):
    if not isinstance(value, str) or not REPOSITORY.fullmatch(value) or value.split("/")[1] in (".", ".."):
        raise ValidationError("Could not verify the pull request repository.")
    return value


def object_sha(value):
    if not isinstance(value, str) or not SHA.fullmatch(value):
        raise ValidationError("Could not verify the immutable Git object ID.")
    return value


def read_git_entry(api, repository, head_sha, file):
    # Inspect immutable tree entries without checking out or executing PR files.
    commit = api(f"repos/{repository}/git/commits/{head_sha}")
    tree_sha = object_sha(commit["tree"]["sha"])
    parts = file["filename"].split("/")
    for index, part in enumerate(parts):
        tree = api(f"repos/{repository}/git/trees/{tree_sha}")
        if tree.get("truncated"):
            raise ValidationError("Could not inspect the full Git tree.")
        entry = next((item for item in tree["tree"] if item["path"] == part), None)
        last = index == len(parts) - 1
        expected = ("blob", "100644") if last else ("tree", "040000")
        if entry is None or (entry.get("type"), entry.get("mode")) != expected:
            raise ValidationError("Contribution files must be regular, non-executable files.")
        tree_sha = object_sha(entry["sha"])

    if tree_sha != object_sha(file["sha"]):
        raise ValidationError("A contribution file changed during this check. Check the latest run.")
    return entry


def check_local_package(path, *, repository_root=None):
    root = Path(repository_root) if repository_root is not None else Path(__file__).resolve().parents[2]
    path = Path(path)
    path = path.parent.resolve() / path.name
    try:
        relative = path.relative_to(root.resolve()).as_posix()
    except ValueError:
        relative = ""
    relative_filename = relative.removeprefix("website/")
    match = SUBMISSION_PATH.fullmatch(relative_filename)
    if (not relative.startswith("website/") or not match or match.group(1) != "real-data"
            or match.group("directory") != match.group("dataset") or len(relative_filename) > 180):
        raise ValidationError("Use website/data-submissions/real-data/submissions/<dataset-id>/<dataset-id>.md; "
                              "the folder and proposal names must match.")
    expected = {path.name, "dataset.py"}
    entries = {item.name: item for item in path.parent.iterdir() if item.name not in {"__pycache__", ".DS_Store"}}
    if set(entries) != expected:
        raise ValidationError("The dataset folder must contain only the proposal and dataset.py.")
    files = {}
    for name, item in entries.items():
        if item.is_symlink() or not item.is_file() or item.stat().st_mode & 0o111:
            raise ValidationError("Contribution files must be regular, non-executable files.")
        limit = MAX_MARKDOWN_BYTES if name == path.name else MAX_DEFINITION_BYTES
        with item.open("rb") as stream:
            files[name] = stream.read(limit + 1)
    validate_real_package(files, match.group("dataset"))


def read_git_blob(api, repository, entry, *, limit):
    tree_sha = object_sha(entry["sha"])
    size = entry.get("size")
    if type(size) is not int or not 0 < size <= limit:
        raise ValidationError(f"Contribution file must be nonempty and at most {limit // 1024} KiB.")
    blob = api(f"repos/{repository}/git/blobs/{tree_sha}")
    if blob.get("encoding") != "base64" or blob.get("sha") != tree_sha:
        raise ValidationError("Could not verify the contribution file contents.")
    try:
        raw = base64.b64decode(re.sub(r"\s+", "", blob["content"]), validate=True)
    except ValueError as exc:
        raise ValidationError("Could not decode the contribution file contents.") from exc
    if len(raw) != size or len(raw) > limit:
        raise ValidationError("Contribution file size disagrees with its Git metadata.")
    return raw


def read_git_markdown(api, repository, head_sha, file):
    return read_git_blob(api, repository, read_git_entry(api, repository, head_sha, file), limit=MAX_MARKDOWN_BYTES)


def read_git_real_package(api, repository, head_sha, proposal_path, changes):
    commit = api(f"repos/{repository}/git/commits/{head_sha}")
    tree_sha = object_sha(commit["tree"]["sha"])
    folder, proposal_name = proposal_path.rsplit("/", 1)
    for part in folder.split("/"):
        tree = api(f"repos/{repository}/git/trees/{tree_sha}")
        if tree.get("truncated"):
            raise ValidationError("Could not inspect the full Git tree.")
        entry = next((item for item in tree["tree"] if item["path"] == part), None)
        if entry is None or (entry.get("type"), entry.get("mode")) != ("tree", "040000"):
            raise ValidationError("Use regular directories for submissions.")
        tree_sha = object_sha(entry["sha"])
    tree = api(f"repos/{repository}/git/trees/{tree_sha}")
    if tree.get("truncated"):
        raise ValidationError("Could not inspect the full dataset folder.")
    entries = tree["tree"]
    if len(entries) != 2 or {entry["path"] for entry in entries} != {proposal_name, "dataset.py"}:
        raise ValidationError("The PR head dataset folder must contain only the proposal and dataset.py.")
    changed = {item["filename"]: item for item in changes}
    files = {}
    for entry in entries:
        if (entry.get("type"), entry.get("mode")) != ("blob", "100644"):
            raise ValidationError("Contribution files must be regular, non-executable files.")
        path = f"{folder}/{entry['path']}"
        if path in changed and object_sha(changed[path]["sha"]) != object_sha(entry["sha"]):
            raise ValidationError("A contribution file changed during this check. Check the latest run.")
        limit = MAX_MARKDOWN_BYTES if entry["path"] == proposal_name else MAX_DEFINITION_BYTES
        files[entry["path"]] = read_git_blob(api, repository, entry, limit=limit)
    return files


def check_pull_request(event, api, *, path_prefix="", require_preview=False):
    repository = repository_name(event["repository"]["full_name"])
    number = event["number"]
    if type(number) is not int or number <= 0:
        raise ValidationError("Could not verify the pull request number.")
    head = event["pull_request"]["head"]
    head_sha = object_sha(head["sha"])
    endpoint = f"repos/{repository}/pulls/{number}"
    current = api(endpoint)
    if current["head"]["sha"] != head_sha:
        raise ValidationError("A newer revision superseded this check. Check the latest run.")
    changed_count = current["changed_files"]
    if type(changed_count) is not int or not 0 <= changed_count <= 3000:
        raise ValidationError("Could not inspect every changed file in the pull request.")
    changes = []
    for page in range(1, (changed_count + 99) // 100 + 1):
        response = api(f"{endpoint}/files?per_page=100&page={page}")
        changes.extend(response)
    latest = api(endpoint)
    if len(changes) != changed_count or latest["head"]["sha"] != head_sha:
        raise ValidationError("The list of changed files changed during this check. Check the latest run.")
    # PR head objects from external forks are addressable through the destination
    # repository, keeping API calls within the job token's repository scope.
    return check_changes(
        changes, lambda file: read_git_markdown(api, repository, head_sha, file), path_prefix=path_prefix,
        pr_body=(latest.get("body") or "") if require_preview else None,
        read_real_package=lambda proposal, changes: read_git_real_package(api, repository, head_sha, proposal, changes),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local-file", type=Path, help="Check a local proposal against its track template")
    parser.add_argument("--check-package", action="store_true",
                        help="Also check the real-data folder and dataset.py declarations without executing code")
    parser.add_argument("--pr-body-file", type=Path, help="Also check a local simulated DGP PR description")
    parser.add_argument("--require-pr-preview", action="store_true", help="Require the preview in simulated DGP PRs")
    parser.add_argument("--track", choices=tuple(TRACK_SECTIONS))
    parser.add_argument("--path-prefix", choices=("website/",), default="",
                        help="Check proposal paths under website/ in the research repository.")
    args = parser.parse_args()
    if args.check_package and (not args.local_file or args.track != "real-data"):
        parser.error("--check-package requires --local-file and --track real-data")
    try:
        if args.local_file:
            if not args.track:
                parser.error("--local-file requires --track")
            if args.check_package:
                check_local_package(args.local_file)
            else:
                with args.local_file.open("rb") as stream:
                    if args.pr_body_file:
                        with args.pr_body_file.open(encoding="utf-8-sig") as body_file:
                            body = body_file.read(MAX_PR_BODY_LENGTH + 1)
                    else:
                        body = None
                    validate_markdown(stream.read(MAX_MARKDOWN_BYTES + 1), args.track, pr_body=body)
            checked = True
        else:
            if args.pr_body_file:
                parser.error("--pr-body-file requires --local-file")
            event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_bytes())
            checked = check_pull_request(event, get_api(os.environ.get("GH_TOKEN")), path_prefix=args.path_prefix,
                                         require_preview=args.require_pr_preview)
    except (ValidationError, URLError, OSError, ValueError, KeyError, TypeError) as exc:
        message = str(exc) if isinstance(exc, ValidationError) else "Could not read the pull request or proposal."
        message = "Data contribution precheck failed. " + message
        status = 1
    else:
        if args.check_package:
            message = "Proposal path, Markdown structure, and dataset.py static checks passed."
        elif args.local_file:
            message = "Markdown structure and applicable PR preview checks passed."
        else:
            message = ("Proposal path, Markdown structure, PR scope, and applicable file metadata and preview checks passed."
                       if checked else "No data proposal changed.")
        status = 0
    print(message, file=sys.stderr if status else sys.stdout)
    if summary := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary).open("a", encoding="utf-8") as stream:
            stream.write("### Data contribution precheck\n\n" + message + "\n")
    return status


if __name__ == "__main__":
    sys.exit(main())
