# core/import_resolver.py

def resolve_internal_imports(imports, module_index):
    """
    Returns:
      dict[file -> list[file]]
    """
    resolved = {}

    for imp in imports:
        source_file = imp["file"]
        module = imp["module"]

        if not module:
            continue

        if module in module_index:
            target = module_index[module]
            resolved.setdefault(source_file, set()).add(target)

    # Convert sets to sorted lists
    return {k: sorted(v) for k, v in resolved.items()}
