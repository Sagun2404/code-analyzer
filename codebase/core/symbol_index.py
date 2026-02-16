# core/symbol_index.py

def build_symbol_index(symbols):
    """
    Maps function name -> list of function symbols
    """
    index = {}

    for sym in symbols:
        if sym["kind"] != "function":
            continue

        index.setdefault(sym["name"], []).append(sym)

    return index
