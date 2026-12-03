#!/usr/bin/env python3
"""Second experiment: Together open-weights panel on the 8 frozen LHCR challenges.

Differs from public_bedrock_v1 on both axes: subject model families (Together serverless
open-weights generations, pilot.TOGETHER_SUBJECT_MODELS) and challenge set (the 8 frozen
LHCR challenges scored by the certified five-dimension evaluator, not the 3 public
synthetic tasks). Study plan: configs/studies/together-open-weights-v1.yaml.

Offline only. Validates the study, prints the plan and the study protocol hash, and reports
certification state. There is no live mode: the study stays a draft until the instrument
earns a certified verdict and a reviewer freezes the protocol hash in the config.

Run:  uv run python experiments/together_open_weights_v1.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_ROOT = REPO_ROOT / "src"
if str(SRC_ROOT) not in sys.path:
    sys.path.insert(0, str(SRC_ROOT))

STUDY_CONFIG = REPO_ROOT / "configs" / "studies" / "together-open-weights-v1.yaml"


def study_protocol_hash(cfg: dict, instrument_hash: str) -> str:
    """SHA-256 over the canonical study config bound to the live instrument hash."""
    payload = {"study": cfg, "instrument_protocol_hash": instrument_hash}
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def main() -> int:
    from model_familiarity import study
    from model_familiarity.instrument_health import protocol_hash

    cfg = study.load_config(STUDY_CONFIG)
    errors, warnings = study.validate_config(cfg)
    for w in warnings:
        print(f"WARN: {w}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    print(study.render_plan(cfg, STUDY_CONFIG))
    state, _ = study._certification_state(cfg, STUDY_CONFIG)
    print(f"study protocol sha256 {study_protocol_hash(cfg, protocol_hash())}")
    print(f"certification state . {state.split(': ', 1)[-1]} (status {cfg['status']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
