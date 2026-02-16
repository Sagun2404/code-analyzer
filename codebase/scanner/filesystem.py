# scanner/filesystem.py
from pathlib import Path
from scanner.ignore import should_ignore


def scan_files(root: Path):
    files = []

    for path in root.rglob("*"):
        if should_ignore(path, root):
            continue

        if path.is_file():
            files.append({
                "path": str(path),
                "extension": path.suffix
            })

    return files
