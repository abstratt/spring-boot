#!/usr/bin/env python3
"""
Apply Gradle 10 lazy property migrations to a project.
Reads migration-data.json and applies transformations to all matching code sites.
"""

import json
import re
import sys
import os
from pathlib import Path
from collections import defaultdict


def load_lookups(data_file):
    """Load migration data and build lookup tables."""
    with open(data_file) as f:
        data = json.load(f)

    removed_accessors = defaultdict(list)
    getter_names = defaultdict(list)
    dsl_props = defaultdict(list)

    for entry in data:
        prop = entry["property"]
        kind = entry["kind"]

        for acc in entry.get("removed_accessors", []):
            name = acc.split("(")[0]
            if name:
                removed_accessors[name].append(entry)

        getter_name = "get" + prop[0].upper() + prop[1:]
        getter_names[getter_name].append(entry)

        if kind in ("list", "set", "map"):
            dsl_props[prop].append(entry)

    return removed_accessors, getter_names, dsl_props, data


def transform_file_collection(content, prop):
    """Transform file_collection kind: setX(fc) -> x.setFrom(fc)."""
    pattern = r'(\.get' + prop + r'\(\))\.set\(([^)]+)\)'
    replacement = r'\1.setFrom(\2)'
    return re.sub(pattern, replacement, content)


def transform_list(content, prop):
    """Transform list kind: setX(list) -> x.set(list)."""
    pattern = r'(\.get' + prop + r'\(\))\.set\(([^)]+)\)'
    replacement = r'\1.set(\2)'
    return re.sub(pattern, replacement, content)


def transform_set(content, prop):
    """Transform set kind: setX(set) -> x.set(set)."""
    pattern = r'(\.get' + prop + r'\(\))\.set\(([^)]+)\)'
    replacement = r'\1.set(\2)'
    return re.sub(pattern, replacement, content)


def transform_map(content, prop):
    """Transform map kind: setX(map) -> x.set(map)."""
    pattern = r'(\.get' + prop + r'\(\))\.set\(([^)]+)\)'
    replacement = r'\1.set(\2)'
    return re.sub(pattern, replacement, content)


def transform_boolean(content, prop):
    """Transform boolean kind: setX(bool) -> x.set(bool), isX() -> x.get()."""
    # Replace setX(value) with x.set(value)
    pattern_set = r'(\.get' + prop + r'\(\))\.set\(([^)]+)\)'
    replacement_set = r'\1.set(\2)'
    content = re.sub(pattern_set, replacement_set, content)

    # Replace isX() with x.get()
    pattern_is = r'(\.get' + prop + r'\(\))\.is\(\)'
    replacement_is = r'\1.get()'
    content = re.sub(pattern_is, replacement_is, content)

    return content


def transform_scalar(content, prop):
    """Transform scalar kind: setX(value) -> x.set(value)."""
    pattern_set = r'(\.get' + prop + r'\(\))\.set\(([^)]+)\)'
    replacement_set = r'\1.set(\2)'
    return re.sub(pattern_set, replacement_set, content)


def transform_other(content, prop):
    """Transform other kind - no automatic transformation."""
    return content


def apply_all_transformations(content, data):
    """Apply all transformations from migration data."""
    for entry in data:
        kind = entry["kind"]
        prop = entry["property"]

        if kind == "file_collection":
            content = transform_file_collection(content, prop)
        elif kind == "list":
            content = transform_list(content, prop)
        elif kind == "set":
            content = transform_set(content, prop)
        elif kind == "map":
            content = transform_map(content, prop)
        elif kind == "boolean":
            content = transform_boolean(content, prop)
        elif kind == "scalar":
            content = transform_scalar(content, prop)
        elif kind == "dir":
            content = transform_scalar(content, prop)
        elif kind == "file":
            content = transform_scalar(content, prop)
        elif kind == "other":
            content = transform_other(content, prop)

    return content


def find_files(root):
    """Find all candidate files."""
    java_files = []
    dsl_files = []
    test_files = set()

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in {".gradle", "build", ".git", "node_modules", "__pycache__"}]
        for fname in filenames:
            path = Path(dirpath) / fname
            path_str = str(path)
            if fname.endswith((".gradle", ".gradle.kts")):
                dsl_files.append(path)
            elif fname.endswith((".java", ".kt", ".groovy")):
                try:
                    content = path.read_text(encoding="utf-8", errors="replace")
                    if "org.gradle" in content:
                        java_files.append(path)
                        if any(seg in path_str for seg in {"/test/", "/dockerTest/", "/integrationTest/", "/systemTest/"}):
                            test_files.add(path)
                except OSError:
                    pass

    return java_files, dsl_files, test_files


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <project-dir> [migration-data.json]")
        sys.exit(2)

    project_root = Path(sys.argv[1]).resolve()
    data_file = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).parent / "migration-data.json"

    if not project_root.is_dir():
        print(f"ERROR: {project_root} is not a directory")
        sys.exit(2)
    if not data_file.exists():
        print(f"ERROR: {data_file} not found")
        sys.exit(2)

    removed_accessors, getter_names, dsl_props, all_data = load_lookups(data_file)

    java_files, dsl_files, test_files = find_files(project_root)
    all_files = java_files + dsl_files

    print(f"Scanning {len(all_files)} candidate files...")
    print(f"    - {len(java_files)} Gradle-API Java/Kotlin/Groovy")
    print(f"    - {len(dsl_files)} DSL files")
    print(f"    - {len(test_files)} test files")

    changes_made = 0
    files_modified = []

    for path in all_files:
        try:
            content = path.read_text(encoding="utf-8", errors="replace")
            original = content
            new_content = apply_all_transformations(content, all_data)

            if new_content != original:
                path.write_text(new_content, encoding="utf-8")
                changes_made += 1
                files_modified.append(str(path.relative_to(project_root)))
                print(f"  Modified: {path.relative_to(project_root)}")

        except OSError as e:
            print(f"  Error reading {path}: {e}")

    print(f"\nTotal files modified: {changes_made}")
    if files_modified:
        print("\nModified files:")
        for f in files_modified:
            print(f"    - {f}")


if __name__ == "__main__":
    main()
