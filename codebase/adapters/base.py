# adapters/base.py
from abc import ABC, abstractmethod
from pathlib import Path
from typing import List, Dict, Any


class LanguageAdapter(ABC):
    """
    Base contract for all language adapters.

    Every programming language (JS, Python, Go, etc.)
    must implement this interface.
    """

    @abstractmethod
    def can_handle(self, file_path: Path) -> bool:
        """
        Return True if this adapter can handle the given file.

        Example:
        - JS adapter returns True for .js, .ts, .tsx
        - Python adapter returns True for .py
        """
        pass

    @abstractmethod
    def parse(self, file_path: Path) -> Any:
        """
        Parse the file and return an AST object.

        The AST format is language-specific,
        but the adapter owns that complexity.
        """
        pass

    @abstractmethod
    def extract_symbols(self, ast: Any, file_path: Path) -> List[Dict]:
        """
        Extract universal symbols from the AST.

        Each symbol MUST include:
        - kind (function, class, etc.)
        - name
        - file
        - location (start_line, end_line)
        """
        pass
