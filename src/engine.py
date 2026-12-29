"""ResolveAI engine: problem in -> diagnosis, scored paths, plan out."""
from .classifier import classify
from .diagnosis import diagnose
from .expert import expert_recommendation
from .guardrails import redact_pii, safety_check
from .planner import recommended_plan, solution_paths
from .tracker import ProgressTracker


def resolve(problem: str, context: dict | None = None) -> dict:
    context = context or {}
    safety = safety_check(problem)
    clean_problem = redact_pii(problem or "")
    if not safety["allowed"]:
        return {"problem": clean_problem, "safety": safety, "blocked": True}

    classification = classify(clean_problem)
    diagnosis = diagnose(clean_problem, classification["category"], context)
    paths = solution_paths(classification["category"], diagnosis)
    plan = recommended_plan(paths)
    tracker = ProgressTracker(plan["checklist"])
    expert = expert_recommendation(
        classification["category"], diagnosis, safety,
        progress_percent=int(context.get("progress_percent", 0)),
        days_stuck=int(context.get("days_stuck", 0)))
    return {
        "problem": clean_problem,
        "blocked": False,
        "safety": safety,
        "classification": classification,
        "diagnosis": diagnosis,
        "solution_paths": paths,
        "recommended_plan": plan,
        "progress": tracker.status(),
        "expert_help": expert,
    }
