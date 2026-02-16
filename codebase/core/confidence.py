# core/confidence.py

def calculate_weighted_confidence(detected_signals, signal_definitions):
    """
    detected_signals: set[str]
    signal_definitions: dict[str, {"weight": float}]
    """
    max_weight = sum(
        signal["weight"] for signal in signal_definitions.values()
    )

    if max_weight == 0:
        return 0.0

    observed_weight = sum(
        signal_definitions[s]["weight"]
        for s in detected_signals
        if s in signal_definitions
    )

    return round(min(observed_weight / max_weight, 1.0), 2)
