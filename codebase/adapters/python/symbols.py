# adapters/python/symbols.py
import ast
from pathlib import Path


def extract_symbols(tree: ast.AST, file_path: Path):
    symbols = []

    def visit(node, parent_class=None):
        # Class definition
        if isinstance(node, ast.ClassDef):
            symbols.append({
                "kind": "class",
                "name": node.name,
                "file": str(file_path),
                "location": {
                    "start_line": node.lineno,
                    "end_line": node.end_lineno or node.lineno
                }
            })

            # Visit class body with parent context
            for child in node.body:
                visit(child, parent_class=node.name)

            return

        # Function definition
        if isinstance(node, ast.FunctionDef):
            symbol = {
                "kind": "function",
                "name": node.name,
                "file": str(file_path),
                "location": {
                    "start_line": node.lineno,
                    "end_line": node.end_lineno or node.lineno
                }
            }

            # Attach parent if this is a method
            if parent_class:
                symbol["parent"] = parent_class
                symbol["is_method"] = True
            else:
                symbol["is_method"] = False

            symbols.append(symbol)

        # Continue traversal
        for child in ast.iter_child_nodes(node):
            visit(child, parent_class)

    visit(tree)
    return symbols

def extract_imports(tree: ast.AST, file_path: Path):
    imports = []

    for node in ast.walk(tree):

        # import os
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append({
                    "file": str(file_path),
                    "module": alias.name,
                    "name": None,
                    "is_relative": False
                })

        # from x import y
        elif isinstance(node, ast.ImportFrom):
            module = node.module or ""
            is_relative = node.level > 0

            for alias in node.names:
                imports.append({
                    "file": str(file_path),
                    "module": module,
                    "name": alias.name,
                    "is_relative": is_relative
                })

    return imports
