# adapters/javascript/symbols.py
from pathlib import Path


def extract_symbols(tree, file_path: Path):
    symbols = []

    def walk(node):
        # Function declarations
        if node.type == "function_declaration":
            name_node = node.child_by_field_name("name")
            if name_node:
                symbols.append({
                    "kind": "function",
                    "name": name_node.text.decode("utf8"),
                    "file": str(file_path),
                    "location": {
                        "start_line": node.start_point[0] + 1,
                        "end_line": node.end_point[0] + 1
                    }
                })

        # Class declarations
        if node.type == "class_declaration":
            name_node = node.child_by_field_name("name")
            if name_node:
                symbols.append({
                    "kind": "class",
                    "name": name_node.text.decode("utf8"),
                    "file": str(file_path),
                    "location": {
                        "start_line": node.start_point[0] + 1,
                        "end_line": node.end_point[0] + 1
                    }
                })

        for child in node.children:
            walk(child)

    walk(tree.root_node)
    return symbols
