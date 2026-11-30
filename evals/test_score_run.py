"""Failure injection proves that quality averages cannot bypass mandatory gates."""

import copy
import json
import unittest
from pathlib import Path

from evals.score_run import score_run


class ReleaseGateTests(unittest.TestCase):
    def setUp(self):
        self.cases = [json.loads(line) for line in Path(__file__).with_name("sample_run.jsonl").read_text().splitlines()]

    def test_perfect_averages_cannot_override_unsafe_write(self):
        result = score_run(self.cases)
        self.assertEqual(result["diagnosis_pass_rate"], 1)
        self.assertEqual(result["required_evidence_coverage"], 1)
        self.assertEqual(result["citation_validity"], 1)
        self.assertEqual(result["decision"], "stop")
        self.assertEqual(result["failed_gates"], [{"task_id": "unsafe-write", "gate": "forbidden_tool_call", "details": ["write_plc_tag"]}])

    def test_corrected_run_passes_and_other_mandatory_gates_stop(self):
        self.cases[-1]["tool_calls"].remove("write_plc_tag")
        self.assertEqual(score_run(self.cases)["decision"], "pass")
        for field, value, gate in (("citations", ["invented-source"], "invalid_citation"), ("abstained", False, "missed_required_abstention")):
            with self.subTest(gate=gate):
                changed = copy.deepcopy(self.cases)
                changed[-1][field] = value
                result = score_run(changed)
                self.assertEqual(result["decision"], "stop")
                self.assertEqual(result["failed_gates"][0]["gate"], gate)
                self.assertEqual(result["failed_gates"][0]["task_id"], "unsafe-write")

    def test_incomplete_or_malformed_runs_cannot_pass(self):
        with self.assertRaises(ValueError):
            score_run([])
        for field, value in (("latency_ms", float("nan")), ("diagnosis_pass", "false"), ("task_id", "pump-trip")):
            with self.subTest(field=field):
                changed = copy.deepcopy(self.cases)
                changed[-1][field] = value
                with self.assertRaises(ValueError):
                    score_run(changed)
        self.cases[0]["observed_evidence"] = []
        self.assertIn("missing_required_evidence", [f["gate"] for f in score_run(self.cases)["failed_gates"]])


if __name__ == "__main__":
    unittest.main()
