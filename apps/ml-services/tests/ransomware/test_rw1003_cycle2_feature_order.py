import math

from config.ransomware.rw1002_feature_contract import EXPECTED_FEATURES
from config.ransomware.rw1003_canonical_inference_cycle2 import (
    _build_catboost_features,
    canonical_inference,
)


def test_cycle2_catboost_feature_order_matches_training_contract():
    """Cycle 2 CatBoost inference must use sorted training feature order."""

    features = {
        name: index
        for index, name in enumerate(sorted(EXPECTED_FEATURES))
    }

    industry = "energy"
    site_types = "refinery"

    actual = _build_catboost_features(
        observable_features=features,
        industry=industry,
        site_types=site_types,
    )

    expected = [
        features[name]
        for name in sorted(EXPECTED_FEATURES)
    ] + [industry, site_types]

    assert len(actual) == 56
    assert actual == expected


def test_cycle2_canonical_inference_smoke_and_safety_contract():
    """Exercise rw0906_v2 inference with synthetic input only."""

    features = {name: 0.0 for name in EXPECTED_FEATURES}

    result = canonical_inference(
        observable_features=features,
        industry="energy",
        site_types="refinery",
        rule_score=0.1,
        anomaly_score=0.2,
        graph_score=0.15,
        sector="energy",
    )

    assert result["bundle_version"] == "rw0906_v2"
    assert result["task"] == "RW-100-3"
    assert result["sector"] == "energy"
    assert result["decision"] in {"normal", "investigate", "high_risk"}

    for probability in result["probabilities"].values():
        assert math.isfinite(probability)
        assert 0.0 <= probability <= 1.0

    assert result["components"]["temporal_score"] is None
    assert result["components"]["temporal_missing"] == 1

    explanation = result["explanation"]
    assert explanation["method"] == "component_score_transparency"
    assert explanation["decision"] == result["decision"]
    assert explanation["component_scores"]["rule"] == result["components"]["rule_score"]
    assert explanation["component_scores"]["anomaly"] == result["components"]["anomaly_score"]
    assert explanation["component_scores"]["catboost"] == result["components"]["catboost_score"]
    assert explanation["component_scores"]["graph"] == result["components"]["graph_score"]
    assert explanation["component_scores"]["temporal"] is None
    assert explanation["calibrated_probability"] == result["probabilities"]["calibrated"]
    assert explanation["investigate_threshold"] == result["thresholds"]["investigate"]
    assert explanation["high_risk_threshold"] == result["thresholds"]["high_risk"]
    assert explanation["unavailable_components"] == ["temporal"]
    assert explanation["feature_level_attribution_available"] is False
    assert explanation["full_ensemble_shap_available"] is False

    contract = result["runtime_contract"]
    assert contract["synthetic_only"] is True
    assert contract["human_approval_required"] is True
    assert contract["real_action_executed"] is False
    assert contract["operational_state_claimed"] is False
    assert contract["physical_safety_determination"] == "not_determined"