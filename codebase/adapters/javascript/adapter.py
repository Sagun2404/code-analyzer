# glue code to convert js to ast and extract symbols
from pathlib import Path
from adapters.base import LanguageAdapter
from adapters.javascript.parser import JavaScriptParser
from adapters.javascript.symbols import extract_symbols


class JavaScriptAdapter(LanguageAdapter):
    def __init__(self):
        self.parser = JavaScriptParser()

    def can_handle(self, file_path: Path) -> bool:
        return file_path.suffix in {".js", ".ts", ".tsx"}

    def parse(self, file_path: Path):
        return self.parser.parse(file_path)

    def extract_symbols(self, ast, file_path: Path):
        return extract_symbols(ast, file_path)
