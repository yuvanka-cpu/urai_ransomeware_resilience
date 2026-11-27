from config.ransomware.features.cycle2_observable_enrichment import (
    enrich_cycle2_events,
)
from config.ransomware.scenarios.scenario_event_assembler import (
    ObservableScenarioEvent,
)


def make_event(event_type, event_family, attributes=None):
    return ObservableScenarioEvent(
        scenario_id="test-scenario-001",
        scenario_seed=20260921,
        split="train",
        sequence_index=1,
        event_time="2026-01-01T00:00:00Z",
        event_family=event_family,
        event_type=event_type,
        asset_id="test-asset-001",
        attributes=attributes or {},
    )


def test_enrichment_is_deterministic():
    event = make_event(
        "encryption_impact_observable",
        "file",
    )

    first = enrich_cycle2_events([event])
    second = enrich_cycle2_events([event])

    assert first == second


def test_existing_attributes_are_preserved_without_mutation():
    original_attributes = {
        "source_host": "known-host",
        "custom_evidence": 42,
    }
    event = make_event(
        "authentication_fan_out",
        "authentication",
        original_attributes,
    )

    enriched = enrich_cycle2_events([event])

    assert enriched[0].attributes["source_host"] == "known-host"
    assert enriched[0].attributes["custom_evidence"] == 42
    assert original_attributes == {
        "source_host": "known-host",
        "custom_evidence": 42,
    }


def test_zone_crossing_does_not_fabricate_stage_transition():
    event = make_event(
        "zone_crossings",
        "network",
    )

    enriched = enrich_cycle2_events([event])

    assert enriched[0].attributes["zone_crossing"] is True
    assert "stage_transition_score" not in enriched[0].attributes


def test_encryption_impact_has_expected_file_activity_signals():
    event = make_event("encryption_impact_observable", "file")

    enriched = enrich_cycle2_events([event])[0]
    attrs = enriched.attributes

    assert 10 <= attrs["file_event_count"] <= 20
    assert 12 <= attrs["write_count"] <= 30
    assert 5 <= attrs["rename_count"] <= 14
    assert 4 <= attrs["extension_change_count"] <= 12
    assert 0.84 <= attrs["entropy_proxy"] <= 0.99
    assert attrs["service_available"] is False


def test_benign_bulk_copy_keeps_benign_activity_pattern():
    event = make_event(
        "bulk_copy",
        "benign_activity",
        {"authorized": True},
    )

    enriched = enrich_cycle2_events([event])[0]
    attrs = enriched.attributes

    assert attrs["maintenance_approved"] is True
    assert 8 <= attrs["file_event_count"] <= 18
    assert 8 <= attrs["write_count"] <= 20
    assert attrs["rename_count"] == 0
    assert attrs["extension_change_count"] == 0
    assert 0.25 <= attrs["entropy_proxy"] <= 0.55


def test_approved_administration_has_no_new_peer_count():
    event = make_event(
        "approved_administration",
        "benign_activity",
        {"authorized": True},
    )

    enriched = enrich_cycle2_events([event])[0]

    assert enriched.attributes["maintenance_approved"] is True
    assert enriched.attributes["new_peer_count"] == 0
    assert 1 <= enriched.attributes["remote_admin_peer_count"] <= 3
