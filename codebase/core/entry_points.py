#Entry point detection for Python files
import ast
from pathlib import Path


def is_python_entry_point(file_path: Path, ast_tree: ast.AST) -> bool:
    """
    Detects:
        if __name__ == "__main__":
    """
    for node in ast.walk(ast_tree):
        if isinstance(node, ast.If):
            test = node.test

            if (
                isinstance(test, ast.Compare)
                and isinstance(test.left, ast.Name)
                and test.left.id == "__name__"
                and len(test.comparators) == 1
                and isinstance(test.comparators[0], ast.Constant)
                and test.comparators[0].value == "__main__"
            ):
                return True

    return False
