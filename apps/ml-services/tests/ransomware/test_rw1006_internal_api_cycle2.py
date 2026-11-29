from __future__ import annotations

from fastapi.testclient import TestClient

from config.ransomware import rw1006_internal_api_cycle2 as api


client = TestClient(api.app)

VALID_REQUEST = {
    "schema_version": "1.0",
    "mode": "synthetic_scenario",
    "industry": "energy",
    "site_id": "cycle2-demo-site",
    "site_type": "substation",
    "scenario_id": "rw-attack-cycle2-test",
    "observable_input": {},
}


def test_rw1006_cycle2_health_contract():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "task": "RW-100-6",
        "schema_version": "1.0",
    }


def test_rw1006_cycle2_inference_response_envelope(monkeypatch):
    """Test response assembly without loading or scoring scenarios."""

    expected_result = {
        "task": "RW-100-3",
        "bundle_version": "rw0906_v2",
        "sector": "energy",
        "decision": "investigate",
        "runtime_contract": {
            "synthetic_only": True,
            "human_approval_required": True,
            "real_action_executed": False,
            "operational_state_claimed": False,
            "physical_safety_determination": "not_determined",
        },
    }

    monkeypatch.setattr(
        api,
        "_score_scenario",
        lambda request: expected_result,
    )

    response = client.post(
        "/internal/ransomware/infer",
        json=VALID_REQUEST,
    )

    assert response.status_code == 200
    payload = response.json()

    assert payload["schema_version"] == "1.0"
    assert payload["task"] == "RW-100-6"
    assert payload["mode"] == "synthetic_scenario"
    assert payload["scenario_id"] == VALID_REQUEST["scenario_id"]
    assert payload["bundle_version"] == "rw0906_v2"
    assert payload["request_id"]
    assert payload["trace_id"]
    assert payload["result"] == expected_result
    assert payload["runtime_contract"] == expected_result["runtime_contract"]




def test_rw1006_cycle2_preserves_incoming_correlation_headers(monkeypatch, caplog):
    import json
    import logging

    expected_result = {
        "task": "RW-100-3",
        "bundle_version": "rw0906_v2",
        "sector": "energy",
        "decision": "investigate",
        "runtime_contract": {
            "synthetic_only": True,
            "human_approval_required": True,
            "real_action_executed": False,
            "operational_state_claimed": False,
            "physical_safety_determination": "not_determined",
        },
    }
    monkeypatch.setattr(api, "_score_scenario", lambda request: expected_result)

    headers = {
        "X-Request-ID": "backend-request-123",
        "X-Trace-ID": "backend-trace-456",
    }

    with caplog.at_level(logging.INFO):
        response = client.post(
            "/internal/ransomware/infer",
            json=VALID_REQUEST,
            headers=headers,
        )

    assert response.status_code == 200
    payload = response.json()
    assert payload["request_id"] == headers["X-Request-ID"]
    assert payload["trace_id"] == headers["X-Trace-ID"]

    records = [
        record.getMessage()
        for record in caplog.records
        if "ransomware_inference_audit " in record.getMessage()
    ]
    assert records
    audit = json.loads(records[-1].split("ransomware_inference_audit ", 1)[1])
    assert audit["request_id"] == headers["X-Request-ID"]
    assert audit["trace_id"] == headers["X-Trace-ID"]


def test_rw1006_cycle2_generates_ids_when_correlation_headers_are_missing(
    monkeypatch,
):
    expected_result = {
        "task": "RW-100-3",
        "bundle_version": "rw0906_v2",
        "sector": "energy",
        "decision": "investigate",
        "runtime_contract": {
            "synthetic_only": True,
            "human_approval_required": True,
            "real_action_executed": False,
            "operational_state_claimed": False,
            "physical_safety_determination": "not_determined",
        },
    }
    monkeypatch.setattr(api, "_score_scenario", lambda request: expected_result)

    first = client.post("/internal/ransomware/infer", json=VALID_REQUEST)
    second = client.post("/internal/ransomware/infer", json=VALID_REQUEST)

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["request_id"]
    assert first.json()["trace_id"]
    assert second.json()["request_id"]
    assert second.json()["trace_id"]
    assert first.json()["request_id"] != second.json()["request_id"]
    assert first.json()["trace_id"] != second.json()["trace_id"]


def test_rw1006_cycle2_observable_input_does_not_change_inference():
    request = {
        **VALID_REQUEST,
        "industry": "energy",
        "site_type": "control_centre",
        "scenario_id": "rw-attack-070891bdbaec",
    }
    first = client.post(
        "/internal/ransomware/infer",
        json={**request, "observable_input": {"sensor_reading": 12}},
    )
    second = client.post(
        "/internal/ransomware/infer",
        json={**request, "observable_input": {"sensor_reading": 999}},
    )

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["result"] == second.json()["result"]

