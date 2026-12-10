"""Command line entry point: python -m real_data."""

import argparse
import json
from urllib.error import URLError

from . import build_dataset, check_package, load_dataset
from .storage import DEFAULT_CACHE, DEFAULT_WAREHOUSE


def main():
    parser = argparse.ArgumentParser(description="Build, check and load source data packages.")
    commands = parser.add_subparsers(dest="command", required=True)
    build = commands.add_parser("build", help="Download sources and build a versioned package")
    build.add_argument("definition", help="Path to a reviewed dataset.py (executes Python)")
    build.add_argument("--warehouse", default=str(DEFAULT_WAREHOUSE))
    build.add_argument("--cache-dir", default=str(DEFAULT_CACHE))
    build.add_argument("--offline", action="store_true", help="Use cached sources only")
    check = commands.add_parser("check", help="Check a built package's files and tables")
    check.add_argument("package", help="Directory containing datapackage.json and build.json")
    inspect = commands.add_parser("inspect", help="Load a package and print its summary")
    inspect.add_argument("dataset_id")
    inspect.add_argument("--version", required=True)
    inspect.add_argument("--warehouse", default=str(DEFAULT_WAREHOUSE))
    args = parser.parse_args()
    try:
        if args.command == "build":
            package = build_dataset(args.definition, warehouse=args.warehouse, cache_dir=args.cache_dir, offline=args.offline)
            print(package.describe())
            print(f"Package: {package.path}")
        elif args.command == "check":
            print(json.dumps(check_package(args.package), indent=2))
        else:
            print(load_dataset(args.dataset_id, version=args.version, warehouse=args.warehouse).describe())
    except (ValueError, OSError, URLError) as exc:
        parser.exit(1, f"real_data: {exc}\n")


if __name__ == "__main__":
    main()
