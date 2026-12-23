"""Route authorized tasks to the three simulated providers."""
from agent.nodes.it import check as it
from agent.nodes.equipment import check as equipment
from agent.nodes.training import check as training

CHECKS = {"IT": it, "Procurement": equipment, "LMS": training}


def provision(hire_id, task):
    check = CHECKS.get(task["system"])
    ok = check is not None and check(task)
    return {"state": "Confirmed" if ok else "Failed",
            "reference": f"DEMO-{hire_id}-{task['task_code']}" if ok else None}
