from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from database import store
from agent.workflow import workflow


@asynccontextmanager
async def lifespan(app):
    store.metadata.create_all(store.engine)
    yield


app = FastAPI(title="NEXORA • synthetic demo", lifespan=lifespan)


@app.get("/api/employees")
def employees():
    return store.read("employees")


@app.get("/api/cases/{key}")
def detail(key: str):
    return store.get(key)


@app.post("/api/cases/{key}")
def start(key: str):
    existing = store.get(key)
    if existing:
        return existing
    emp = next((e for e in employees() if e["employee_id"] == key), None)
    if emp is None:
        raise HTTPException(404, "Unknown hire")
    return store.save_once(key, workflow.invoke({"employee": emp}))


@app.post("/api/cases/{key}/approve")
def approve(key: str):
    row = store.approve(key)
    if not row:
        raise HTTPException(404, "Start the case first")
    if row["status"] != "Day-one ready":
        raise HTTPException(409, "Resolve outstanding tasks")
    return row