def test_rw1006_cycle2_rejects_nested_ground_truth():
    request = {
        **VALID_REQUEST,
        "observable_input": {
            "nested": {
                "ground_truth": {
                    "is_ransomware": True,
                }
            }
        },
    }

    response = client.post(
        "/internal/ransomware/infer",
        json=request,
    )

    assert response.status_code == 422


def test_rw1006_cycle2_rejects_cross_sector_site():
    request = {
        **VALID_REQUEST,
        "industry": "petrochemical",
        "site_type": "substation",
    }

    response = client.post(
        "/internal/ransomware/infer",
        json=request,
    )

    assert response.status_code == 422


def test_rw1006_cycle2_rejects_extra_request_fields():
    request = {
        **VALID_REQUEST,
        "decision": "high_risk",
    }

    response = client.post(
        "/internal/ransomware/infer",
        json=request,
    )

    assert response.status_code == 422


def test_rw1006_cycle2_rejects_blank_site_id():
    request = {
        **VALID_REQUEST,
        "site_id": "   ",
    }

    response = client.post(
        "/internal/ransomware/infer",
        json=request,
    )

    assert response.status_code == 422


def test_rw1006_cycle2_rejects_blank_scenario_id():
    request = {
        **VALID_REQUEST,
        "scenario_id": "   ",
    }

    response = client.post(
        "/internal/ransomware/infer",
        json=request,
    )

    assert response.status_code == 422


def test_rw1006_cycle2_observable_timeline_safety_contract(monkeypatch):
    """Timeline endpoint exposes synthetic evidence, not operational truth."""
    from config.ransomware.scenarios.scenario_event_assembler import (
        ObservableScenarioEvent,
    )
    from config.ransomware.scenarios.scenario_registry import FrozenScenario

    scenario = FrozenScenario(
        scenario_id="rw-cycle2-timeline-test",
        scenario_seed=42,
        use_case_id="test-use-case",
        industry="energy",
        scenario_family="test",
        site_types=("substation",),
        principal_assets=("asset-01",),
        observable_evidence=("authentication_login",),
        protected_boundary_context=("test-boundary",),
        variant="test",
        asset_id="asset-01",
        protected_boundary="test-boundary",
        split="train",
    )

    event = ObservableScenarioEvent(
        scenario_id=scenario.scenario_id,
        scenario_seed=42,
        split="train",
        sequence_index=0,
        event_time="2026-01-01T06:00:00Z",
        event_family="authentication",
        event_type="login_observation",
        asset_id="asset-01",
        attributes={"observable_value": 0.4},
    )

    monkeypatch.setattr(
        api,
        "_runtime_context",
        lambda: ({scenario.scenario_id: scenario}, None, None),
    )
    monkeypatch.setattr(
        api,
        "assemble_scenario_events",
        lambda _scenario: [event],
    )

    response = client.post(
        "/internal/ransomware/observable-timeline",
        json={
            **VALID_REQUEST,
            "scenario_id": scenario.scenario_id,
        },
    )

    assert response.status_code == 200
    payload = response.json()

    assert payload["schema_version"] == "1.0"
    assert payload["task_id"] == "RW-120-6"
    assert payload["scenario_id"] == scenario.scenario_id
    assert payload["data_provenance"] == "synthetic_development"
    assert payload["is_operational_incident_timeline"] is False
    assert payload["status"] == "available"
    assert payload["event_count"] == 1
    assert payload["observed_asset_ids"] == ["asset-01"]
    assert payload["scope"] == "offline_synthetic_observable_evidence"
    assert "limitations" in payload


def test_rw1006_cycle2_observable_timeline_rejects_unknown_scenario(
    monkeypatch,
):
    monkeypatch.setattr(api, "_runtime_context", lambda: ({}, None, None))

    response = client.post(
        "/internal/ransomware/observable-timeline",
        json=VALID_REQUEST,
    )

    assert response.status_code == 404


def test_rw1006_cycle2_observable_timeline_rejects_cross_sector_site(
    monkeypatch,
):
    from config.ransomware.scenarios.scenario_registry import FrozenScenario

    scenario = FrozenScenario(
        scenario_id=VALID_REQUEST["scenario_id"],
        scenario_seed=42,
        use_case_id="test-use-case",
        industry="energy",
        scenario_family="test",
        site_types=("substation",),
        principal_assets=("asset-01",),
        observable_evidence=("authentication_login",),
        protected_boundary_context=("test-boundary",),
        variant="test",
        asset_id="asset-01",
        protected_boundary="test-boundary",
        split="train",
    )

    monkeypatch.setattr(
        api,
        "_runtime_context",
        lambda: ({scenario.scenario_id: scenario}, None, None),
    )

    response = client.post(
        "/internal/ransomware/observable-timeline",
        json={
            **VALID_REQUEST,
            "industry": "petrochemical",
            "site_type": "refinery",
        },
    )

    assert response.status_code == 422


