"""Tests for AnalysisRun → Report assembly."""

from da_agent.contracts.models import (
    AnalysisRun,
    EvidenceRecord,
    ExecutionStatus,
    KeyNumberCitation,
)
from da_agent.reports.assembler import assemble_report


def test_assemble_report_maps_key_numbers_to_findings() -> None:
    evidence_id = "ev-cat-sales"
    record = EvidenceRecord(
        evidence_id=evidence_id,
        task_id="t1",
        tool="group_aggregate",
        args_hash="abc12345",
        dataset_hash="hash123",
        input_row_count=10,
        result_summary={"total": 100.0},
        result_schema_version="0.1.0",
    )
    run = AnalysisRun(
        run_id="asm-1",
        question="Sales by category?",
        dataset_hash="hash123",
        execution_status=ExecutionStatus.COMPLETE,
        key_numbers=[
            KeyNumberCitation(
                label="group_aggregate.total",
                value=100.0,
                task_id="t1",
                evidence_id=evidence_id,
            )
        ],
        evidence_records={evidence_id: record},
    )
    report = assemble_report(run)
    assert report.run_id == "asm-1"
    assert report.findings
    assert report.findings[0].numeric_claims[0].value == 100.0


def _record(evidence_id: str, task_id: str, tool: str, summary: dict) -> EvidenceRecord:
    return EvidenceRecord(
        evidence_id=evidence_id,
        task_id=task_id,
        tool=tool,
        args_hash="abc12345",
        dataset_hash="hash123",
        input_row_count=10,
        result_summary=summary,
        result_schema_version="0.1.0",
    )


def _labels(*records: EvidenceRecord) -> list[str]:
    keys = [
        KeyNumberCitation(
            label=f"{r.tool}.{name}", value=value, task_id=r.task_id, evidence_id=r.evidence_id
        )
        for r in records
        for name, value in r.result_summary.items()
        if isinstance(value, (int, float))
    ]
    run = AnalysisRun(
        run_id="asm-2",
        question="Q?",
        dataset_hash="hash123",
        execution_status=ExecutionStatus.COMPLETE,
        key_numbers=keys,
        evidence_records={r.evidence_id: r for r in records},
    )
    return [c.label for f in assemble_report(run).findings for c in f.numeric_claims]


def test_filter_row_count_is_hidden_when_another_tool_has_results() -> None:
    step = _record("ev-filter", "t1", "filter", {"output_row_count": 2848})
    grouped = _record(
        "ev-group",
        "t2",
        "group_aggregate",
        {"sample_groups": [{"group_keys": {"Category": "Technology"}, "value": 47462.04}]},
    )
    labels = _labels(step, grouped)
    assert labels
    assert not any("output_row_count" in label for label in labels)


def test_filter_row_count_is_kept_when_filter_is_the_only_result() -> None:
    step = _record("ev-filter", "t1", "filter", {"output_row_count": 599})
    assert _labels(step) == ["filter.output_row_count"]
