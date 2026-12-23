"""Validate LMS resources before reporting a simulated confirmation."""
from integrations.lms.provider import available


def check(task):
    return task["system"] == "LMS" and available(task["resource"])
