"""ResolveAI demo. Run: python3 main.py [\"your problem\"]"""
import json
import sys

from src.engine import resolve
from src.evals import run_evals

DEMOS = [
    "My washing machine has a leak, landlord not replying, urgent today",
    "Credit card debt and bills are more than my salary",
    "Customers visit my shop but sales are low and marketing is not working",
]


def show(problem: str) -> None:
    r = resolve(problem)
    print(f"\nPROBLEM: {r['problem']}")
    if r["blocked"]:
        print("BLOCKED:", r["safety"]["guidance"])
        return
    c, d = r["classification"], r["diagnosis"]
    print(f"Category: {c['label']} (confidence {c['confidence']}) evidence={c['evidence']}")
    print(f"Root cause: {d['primary_root_cause']} | urgency {d['urgency_1_to_10']}/10 "
          f"complexity {d['complexity_1_to_10']}/10")
    for p in r["solution_paths"]:
        mark = " <-- RECOMMENDED" if p["recommended"] else ""
        print(f"  {p['name']}: value {p['value_score']} scores={p['scores_1_to_10_lower_is_better']}{mark}")
    print("Plan:", r["recommended_plan"]["path"])
    for t in r["recommended_plan"]["checklist"]:
        print(f"  [{t['phase']}] {t['task']}")
    print("Expert help:", json.dumps(r["expert_help"]["recommended"]),
          r["expert_help"]["reasons"])


if __name__ == "__main__":
    problems = [" ".join(sys.argv[1:])] if len(sys.argv) > 1 else DEMOS
    for problem in problems:
        show(problem)
    print("\nEVALS:", json.dumps({k: run_evals()[k] for k in ("total", "passed", "eval_score")}))
