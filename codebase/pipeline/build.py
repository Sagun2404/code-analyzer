# pipeline/build.py
import json
from datetime import datetime
from pathlib import Path

from core import symbol_index
from scanner.filesystem import scan_files
from scanner.language_detection import detect_languages
from pipeline.adapters import AdapterRegistry
from adapters.python.adapter import PythonAdapter

from core.entry_points import is_python_entry_point
from core.framework_context import FrameworkContext
from core.framework_engine import detect_frameworks
from core.module_index import build_module_index
from core.import_resolver import resolve_internal_imports
from core.call_utils import find_enclosing_function
from core.symbol_index import build_symbol_index


def build_project(project_path: Path):
    # 1. Scan files
    files = scan_files(project_path)

    # 2. Detect languages (heuristic)
    languages = detect_languages(files)

    # 3. Setup adapter registry
    registry = AdapterRegistry()
    registry.register(PythonAdapter())

    # 4. Track handled files
    handled_files = []

    # 5. Collect facts
    all_symbols = []
    all_imports = []
    entry_points = []
    all_calls = []

    for f in files:
        path = Path(f["path"])
        adapter = registry.get_adapter_for_file(path)

        if not adapter:
            continue

        handled_files.append(str(path))

        ast_tree = adapter.parse(path)

        # Symbols
        symbols = adapter.extract_symbols(ast_tree, path)
        all_symbols.extend(symbols)
        symbol_index = build_symbol_index(all_symbols)

        # Entry points
        if path.suffix == ".py" and is_python_entry_point(path, ast_tree):
            entry_points.append(str(path))

        # Imports
        if hasattr(adapter, "extract_imports"):
            imports = adapter.extract_imports(ast_tree, path)
            all_imports.extend(imports)


        if hasattr(adapter, "extract_calls"):
            calls = adapter.extract_calls(ast_tree, path)
            all_calls.extend(calls)
            
    print("\n=== SYMBOL INDEX TEST ===")
    print("Functions named 'add':")
    for s in symbol_index.get("add", []):
        print(" -here", s["file"])
    print("\n=== ALL FUNCTION SYMBOLS ===")
    for sym in all_symbols:
        if sym["kind"] == "function":
         print(sym["name"], "->", sym["file"])

        
    print("\n=== SYMBOL INDEX TEST ===")
    print("Functions named 'add':")
    for s in symbol_index.get("add", []):
        print(" -", s["file"])
    print("Functions named 'add':")
    for s in symbol_index.get("add", []):
     print(" -", s["file"])
    print("\n=== CALLER TEST ===")
    for call in all_calls:
        caller = find_enclosing_function(
        all_symbols,
        call["file"],
        call["line"]
    )
    print("Call:", call)
    print("Caller:", caller["name"] if caller else None)

    # 6. Build module index (ONCE)
    module_index = build_module_index(files, project_path)
    print("\n=== MODULE INDEX ===")
    for k, v in module_index.items():
     print(k, "->", v)

    print("\n=== IMPORT MODULES ===")
    for imp in all_imports:
     print(imp["module"])


    # 7. Resolve dependencies (ONCE)
    internal_deps = resolve_internal_imports(all_imports, module_index)

    external_deps = sorted({
        imp["module"].split(".")[0]
        for imp in all_imports
        if imp["module"] not in module_index
    })

    dependencies = {
        "internal": internal_deps,
        "external": external_deps
    }

    # 8. Framework detection (optional, global)
    context = FrameworkContext(
        imports=all_imports,
        symbols=all_symbols,
        files=files,
        entry_points=entry_points,
    )

    frameworks = detect_frameworks(context)

    # 9. Final JSON output
    project_json = {
        "meta": {
            "generated_at": datetime.utcnow().isoformat(),
            "tool_version": "0.1.0"
        },
        "project": {
            "name": project_path.name,
            "type": "",
            "confidence": 0
        },
        "languages": languages,
        "files": {
            "count": len(files),
            "handled_by_adapters": handled_files
        },
        "frameworks": frameworks,
        "symbols": all_symbols,
        "entry_points": entry_points,
        "dependencies": dependencies,
        "architecture": {
            "style": "",
            "confidence": 0
        }
    }

    return json.dumps(project_json, indent=2)
