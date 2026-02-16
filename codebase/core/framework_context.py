# core/framework_context.py

class FrameworkContext:
    def __init__(self, *, imports, symbols, files, entry_points):
        self.imports = imports
        self.symbols = symbols
        self.files = files
        self.entry_points = entry_points
