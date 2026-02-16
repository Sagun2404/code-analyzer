# # core/framework_detection.py
# from core.framework import FASTAPI, DJANGO


# def detect_fastapi(imports, symbols):
#     score = 0
#     evidence = []

#     # Import signal
#     for imp in imports:
#         if imp["module"].startswith("fastapi"):
#             score += 1
#             evidence.append("fastapi import")

#     # App instance
#     for sym in symbols:
#         if sym["kind"] == "function" and sym["name"] == "FastAPI":
#             score += 1
#             evidence.append("FastAPI constructor")

#     # Route decorators
#     for sym in symbols:
#         if sym.get("decorator") in FASTAPI["decorators"]:
#             score += 1
#             evidence.append("route decorator")

#     return score, evidence


# # Django detection heuristic
# def detect_django(imports, files):
#     score = 0
#     evidence = []

#     # Import signal
#     for imp in imports:
#         if imp["module"].startswith("django"):
#             score += 1
#             evidence.append("django import")

#     # File-based signals
#     for f in files:
#         name = f["path"].split("\\")[-1]
#         if name in {"manage.py", "settings.py"}:
#             score += 2
#             evidence.append(name)

#     return score, evidence

# # Main framework detection function
# def detect_frameworks(imports, symbols, files):
#     detected = []

#     fastapi_score, fastapi_evidence = detect_fastapi(imports, symbols)
#     if fastapi_score >= 1:
#         detected.append({
#             "name": "FastAPI",
#             "confidence": min(fastapi_score / 3, 1.0),
#             "evidence": fastapi_evidence
#         })

#     django_score, django_evidence = detect_django(imports, files)
#     if django_score >= 2:
#         detected.append({
#             "name": "Django",
#             "confidence": min(django_score / 4, 1.0),
#             "evidence": django_evidence
#         })

#     return detected
