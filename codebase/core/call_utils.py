def find_enclosing_function(symbols, file, line):
    for sym in symbols:
        if sym["file"] != file:
            continue
        if sym["kind"] != "function":
            continue

        start = sym["location"]["start_line"]
        end = sym["location"]["end_line"]

        if start <= line <= end:
            return sym

    return None