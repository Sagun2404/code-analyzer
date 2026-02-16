# scanner/language_detection.py
EXTENSION_MAP = {
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".py": "Python",
    ".go": "Go"
}

def detect_languages(files):
    languages = set()

    for f in files:
        lang = EXTENSION_MAP.get(f["extension"])
        if lang:
            languages.add(lang)

    return sorted(languages)
