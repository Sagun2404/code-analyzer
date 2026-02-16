# core/framework_engine.py

from frameworks import fastApi, django

PLUGINS = [
    fastApi,
    django,
]

def detect_frameworks(context):
    results = []

    for plugin in PLUGINS:
        result = plugin.detect(context)
        if result:
            results.append(result)

    return results
