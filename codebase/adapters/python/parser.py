# adapters/python/parser.py
import ast
from pathlib import Path


class PythonParser:
    """
    Parses Python source files into ASTs.
    """

    def parse(self, file_path: Path) -> ast.AST:
        source = file_path.read_text(encoding="utf-8", errors="ignore")
        return ast.parse(source)
