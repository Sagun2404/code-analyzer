from tree_sitter import Parser
from tree_sitter_languages import get_language
from pathlib import Path


class JavaScriptParser:
    def __init__(self):
        self.parser = Parser()
        self.parser.set_language(get_language("javascript"))

    def parse(self, file_path: Path):
        source_code = file_path.read_text(encoding="utf-8", errors="ignore")
        tree = self.parser.parse(bytes(source_code, "utf8"))
        return tree