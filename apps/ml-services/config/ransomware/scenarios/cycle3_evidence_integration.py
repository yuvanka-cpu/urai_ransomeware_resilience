"""Development-only Cycle 3 typed evidence integration.

Integrates illustrative background observations for development and
calibration scenarios. This is not a model-ready dataset.

No model training, holdout access, file writes, or historical artifact
modification is performed.
"""

from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

from config.ransomware.scenarios.cycle3_background_event_assembler import (
    BACKGROUND_START_TIME,
    assemble_cycle3_background_events,
)
from config.ransomware.scenarios.cycle3_evidence_quality_gate import (
    Cycle3EvidenceQualityDecision,
    evaluate_cycle3_evidence_quality,
)
from config.ransomware.scenarios.cycle3_measurement_profile import (
    build_cycle3_measurement_profile,
)
from config.ransomware.scenarios.cycle3_scenario_adapter import (
    build_cycle3_adapted_scenarios,
)
from config.ransomware.scenarios.cycle3_split_assignment import (
    DEFAULT_SEED,
)
from config.ransomware.scenarios.scenario_event_assembler import (
    ObservableScenarioEvent,
)


ALLOWED_SPLITS = frozenset({"development", "calibration"})


@dataclass(frozen=True)
class Cycle3ScenarioEvidenceResult:
    scenario_id: str
    sector: str
    asset_id: str
    use_case_id: str
    variant: str
    split: str
    events: tuple[ObservableScenarioEvent, ...]
    quality: Cycle3EvidenceQualityDecision
    schedule_reasons: tuple[str, ...]

    @property
    def evidence_passed(self) -> bool:
        return self.quality.passed and not self.schedule_reasons


@dataclass(frozen=True)
class Cycle3EvidenceIntegration:
    version: str
    seed: int
    scenarios: tuple[Cycle3ScenarioEvidenceResult, ...]
    scenario_effects_supported: bool = False
    training_ready: bool = False

    @property
    def evidence_passed(self) -> bool:
        return bool(self.scenarios) and all(
            scenario.evidence_passed
            for scenario in self.scenarios
        )

    @property
    def event_count(self) -> int:
        return sum(len(scenario.events) for scenario in self.scenarios)


def _audit_schedule(
    events: tuple[ObservableScenarioEvent, ...],
    *,
    scenario_id: str,
    scenario_seed: int,
    split: str,
    asset_id: str,
    observation_minutes: tuple[int, ...],
    event_types: tuple[str, ...],
) -> tuple[str, ...]:
    """Check exact schedule, provenance, and timestamp alignment."""

    reasons = []
    expected_pairs = {
        (minute, event_type)
        for minute in observation_minutes
        for event_type in event_types
    }
    observed_pairs = []
    expected_timestamps = {
        minute: BACKGROUND_START_TIME + timedelta(minutes=minute)
        for minute in observation_minutes
    }

    for event in events:
        if event.scenario_id != scenario_id:
            reasons.append("scenario_id_mismatch")
        if event.scenario_seed != scenario_seed:
            reasons.append("scenario_seed_mismatch")
        if event.split != split:
            reasons.append("split_mismatch")
        if event.asset_id != asset_id:
            reasons.append("asset_id_mismatch")

        try:
            timestamp = datetime.fromisoformat(
                event.event_time.replace("Z", "+00:00")
            )
        except (TypeError, ValueError, AttributeError):
            reasons.append("invalid_event_timestamp")
            continue

        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            reasons.append("timezone_missing")
            continue

        timestamp = timestamp.astimezone(timezone.utc)
        elapsed_seconds = (
            timestamp - BACKGROUND_START_TIME
        ).total_seconds()

        if elapsed_seconds % 60 != 0:
            reasons.append("timestamp_not_on_minute_boundary")
            continue

        minute = int(elapsed_seconds // 60)

        if minute not in expected_timestamps:
            reasons.append("timestamp_outside_observation_schedule")
            continue

        if timestamp != expected_timestamps[minute]:
            reasons.append("timestamp_schedule_mismatch")

        observed_pairs.append((minute, event.event_type))

    counts = Counter(observed_pairs)

    if len(events) != len(expected_pairs):
        reasons.append("unexpected_event_count")

    if set(counts) != expected_pairs:
        reasons.append("incomplete_observation_schedule")

    if any(count != 1 for count in counts.values()):
        reasons.append("duplicate_observation")

    if len({event.sequence_index for event in events}) != len(events):
        reasons.append("duplicate_sequence_index")

    return tuple(sorted(set(reasons)))


def build_cycle3_evidence_integration(
    seed: int = DEFAULT_SEED,
) -> Cycle3EvidenceIntegration:
    """Build and audit typed baseline evidence for dev/calibration only."""

    batch = build_cycle3_adapted_scenarios(seed=seed)
    profile = build_cycle3_measurement_profile()

    observation_minutes = tuple(profile.observation_minutes)
    event_types = tuple(profile.event_types)
    results = []

    for scenario in batch.scenarios:
        if scenario.split not in ALLOWED_SPLITS:
            raise ValueError("Unexpected Cycle 3 split")

        events = assemble_cycle3_background_events(
            base_seed=seed,
            sector=scenario.industry,
            asset_id=scenario.asset_id,
            use_case_id=scenario.use_case_id,
            scenario_id=scenario.scenario_id,
            scenario_seed=scenario.scenario_seed,
            split=scenario.split,
        )

        quality = evaluate_cycle3_evidence_quality(
            events,
            required_event_types=event_types,
        )

        schedule_reasons = _audit_schedule(
            events,
            scenario_id=scenario.scenario_id,
            scenario_seed=scenario.scenario_seed,
            split=scenario.split,
            asset_id=scenario.asset_id,
            observation_minutes=observation_minutes,
            event_types=event_types,
        )

        results.append(
            Cycle3ScenarioEvidenceResult(
                scenario_id=scenario.scenario_id,
                sector=scenario.industry,
                asset_id=scenario.asset_id,
                use_case_id=scenario.use_case_id,
                variant=scenario.variant,
                split=scenario.split,
                events=events,
                quality=quality,
                schedule_reasons=schedule_reasons,
            )
        )

    return Cycle3EvidenceIntegration(
        version=batch.version,
        seed=seed,
        scenarios=tuple(results),
    )
