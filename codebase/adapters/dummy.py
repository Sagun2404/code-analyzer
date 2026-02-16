# adapters/dummy.py
from pathlib import Path
from adapters.base import LanguageAdapter


class DummyAdapter(LanguageAdapter):
    """
    A fake adapter used only to test the pipeline.
    """

    def can_handle(self, file_path: Path) -> bool:
        # Pretend we handle all .txt files
        return file_path.suffix == ".txt"

    def parse(self, file_path: Path):
        return None

    def extract_symbols(self, ast, file_path: Path):
        return []
