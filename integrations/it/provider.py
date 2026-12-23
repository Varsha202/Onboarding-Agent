"""IT simulator for the approved demo catalog."""


def available(resource):
    return resource in {"GitHub", "Jira", "Power BI", "HR Portal", "Work email"}
