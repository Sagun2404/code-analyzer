# pipeline/adapters.py
from adapters.base import LanguageAdapter


class AdapterRegistry:
    """
    Holds all available language adapters
    and helps route files to the correct one.
    """

    def __init__(self):
        self._adapters: list[LanguageAdapter] = []

    def register(self, adapter: LanguageAdapter):
        """
        Register a language adapter.
        """
        self._adapters.append(adapter)

    def get_adapter_for_file(self, file_path):
        """
        Return the first adapter that can handle this file.
        """
        for adapter in self._adapters:
            if adapter.can_handle(file_path):
                return adapter
        return None

    def all_adapters(self):
        return self._adapters
