# frameworks/django.py

from core.confidence import calculate_weighted_confidence

SIGNALS = {
    "django_import": {"weight": 0.2},
    "manage_py": {"weight": 0.3},
    "settings_py": {"weight": 0.3},
    "urlpatterns": {"weight": 0.2},
}

def detect(context):
    detected = set()
    evidence = []

    # Import signal
    for imp in context.imports:
        if imp["module"].startswith("django"):
            detected.add("django_import")
            evidence.append("django import")

    # File-based signals
    for f in context.files:
        name = f["path"].split("\\")[-1]
        if name == "manage.py":
            detected.add("manage_py")
            evidence.append("manage.py")
        if name == "settings.py":
            detected.add("settings_py")
            evidence.append("settings.py")

    confidence = calculate_weighted_confidence(detected, SIGNALS)

    if confidence == 0:
        return None

    return {
        "name": "Django",
        "confidence": confidence,
        "evidence": evidence
    }
