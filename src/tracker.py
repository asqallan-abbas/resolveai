"""Progress tracker for a recommended plan checklist."""


class ProgressTracker:
    def __init__(self, checklist: list[dict]):
        self.tasks = [dict(t) for t in checklist]

    def complete(self, task_id: int) -> dict:
        for task in self.tasks:
            if task["id"] == task_id:
                task["done"] = True
                return task
        raise KeyError(f"No task with id {task_id}")

    def status(self) -> dict:
        done = sum(1 for t in self.tasks if t["done"])
        total = len(self.tasks)
        next_task = next((t["task"] for t in self.tasks if not t["done"]), None)
        return {"done": done, "total": total,
                "percent_complete": round(100 * done / total) if total else 100,
                "next_task": next_task,
                "state": "complete" if done == total else "in_progress" if done else "not_started"}
