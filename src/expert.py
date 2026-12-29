"""Expert-help recommendation logic (marketplace upsell, honestly gated)."""
from .knowledge import CATEGORIES, GENERAL


def expert_recommendation(category: str, diagnosis: dict, safety: dict,
                          progress_percent: int = 0, days_stuck: int = 0) -> dict:
    spec = CATEGORIES.get(category, GENERAL)
    reasons = []
    if diagnosis["complexity_1_to_10"] >= 7:
        reasons.append("high complexity")
    if diagnosis["impact_1_to_10"] >= 8:
        reasons.append("high impact if it goes wrong")
    if safety.get("regulated"):
        reasons.append("regulated topic needs qualified advice")
    if days_stuck >= 7 and progress_percent < 50:
        reasons.append("stuck for a week with low progress")

    recommended = bool(reasons)
    return {
        "recommended": recommended,
        "expert_type": spec["expert"] if recommended else None,
        "reasons": reasons,
        "free_first": "Try the Balanced Plan and official/public guidance first; "
                      "pay for expertise when risk, regulation, or being stuck justifies it.",
        "marketplace_note": "Illustrative product logic only. Verify credentials, scope, "
                            "and price in writing; never pay outside a protected checkout.",
    }
