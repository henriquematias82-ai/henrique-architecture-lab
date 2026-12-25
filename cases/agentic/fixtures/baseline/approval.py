"""Synthetic approval business rule, baseline."""

def decide(action: str, justification: str = "") -> str:
    if action == "approve":
        return "approved"
    if action == "request_changes":
        return "changes_requested"
    raise ValueError("Unsupported action")
