# core/dependencies.py
from pathlib import Path


def build_dependency_graph(imports, project_root: Path):
    internal = {}
    external = set()

    for imp in imports:
        file = imp["file"]
        module = imp["module"]

        if not module:
            continue

        # Internal vs external heuristic
        if module.startswith("."):
            internal.setdefault(file, set()).add(module)
        else:
            external.add(module.split(".")[0])

    return {
        "internal": {k: sorted(v) for k, v in internal.items()},
        "external": sorted(external)
    }
