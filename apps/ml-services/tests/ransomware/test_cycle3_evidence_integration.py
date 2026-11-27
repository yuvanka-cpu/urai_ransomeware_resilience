from dataclasses import replace

import pytest

from config.ransomware.scenarios.cycle3_background_event_assembler import (
    assemble_cycle3_background_events,
)
from config.ransomware.scenarios.cycle3_evidence_integration import (
    _audit_schedule,
)
from config.ransomware.scenarios.cycle3_measurement_profile import (
    build_cycle3_measurement_profile,
)
from config.ransomware.scenarios.cycle3_scenario_adapter import (
    build_cycle3_adapted_scenarios,
)
from config.ransomware.scenarios.cycle3_split_assignment import DEFAULT_SEED


@pytest.fixture
def evidence_case():
    batch = build_cycle3_adapted_scenarios(seed=DEFAULT_SEED)
    scenario = batch.scenarios[0]

    events = assemble_cycle3_background_events(
        base_seed=DEFAULT_SEED,
        sector=scenario.industry,
        asset_id=scenario.asset_id,
        use_case_id=scenario.use_case_id,
        scenario_id=scenario.scenario_id,
        scenario_seed=scenario.scenario_seed,
        split=scenario.split,
    )

    profile = build_cycle3_measurement_profile()

    audit_args = {
        "scenario_id": scenario.scenario_id,
        "scenario_seed": scenario.scenario_seed,
        "split": scenario.split,
        "asset_id": scenario.asset_id,
        "observation_minutes": tuple(profile.observation_minutes),
        "event_types": tuple(profile.event_types),
    }

    return events, audit_args


def test_complete_schedule_passes(evidence_case):
    events, audit_args = evidence_case

    assert len(events) == 75
    assert _audit_schedule(events, **audit_args) == ()


def test_incomplete_schedule_fails(evidence_case):
    events, audit_args = evidence_case

    reasons = _audit_schedule(events[:-1], **audit_args)

    assert "unexpected_event_count" in reasons
    assert "incomplete_observation_schedule" in reasons


def test_mismatched_scenario_provenance_fails(evidence_case):
    events, audit_args = evidence_case

    altered = (replace(events[0], scenario_id="incorrect-scenario"),) + events[1:]
    reasons = _audit_schedule(altered, **audit_args)

    assert "scenario_id_mismatch" in reasons


def test_duplicate_sequence_index_fails(evidence_case):
    events, audit_args = evidence_case

    altered = (
        events[0],
        replace(events[1], sequence_index=events[0].sequence_index),
    ) + events[2:]

    reasons = _audit_schedule(altered, **audit_args)

    assert "duplicate_sequence_index" in reasons


def test_duplicate_observation_fails(evidence_case):
    events, audit_args = evidence_case

    altered = (
        events[0],
        replace(events[1], event_type=events[0].event_type),
    ) + events[2:]

    reasons = _audit_schedule(altered, **audit_args)

    assert "incomplete_observation_schedule" in reasons
    assert "duplicate_observation" in reasons
