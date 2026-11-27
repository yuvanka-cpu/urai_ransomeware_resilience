import json

import pytest

from config.ransomware import catboost_trainer


def test_tampered_split_assignment_is_rejected(tmp_path, monkeypatch):
    original_path = catboost_trainer.MANIFEST_PATH
    manifest = json.loads(original_path.read_text(encoding="utf-8"))

    assignment = next(
        item for item in manifest["assignments"]
        if item["split"] == "train"
    )
    assignment["split"] = "validation"

    tampered_path = tmp_path / "tampered_manifest.json"
    tampered_path.write_text(json.dumps(manifest), encoding="utf-8")

    monkeypatch.setattr(
        catboost_trainer,
        "MANIFEST_PATH",
        tampered_path,
    )

    with pytest.raises(ValueError, match="Frozen scenario mismatch"):
        catboost_trainer.load_and_verify_scenarios()
