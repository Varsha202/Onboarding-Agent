"""Validate Procurement resources before reporting a simulated confirmation."""
from integrations.procurement.provider import available


def check(task):
    return task["system"] == "Procurement" and available(task["resource"])
