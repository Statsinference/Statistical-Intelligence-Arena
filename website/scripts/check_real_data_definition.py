"""Static checks for contributed dataset.py files; never import or execute them."""

import ast
import re


MAX_DEFINITION_BYTES = 256 * 1024
REQUIRED_FIELDS = {
    "dataset_id", "version", "title", "description", "homepage", "license", "license_url",
    "citation", "download_description", "downloads", "tables",
}


def validate_definition(raw: bytes, dataset_id: str):
    if not 0 < len(raw) <= MAX_DEFINITION_BYTES:
        raise ValueError("dataset.py must be nonempty and at most 256 KiB.")
    try:
        text = raw.decode("utf-8-sig")
        tree = ast.parse(text, filename="dataset.py")
        compile(tree, "dataset.py", "exec", dont_inherit=True)
    except (UnicodeDecodeError, SyntaxError, ValueError, RecursionError) as exc:
        raise ValueError(f"dataset.py must contain valid UTF-8 Python: {exc}") from exc
    if re.search(r"\b(?:TODO|TBD)\b", text):
        raise ValueError("Complete the TODO/TBD prompts in dataset.py.")
    definitions = []
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        if any(isinstance(target, ast.Name) and target.id == "DATASET" for target in targets):
            definitions.append(node.value)
    if len(definitions) != 1 or not isinstance(definitions[0], ast.Call):
        raise ValueError("Declare DATASET = DatasetDefinition(...) once at module level.")
    call = definitions[0]
    name = call.func.id if isinstance(call.func, ast.Name) else call.func.attr if isinstance(call.func, ast.Attribute) else None
    if name != "DatasetDefinition" or call.args or any(kw.arg is None for kw in call.keywords):
        raise ValueError("Declare DATASET using DatasetDefinition with explicit keyword arguments.")
    fields = {kw.arg: kw.value for kw in call.keywords}
    missing = REQUIRED_FIELDS - fields.keys()
    if missing:
        raise ValueError("dataset.py is missing declarations: " + ", ".join(sorted(missing)))
    for key in ("dataset_id", "version"):
        if not isinstance(fields[key], ast.Constant) or not isinstance(fields[key].value, str):
            raise ValueError(f"Declare {key} as a literal string in DATASET.")
    if fields["dataset_id"].value != dataset_id:
        raise ValueError("DATASET.dataset_id must match the folder and proposal name.")
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", fields["version"].value):
        raise ValueError("DATASET.version must use major.minor.patch, such as 1.0.0.")
    readers = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
               and node.name == "read_tables"]
    if len(readers) != 1 or isinstance(readers[0], ast.AsyncFunctionDef):
        raise ValueError("Define one synchronous read_tables(paths) function at module level.")
    args = readers[0].args
    if (len(args.posonlyargs) + len(args.args) != 1 or args.vararg or args.kwarg
            or args.defaults or args.kwonlyargs):
        raise ValueError("read_tables must accept one paths argument.")
