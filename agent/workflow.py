"""Deterministic LangGraph baseline. Policy remains authoritative."""
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from database.store import read
from integrations.mock import provision


class State(TypedDict, total=False):
    employee: dict
    tasks: list[dict]
    progress: int
    status: str


def plan(state):
    emp = state["employee"]
    valid = any(r["role_code"] == emp["role_code"] and r["department"] == emp["department"]
                for r in read("roles"))
    tasks = [r for r in read("provisioning_matrix") if r["role_code"] == emp["role_code"]]
    return {"tasks": tasks if valid else []}


def execute(state):
    completed, results = set(), []
    for task in state["tasks"]:
        if task["approval"] != "standard" or (task["depends_on"] and task["depends_on"] not in completed):
            result = {"state": "Blocked", "reference": None}
        else:
            result = provision(state["employee"]["employee_id"], task)
        if result["state"] == "Confirmed":
            completed.add(task["task_code"])
        results.append({**task, **result})
    return {"tasks": results}


def assess(state):
    tasks = state["tasks"]
    count = sum(t["state"] == "Confirmed" for t in tasks)
    ready = bool(tasks) and count == len(tasks)
    return {"progress": int(100 * count / len(tasks)) if tasks else 0,
            "status": "Awaiting HR" if ready else "Needs review"}


graph = StateGraph(State)
for node in (plan, execute, assess):
    graph.add_node(node)
graph.add_edge(START, "plan")
graph.add_edge("plan", "execute")
graph.add_edge("execute", "assess")
graph.add_edge("assess", END)
workflow = graph.compile()
