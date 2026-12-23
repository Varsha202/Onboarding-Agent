"""Read the simulated course catalog."""
from database.store import read


def available(resource):
    return any(row["course_id"] == resource and row["active"] == "True"
               for row in read("courses"))
