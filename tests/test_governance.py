import copy
import json
from pathlib import Path
import unittest
from cases.governance.policy import evaluate

RECORDS = json.loads((Path(__file__).resolve().parents[1] / "cases/governance/inventory.json").read_text())

class GovernanceTests(unittest.TestCase):
    def test_fixture_expected_findings(self):
        v = evaluate(RECORDS)
        self.assertEqual(v["resources"], 7)
        self.assertEqual(v["resources_with_findings"], 4)
        self.assertEqual(v["findings_by_severity"], {"critical": 1, "high": 3, "review": 2})
        self.assertEqual({(x["resource_id"], x["rule"]) for x in v["findings"]}, {
            ("APP-DEMO-002", "SHARE-01"),
            ("FLOW-DEMO-003", "ALM-01"), ("FLOW-DEMO-003", "OWN-01"), ("FLOW-DEMO-003", "CONN-01"),
            ("FLOW-DEMO-004", "EVID-04"), ("FLOW-DEMO-005", "CONN-02")})
    def test_duplicate_id_rejected(self):
        with self.assertRaises(ValueError):
            evaluate([RECORDS[0], RECORDS[0]])
    def test_invalid_environment_rejected(self):
        records = copy.deepcopy(RECORDS[:1])
        records[0]["environment"] = "OTHER"
        with self.assertRaises(ValueError):
            evaluate(records)
    def test_missing_status_rejected(self):
        records = copy.deepcopy(RECORDS[:1])
        del records[0]["connection_state"]
        with self.assertRaises(ValueError):
            evaluate(records)
    def test_unknown_is_not_healthy(self):
        records = copy.deepcopy(RECORDS[:1])
        records[0]["connection_state"] = "unknown"
        self.assertEqual(evaluate(records)["findings"][0]["severity"], "review")
    def test_input_unchanged(self):
        records = copy.deepcopy(RECORDS)
        evaluate(records)
        self.assertEqual(records, RECORDS)
    def test_order_deterministic(self):
        self.assertEqual(evaluate(RECORDS), evaluate(list(reversed(RECORDS))))
    def test_non_boolean_rejected(self):
        records = copy.deepcopy(RECORDS[:1])
        records[0]["enabled"] = "true"
        with self.assertRaises(ValueError):
            evaluate(records)
    def test_healthy_control(self):
        self.assertEqual(evaluate(RECORDS[:1])["findings"], [])
