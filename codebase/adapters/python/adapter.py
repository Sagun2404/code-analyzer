# adapters/python/adapter.py
from pathlib import Path
from adapters.base import LanguageAdapter
from adapters.python.parser import PythonParser
from adapters.python.symbols import extract_symbols, extract_imports
from core.calls import extract_calls




class PythonAdapter(LanguageAdapter):
    """
    Python language adapter using built-in AST.
    """

    def __init__(self):
        self.parser = PythonParser()

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix == ".py"

    def parse(self, file_path: Path):
        return self.parser.parse(file_path)

    def extract_symbols(self, ast_tree, file_path: Path):
        return extract_symbols(ast_tree, file_path)
   
    def extract_imports(self, ast_tree, file_path: Path):
        return extract_imports(ast_tree, file_path)
    
    def extract_calls(self, ast_tree, file_path):
        return extract_calls(ast_tree, file_path)
