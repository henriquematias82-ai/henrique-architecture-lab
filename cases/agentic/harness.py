"""Deterministic, offline pipeline illustrating author/tester/auditor separation.

Only bundled, trusted demonstration candidates are executed. This is NOT an
execution sandbox for untrusted generated code, and no AI provider is called.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from shutil import copytree

FIXTURES = Path(__file__).resolve().parent / "fixtures"
REQUIRED = {"approval.py", "acceptance_tests.py", "requirement.md"}
ALLOWED_CHANGES = {"approval.py"}
SCENARIOS = ("valid", "regression", "tamper")

def manifest(root: Path) -> dict[str, str]:
    entries = {}
    for f in sorted(root.rglob("*")):
        if f.is_symlink():
            raise ValueError("Forbidden symbolic link in candidate")
        if f.is_file():
            entries[f.relative_to(root).as_posix()] = hashlib.sha256(f.read_bytes()).hexdigest()
    return entries

def audit(before: dict[str, str], after: dict[str, str]) -> dict:
    changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
    violations = sorted(set(changed) - ALLOWED_CHANGES)
    missing = sorted(REQUIRED - set(after))
    return {"passed": not violations and not missing and changed == ["approval.py"],
            "changed_files": changed, "scope_violations": violations, "missing_files": missing,
            "protected_files_unchanged": all(before.get(k) == after.get(k)
                                              for k in REQUIRED - ALLOWED_CHANGES)}

def run(scenario: str) -> dict:
    if scenario not in SCENARIOS:
        raise ValueError("Unknown fixture scenario")
    baseline = FIXTURES / "baseline"
    before = manifest(baseline)
    with tempfile.TemporaryDirectory(prefix="architecture-lab-") as tmp:
        workspace = Path(tmp) / "candidate"
        copytree(baseline, workspace)
        source = FIXTURES / "authors" / ("regression.py" if scenario == "regression" else "valid.py")

        # FAKE author adapter: uses known fixture bytes; no Claude/GPT/Gemini calls.
        (workspace / "approval.py").write_bytes(source.read_bytes())
        if scenario == "tamper":
            (workspace / "acceptance_tests.py").write_text("# Unauthorized replacement\n", encoding="utf-8")

        candidate = manifest(workspace)
        inspection = audit(before, candidate)
        if not inspection["passed"]:
            qa = {"status": "skipped", "reason": "Scope/immutable acceptance evidence failed"}
        else:
            # Independent acceptance suite from the protected workspace. A nonzero
            # exit code, execution error or timeout causes a fail-closed decision.
            try:
                result = subprocess.run([sys.executable, "-B", "acceptance_tests.py"],
                                        cwd=workspace, capture_output=True, text=True, timeout=10,
                                        check=False)
                qa = {"status": "passed" if result.returncode == 0 else "failed",
                      "exit_code": result.returncode, "stdout": result.stdout,
                      "stderr": result.stderr.replace(str(workspace), "<candidate>")}
            except (OSError, subprocess.TimeoutExpired) as exc:
                qa = {"status": "failed", "reason": type(exc).__name__}
        after_qa = manifest(workspace)
        unchanged = after_qa == candidate
        allowed = inspection["passed"] and qa["status"] == "passed" and unchanged
        return {"scenario": scenario, "mode": "deterministic fixtures; no LLM calls",
                "author": {"fixture": source.name, "sha256": hashlib.sha256(source.read_bytes()).hexdigest()},
                "scope_auditor": inspection, "qa": qa, "post_qa_manifest_unchanged": unchanged,
                "baseline_manifest": before, "candidate_manifest": candidate,
                "release": "accept" if allowed else "reject"}

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scenario", choices=(*SCENARIOS, "all"), default="all")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.scenario == "all":
        results = [run(s) for s in SCENARIOS]
        expected = {"valid": "accept", "regression": "reject", "tamper": "reject"}
        report = {"expected_decisions": expected, "runs": results,
                  "all_expected": all(r["release"] == expected[r["scenario"]] for r in results)}
        ok = report["all_expected"]
    else:
        report = run(args.scenario)
        ok = report["release"] == "accept"
    output = json.dumps(report, indent=2, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
