"""Root-cause diagnosis from category knowledge + constraint signals."""
from .knowledge import CATEGORIES, GENERAL

_SIGNALS = {
    "time_pressure": ["urgent", "today", "tomorrow", "deadline", "immediately", "asap"],
    "money_constraint": ["no money", "can't afford", "cannot afford", "cheap", "budget", "expensive"],
    "stuck": ["stuck", "tried everything", "not working", "keeps failing", "again and again"],
    "unclear": ["don't know", "do not know", "confused", "where to start", "overwhelmed"],
}


def diagnose(problem: str, category: str, context: dict | None = None) -> dict:
    context = context or {}
    spec = CATEGORIES.get(category, GENERAL)
    text = (problem or "").lower()
    signals = [name for name, words in _SIGNALS.items() if any(w in text for w in words)]

    urgency = int(context.get("urgency", 5))
    if "time_pressure" in signals:
        urgency = max(urgency, 8)
    impact = int(context.get("impact", 6))
    complexity = 4 + (2 if "stuck" in signals else 0) + (1 if "unclear" in signals else 0)
    complexity = min(10, complexity)

    return {
        "primary_root_cause": spec["root_causes"][0],
        "contributing_causes": spec["root_causes"][1:],
        "signals": signals,
        "urgency_1_to_10": max(1, min(10, urgency)),
        "impact_1_to_10": max(1, min(10, impact)),
        "complexity_1_to_10": complexity,
        "diagnosis_note": "Heuristic diagnosis from stated signals; confirm against your "
                          "real constraints before committing money or irreversible actions.",
    }
