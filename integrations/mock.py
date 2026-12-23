"""No external effects. Return deterministic references for the demo."""
from database.store import read


def provision(hire_id, task):
    resource = task["resource"]
    system = task["system"]
    if system == "IT":
        ok = resource in {"GitHub", "Jira", "Power BI", "HR Portal", "Work email"}
    elif system == "Procurement":
        ok = any(r["sku"] == resource and int(r["available_qty"]) > 0 for r in read("inventory"))
    elif system == "LMS":
        ok = any(r["course_id"] == resource and r["active"] == "True" for r in read("courses"))
    else:
        ok = False
    return {"state": "Confirmed" if ok else "Failed",
            "reference": f"DEMO-{hire_id}-{task['task_code']}" if ok else None}
