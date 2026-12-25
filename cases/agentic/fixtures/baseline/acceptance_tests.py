"""Fixed, independent acceptance tests. Author may not edit this file."""
import unittest
from approval import decide

class Acceptance(unittest.TestCase):
    def test_approval_without_justification(self):
        self.assertEqual(decide("approve"), "approved")
    def test_approval_with_justification(self):
        self.assertEqual(decide("approve", "optional"), "approved")
    def test_changes_requires_reason(self):
        with self.assertRaises(ValueError):
            decide("request_changes")
    def test_whitespace_is_not_reason(self):
        with self.assertRaises(ValueError):
            decide("request_changes", " \t\n ")
    def test_changes_with_valid_reason(self):
        self.assertEqual(decide("request_changes", "Update the amount"), "changes_requested")
    def test_unknown_action_fails(self):
        with self.assertRaises(ValueError):
            decide("cancel")

if __name__ == "__main__":
    unittest.main(verbosity=2)
