# core/module_index.py
from pathlib import Path


def build_module_index(files, project_root: Path):
    """
    Maps module paths to file paths.
    Example:
      utils.string_utils -> utils/string_utils.py
    """
    index = {}

    for f in files:
        path = Path(f["path"])

        if path.suffix != ".py":
            continue

        try:
            relative = path.relative_to(project_root)
        except ValueError:
            continue

        # Remove .py
        module_parts = list(relative.parts)
        module_parts[-1] = module_parts[-1].replace(".py", "")

        module_path = ".".join(module_parts)
        index[module_path] = str(path)

    return index