def test_rw1006_cycle2_success_emits_minimal_audit_record(monkeypatch, caplog):
    import json
    import logging

    expected_result = {
        "task": "RW-100-3",
        "bundle_version": "rw0906_v2",
        "sector": "energy",
        "decision": "investigate",
        "runtime_contract": {
            "synthetic_only": True,
            "human_approval_required": True,
            "real_action_executed": False,
            "operational_state_claimed": False,
            "physical_safety_determination": "not_determined",
        },
    }
    monkeypatch.setattr(api, "_score_scenario", lambda request: expected_result)

    with caplog.at_level(logging.INFO):
        response = client.post(
            "/internal/ransomware/infer",
            json={**VALID_REQUEST, "observable_input": {"private_marker": "DO_NOT_LOG"}},
        )

    assert response.status_code == 200
    records = [
        record.getMessage()
        for record in caplog.records
        if "ransomware_inference_audit " in record.getMessage()
    ]
    assert records
    audit = json.loads(records[-1].split("ransomware_inference_audit ", 1)[1])
    assert audit["outcome"] == "succeeded"
    assert audit["status_code"] == 200
    assert audit["request_id"] == response.json()["request_id"]
    assert audit["trace_id"] == response.json()["trace_id"]
    assert audit["bundle_version"] == "rw0906_v2"
    assert audit["human_approval_required"] is True
    assert audit["real_action_executed"] is False
    assert "observable_input" not in records[-1]
    assert "DO_NOT_LOG" not in records[-1]
    assert VALID_REQUEST["site_id"] not in records[-1]


def test_rw1006_cycle2_rejection_emits_audit_record(monkeypatch, caplog):
    import json
    import logging
    from fastapi import HTTPException

    def reject(_request):
        raise HTTPException(status_code=404, detail="Unknown scenario")

    monkeypatch.setattr(api, "_score_scenario", reject)

    with caplog.at_level(logging.INFO):
        response = client.post(
            "/internal/ransomware/infer",
            json=VALID_REQUEST,
        )

    assert response.status_code == 404
    records = [
        record.getMessage()
        for record in caplog.records
        if "ransomware_inference_audit " in record.getMessage()
    ]
    assert records
    audit = json.loads(records[-1].split("ransomware_inference_audit ", 1)[1])
    assert audit["outcome"] == "rejected"
    assert audit["status_code"] == 404
    assert audit["scenario_id"] == VALID_REQUEST["scenario_id"]
    assert "observable_input" not in records[-1]
    assert VALID_REQUEST["site_id"] not in records[-1]

def test_rw1006_development_rows_exclude_protected_splits(monkeypatch):
    from types import SimpleNamespace

    scenarios = [
        SimpleNamespace(scenario_id=f"scenario-{split}", split=split)
        for split in ("train", "validation", "calibration", "test", "untouched_holdout")
    ]
    captured = {}

    def fake_build_rows(received_scenarios, cycle2=False):
        captured["splits"] = {scenario.split for scenario in received_scenarios}
        captured["cycle2"] = cycle2
        rows = [
            SimpleNamespace(split="train"),
            SimpleNamespace(split="validation"),
        ]
        return rows, ["feature"]

    monkeypatch.setattr(
        api,
        "load_and_verify_scenarios",
        lambda: ({}, scenarios),
    )
    monkeypatch.setattr(api, "build_rows", fake_build_rows)

    development_scenarios, rows, feature_names, development_rows = (
        api._development_rows()
    )

    assert captured["splits"] == {"train", "validation"}
    assert captured["cycle2"] is True
    assert {scenario.split for scenario in development_scenarios} == {
        "train",
        "validation",
    }
    assert rows == development_rows
    assert feature_names == ["feature"]

def test_rw1006_cycle2_unexpected_failure_emits_minimal_audit_record(
    monkeypatch, caplog
):
    import json
    import logging

    def fail(_request):
        raise RuntimeError("PRIVATE_INTERNAL_ERROR_DO_NOT_LOG")

    monkeypatch.setattr(api, "_score_scenario", fail)

    failure_client = TestClient(api.app, raise_server_exceptions=False)

    with caplog.at_level(logging.INFO):
        response = failure_client.post(
            "/internal/ransomware/infer",
            json=VALID_REQUEST,
        )

    assert response.status_code == 500

    records = [
        record.getMessage()
        for record in caplog.records
        if "ransomware_inference_audit " in record.getMessage()
    ]

    assert records
    audit = json.loads(
        records[-1].split("ransomware_inference_audit ", 1)[1]
    )

    assert audit["outcome"] == "failed"
    assert audit["status_code"] == 500
    assert audit["scenario_id"] == VALID_REQUEST["scenario_id"]
    assert "PRIVATE_INTERNAL_ERROR_DO_NOT_LOG" not in records[-1]
    assert "observable_input" not in records[-1]
    assert VALID_REQUEST["site_id"] not in records[-1]
