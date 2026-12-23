"""Synthetic inventory check. No order is placed."""
from database.store import read


def available(resource):
    return any(row["sku"] == resource and int(row["available_qty"]) > 0
               for row in read("inventory"))
