# frameworks/fastapi.py

from core.confidence import calculate_weighted_confidence

SIGNALS = {
    "fastapi_import": {"weight": 0.2},
    "fastapi_app": {"weight": 0.4},
    "fastapi_routes": {"weight": 0.3},
    "server_start": {"weight": 0.1},
}

def detect(context):
    detected = set()
    evidence = []

    # Import signal
    for imp in context.imports:
        if imp["module"].startswith("fastapi"):
            detected.add("fastapi_import")
            evidence.append("fastapi import")

    # App instance signal
    for sym in context.symbols:
        if sym["kind"] == "class" and sym["name"] == "FastAPI":
            detected.add("fastapi_app")
            evidence.append("FastAPI() instance")

    confidence = calculate_weighted_confidence(detected, SIGNALS)

    if confidence == 0:
        return None

    return {
        "name": "FastAPI",
        "confidence": confidence,
        "evidence": evidence
    }
