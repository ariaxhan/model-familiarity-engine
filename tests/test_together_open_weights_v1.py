"""Second experiment validates offline and claims no certification it has not earned."""

import runpy
from pathlib import Path

ROOT = Path(__file__).parents[1]


def test_second_experiment_validates_offline_and_stays_blocked(capsys):
    mod = runpy.run_path(str(ROOT / "experiments" / "together_open_weights_v1.py"))
    assert mod["main"]() == 0
    out = capsys.readouterr().out
    assert "DRY RUN: no model API was called." in out
    assert "measured NOT CERTIFIED -> BLOCKED" in out
    assert "study protocol sha256 " in out


def test_second_experiment_differs_from_public_bedrock_v1():
    from model_familiarity import study

    cfg = study.load_config(ROOT / "configs" / "studies" / "together-open-weights-v1.yaml")
    bedrock = runpy.run_path(str(ROOT / "experiments" / "public_bedrock_v1.py"))
    assert cfg["status"] == "draft"
    assert not set(cfg["subjects"]) & set(bedrock["DEFAULT_MODELS"])
    assert set(study.resolve_challenges(cfg)).isdisjoint(bedrock["PUBLIC_TASK_IDS"])
