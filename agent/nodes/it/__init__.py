"""Validate IT resources before reporting a simulated confirmation."""
from integrations.it.provider import available


def check(task):
    return task["system"] == "IT" and available(task["resource"])
