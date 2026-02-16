# core/calls.py
import ast

def extract_calls(ast_tree, file_path):
    calls = []

    for node in ast.walk(ast_tree):
        if isinstance(node, ast.Call):
            func = node.func

            # add(...)
            if isinstance(func, ast.Name):
                calls.append({
                    "file": str(file_path),
                    "name": func.id,
                    "line": node.lineno
                })

            # obj.method(...)
            elif isinstance(func, ast.Attribute):
                calls.append({
                    "file": str(file_path),
                    "name": func.attr,
                    "line": node.lineno
                })

    return calls
