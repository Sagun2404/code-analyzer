# scanner/ignore.py
from pathlib import Path

# Directory names to skip entirely
IGNORE_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    "output",
    "node_modules",
}

# Top-level folders of THIS TOOL to exclude
IGNORE_TOP_LEVEL = {
    "adapters",
    "pipeline",
    "scanner",
    "cli",
}

# File extensions to skip
IGNORE_EXTENSIONS = {
    ".log",
    ".tmp",
}


def should_ignore(path: Path, project_root: Path) -> bool:
    """
    Decide whether a file or directory should be ignored.
    """

    # Ignore by directory name
    for part in path.parts:
        if part in IGNORE_DIRS:
            return True

    # Ignore tool's own folders (only at project root level)
    try:
        relative = path.relative_to(project_root)
        if relative.parts and relative.parts[0] in IGNORE_TOP_LEVEL:
            return True
    except ValueError:
        pass

    # Ignore by file extension
    if path.is_file() and path.suffix in IGNORE_EXTENSIONS:
        return True

    return False
