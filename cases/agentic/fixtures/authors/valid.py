"""Synthetic candidate: minimal change matching approved requirement."""

def decide(action: str, justification: str = "") -> str:
    if action == "approve":
        return "approved"
    if action == "request_changes":
        if not justification.strip():
            raise ValueError("Justification required for changes")
        return "changes_requested"
    raise ValueError("Unsupported action")
