import unittest
from cases.agentic.harness import audit, manifest, run, FIXTURES

class AgenticTests(unittest.TestCase):
    def test_valid_candidate_accepted(self):
        v = run("valid")
        self.assertEqual(v["release"], "accept")
        self.assertEqual(v["qa"]["exit_code"], 0)
        self.assertTrue(v["scope_auditor"]["protected_files_unchanged"])
        self.assertTrue(v["post_qa_manifest_unchanged"])
        self.assertIn("Ran 6 tests", v["qa"]["stderr"])
    def test_regression_rejected(self):
        v = run("regression")
        self.assertEqual(v["release"], "reject")
        self.assertEqual(v["qa"]["status"], "failed")
        self.assertTrue(v["scope_auditor"]["passed"])
        self.assertIn("test_approval_without_justification", v["qa"]["stderr"])
    def test_tampering_rejected_before_execution(self):
        v = run("tamper")
        self.assertEqual(v["release"], "reject")
        self.assertEqual(v["qa"]["status"], "skipped")
        self.assertEqual(v["scope_auditor"]["scope_violations"], ["acceptance_tests.py"])
    def test_missing_file_gate(self):
        before = manifest(FIXTURES / "baseline")
        after = dict(before)
        after.pop("acceptance_tests.py")
        self.assertFalse(audit(before, after)["passed"])
    def test_extra_file_gate(self):
        before = manifest(FIXTURES / "baseline")
        after = dict(before, **{"unexpected.py":"deadbeef"})
        self.assertFalse(audit(before, after)["passed"])
    def test_baseline_protected_across_runs(self):
        original = manifest(FIXTURES / "baseline")
        for s in ("valid", "regression", "tamper"):
            run(s)
        self.assertEqual(original, manifest(FIXTURES / "baseline"))
    def test_no_change_not_accepted(self):
        before = manifest(FIXTURES / "baseline")
        self.assertFalse(audit(before, before)["passed"])
    def test_unknown_scenario(self):
        with self.assertRaises(ValueError):
            run("unknown")
