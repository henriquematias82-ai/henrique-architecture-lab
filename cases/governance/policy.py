"""Offline sample corporate policy; NOT Microsoft's licensing/compliance rules."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

FIELDS = {
    "type": {"app", "flow"},
    "environment": {"DEV", "HOMO", "PROD"},
    "solution_mode": {"managed", "unmanaged", "unknown"},
    "owner_type": {"team", "individual", "unknown"},
    "sharing": {"restricted", "security_group", "everyone", "unknown"},
    "connection_state": {"healthy", "error", "unknown"},
}

def evaluate(records: list[dict]) -> dict:
    if not isinstance(records, list):
        raise ValueError("Inventory must be a JSON array")
    seen: set[str] = set()
    findings: list[dict] = []

    def flag(row, rule, severity, action):
        findings.append({"resource_id": row["id"], "environment": row["environment"],
                         "rule": rule, "severity": severity, "recommended_action": action})

    for row in records:
        if not isinstance(row, dict):
            raise ValueError("Inventory rows must be objects")
        for f in ("id", "name"):
            if not isinstance(row.get(f), str) or not row[f].strip():
                raise ValueError(f"Missing/invalid {f}")
        if row["id"] in seen:
            raise ValueError(f"Duplicate inventory resource ID: {row['id']}")
        seen.add(row["id"])
        for f, allowed in FIELDS.items():
            if not isinstance(row.get(f), str) or row[f] not in allowed:
                raise ValueError(f"{row['id']}: invalid {f}")
        if not isinstance(row.get("enabled"), bool):
            raise ValueError(f"{row['id']}: enabled must be boolean")

        if row["environment"] in {"HOMO", "PROD"}:
            if row["solution_mode"] == "unmanaged":
                flag(row, "ALM-01", "high", "Review solution packaging and controlled promotion.")
            elif row["solution_mode"] == "unknown":
                flag(row, "EVID-01", "review", "Verify deployment/solution metadata.")
        if row["environment"] == "DEV":
            if row["sharing"] == "everyone":
                flag(row, "SHARE-01", "high", "Review broad sharing against the development access policy.")
            elif row["sharing"] == "unknown":
                flag(row, "EVID-02", "review", "Verify effective sharing and access scope.")
        if row["type"] == "flow" and row["environment"] == "PROD":
            if row["owner_type"] == "individual":
                flag(row, "OWN-01", "high", "Verify current owner, connection identity and continuity plan.")
            elif row["owner_type"] == "unknown":
                flag(row, "EVID-03", "review", "Confirm current owner and connection identity.")
        if row["enabled"] and row["connection_state"] == "error":
            flag(row, "CONN-01", "critical", "Investigate connection and flow history; no execution failure inferred.")
        if row["enabled"] and row["connection_state"] == "unknown":
            flag(row, "EVID-04", "review", "Collect connection evidence before declaring healthy.")
        if not row["enabled"] and row["connection_state"] == "error":
            flag(row, "CONN-02", "review", "Assess disabled resource before reactivation.")
    findings.sort(key=lambda f: (f["resource_id"], f["rule"]))
    counts = {level: sum(f["severity"] == level for f in findings)
              for level in ("critical", "high", "review")}
    return {"policy": "sample-corporate-policy-v1", "resources": len(records),
            "resources_with_findings": len({f["resource_id"] for f in findings}),
            "findings_by_severity": counts, "findings": findings,
            "limitations": ["Synthetic input; not a tenant audit.",
                            "No changes to resources; findings require human validation.",
                            "Connection health is not execution-history evidence."]}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        source = args.inventory.read_bytes()
        report = evaluate(json.loads(source))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Invalid inventory: {exc}\n")
    report["input_sha256"] = hashlib.sha256(source).hexdigest()
    result = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
