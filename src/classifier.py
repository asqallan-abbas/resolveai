"""Problem intake classifier (keyword scoring, fully inspectable)."""
import re
from .knowledge import CATEGORIES


def _hits(text: str, keyword: str) -> bool:
    return re.search(r"\b" + re.escape(keyword) + r"\b", text) is not None


def classify(problem: str) -> dict:
    text = (problem or "").lower()
    scores, evidence = {}, {}
    for name, spec in CATEGORIES.items():
        matched = [k for k in spec["keywords"] if _hits(text, k)]
        # Longer phrases are stronger evidence than single generic words.
        scores[name] = sum(2 if " " in k else 1 for k in matched)
        evidence[name] = matched
    best = max(scores, key=scores.get) if scores else "general"
    if scores.get(best, 0) == 0:
        return {"category": "general", "label": "General Problem",
                "confidence": 0.30, "evidence": [], "scores": scores}
    total = sum(scores.values()) or 1
    confidence = round(min(0.95, 0.45 + 0.5 * scores[best] / total), 2)
    return {"category": best, "label": CATEGORIES[best]["label"],
            "confidence": confidence, "evidence": evidence[best], "scores": scores}
