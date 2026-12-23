import csv
import os
from pathlib import Path
from sqlalchemy import Column, JSON, MetaData, String, Table, create_engine, select, update
from sqlalchemy.exc import IntegrityError

engine = create_engine(os.getenv("DATABASE_URL", "sqlite:///nexora.db"))
metadata = MetaData()
cases = Table("cases", metadata, Column("id", String, primary_key=True),
              Column("data", JSON, nullable=False))


def read(name):
    with (Path(__file__).parent / "seed" / f"{name}.csv").open(encoding="utf8") as f:
        return list(csv.DictReader(f))


def get(key):
    with engine.connect() as db:
        return db.scalar(select(cases.c.data).where(cases.c.id == key))


def save_once(key, data):
    try:
        with engine.begin() as db:
            db.execute(cases.insert().values(id=key, data=data))
    except IntegrityError:
        if get(key) is None:
            raise
    return get(key)


def approve(key):
    with engine.begin() as db:
        row = db.scalar(select(cases.c.data).where(cases.c.id == key).with_for_update())
        if row and row["status"] == "Awaiting HR":
            row["status"] = "Day-one ready"
            db.execute(update(cases).where(cases.c.id == key).values(data=row))
        return row
