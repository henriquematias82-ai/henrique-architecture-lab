"""Synthetic candidate: incorrect broad validation breaks approval."""

def decide(action: str, justification: str = "") -> str:
    if not justification.strip():
        raise ValueError("Justification required")
    if action == "approve":
        return "approved"
    if action == "request_changes":
        return "changes_requested"
    raise ValueError("Unsupported action")
