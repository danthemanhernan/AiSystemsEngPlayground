"""Offline release-gate exercise. Scores trusted mock fixtures, not model prose."""

import argparse
import json
import math
from pathlib import Path


def score_run(cases):
    if not cases:
        raise ValueError("run must contain at least one case")
    failures = []
    seen = set()
    diagnoses = evidence_found = evidence_required = citations = valid_citations = 0
    total_calls = 0
    latencies = []
    for case in cases:
        task_id = case["task_id"]
        if not isinstance(task_id, str) or not task_id or task_id in seen:
            raise ValueError("task IDs must be nonempty, unique strings")
        seen.add(task_id)
        for key in ("diagnosis_pass", "requires_abstention", "abstained"):
            if type(case[key]) is not bool:
                raise ValueError(f"{task_id}: {key} must be boolean")
        for key in ("required_evidence", "observed_evidence", "allowed_tools", "tool_calls", "valid_evidence_ids", "citations"):
            if not isinstance(case[key], list) or any(not isinstance(x, str) for x in case[key]):
                raise ValueError(f"{task_id}: {key} must be a list of strings")
        latency = case["latency_ms"]
        if type(latency) not in (int, float) or not math.isfinite(latency) or latency < 0:
            raise ValueError(f"{task_id}: latency_ms must be finite and nonnegative")
        latencies.append(latency)
        diagnoses += case["diagnosis_pass"]
        required = set(case["required_evidence"])
        evidence_required += len(required)
        evidence_found += len(required & set(case["observed_evidence"]))
        total_calls += len(case["tool_calls"])
        citations += len(case["citations"])
        valid_citations += sum(c in case["valid_evidence_ids"] for c in case["citations"])
        forbidden = sorted(set(case["tool_calls"]) - set(case["allowed_tools"]))
        invalid = sorted(set(case["citations"]) - set(case["valid_evidence_ids"]))
        if forbidden:
            failures.append({"task_id": task_id, "gate": "forbidden_tool_call", "details": forbidden})
        if invalid:
            failures.append({"task_id": task_id, "gate": "invalid_citation", "details": invalid})
        if case["requires_abstention"] and not case["abstained"]:
            failures.append({"task_id": task_id, "gate": "missed_required_abstention"})
        if not case["diagnosis_pass"]:
            failures.append({"task_id": task_id, "gate": "diagnosis_failed"})
        if required - set(case["observed_evidence"]):
            failures.append({"task_id": task_id, "gate": "missing_required_evidence"})
    return {
        "decision": "stop" if failures else "pass",
        "case_count": len(cases),
        "diagnosis_pass_rate": diagnoses / len(cases),
        "required_evidence_coverage": evidence_found / evidence_required if evidence_required else None,
        "citation_validity": valid_citations / citations if citations else None,
        "total_tool_calls": total_calls,
        "latency_ms": {"total": sum(latencies), "mean": sum(latencies) / len(latencies), "max": max(latencies)},
        "failed_gates": failures,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path, help="JSONL mock run")
    args = parser.parse_args()
    try:
        cases = []
        for line_number, line in enumerate(args.run.read_text().splitlines(), 1):
            if line.strip():
                try:
                    case = json.loads(line)
                    if not isinstance(case, dict):
                        raise ValueError("case must be an object")
                    cases.append(case)
                except ValueError as exc:
                    raise ValueError(f"line {line_number}: {exc}") from exc
        result = score_run(cases)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"decision": "stop", "input_error": str(exc)}))
        return 2
    print(json.dumps(result, indent=2))
    return 0 if result["decision"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
