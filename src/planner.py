"""Three scored solution paths + recommended checklist plan."""
from .knowledge import CATEGORIES, GENERAL


def _path(name, summary, steps, cost, time, risk, effort):
    # Lower cost/time/risk/effort is better; value is a transparent weighted score.
    value = round(10 - (0.25 * cost + 0.25 * time + 0.30 * risk + 0.20 * effort), 2)
    return {"name": name, "summary": summary, "steps": steps,
            "scores_1_to_10_lower_is_better": {"cost": cost, "time": time,
                                               "risk": risk, "effort": effort},
            "value_score": value}


def solution_paths(category: str, diagnosis: dict) -> list[dict]:
    spec = CATEGORIES.get(category, GENERAL)
    first = spec["first_steps"]
    urgent = diagnosis["urgency_1_to_10"] >= 8
    complex_ = diagnosis["complexity_1_to_10"] >= 7
    paths = [
        _path("Fast Fix",
              "Stabilise the problem today with the smallest reversible actions.",
              first[:2] + ["Apply the quickest safe workaround",
                           "Re-check in 24 hours whether it held"],
              cost=3, time=2, risk=6 if complex_ else 4, effort=3),
        _path("Balanced Plan",
              "Fix the root cause in sequenced steps over days, not minutes.",
              first + ["Compare two or three options on cost, time, and risk",
                       "Execute the chosen option and document what changed",
                       "Review the result against the original outcome"],
              cost=5, time=5, risk=3, effort=5),
        _path("Expert-Led Deep Fix",
              f"Bring in a {spec['expert']} for diagnosis, execution, or sign-off.",
              ["Prepare a one-page brief: problem, evidence, constraints, deadline",
               f"Get quotes from two {spec['expert']}s and verify credentials",
               "Agree scope, price, and success criteria in writing",
               "Review deliverable before final payment"],
              cost=8, time=4, risk=2, effort=2),
    ]
    if urgent:
        recommended = "Fast Fix"
    elif complex_:
        recommended = "Expert-Led Deep Fix"
    else:
        recommended = "Balanced Plan"
    for p in paths:
        p["recommended"] = p["name"] == recommended
    return paths


def recommended_plan(paths: list[dict]) -> dict:
    chosen = next(p for p in paths if p["recommended"])
    phases = ["Today", "This week", "Verify & close"]
    checklist = []
    for i, step in enumerate(chosen["steps"]):
        phase = phases[0] if i < 2 else phases[1] if i < len(chosen["steps"]) - 1 else phases[2]
        checklist.append({"id": i + 1, "phase": phase, "task": step,
                          "done": False, "estimated_minutes": 30 if i < 2 else 60})
    return {"path": chosen["name"], "checklist": checklist,
            "success_criterion": "Original problem resolved or measurably reduced, "
                                 "with evidence you can show (photo, receipt, score, or record)."}
