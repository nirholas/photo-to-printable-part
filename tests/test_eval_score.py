"""eval/score.py: a resumed live run reloads earlier scores from results-live.json."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def _score_module() -> Any:
    spec = importlib.util.spec_from_file_location("eval_score", ROOT / "eval" / "score.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules["eval_score"] = module
    spec.loader.exec_module(module)
    return module


def test_score_round_trips_through_json() -> None:
    score = _score_module()
    original = score.Score(
        object="m8-washer",
        found=2,
        features=3,
        mean_error_pct=1.5,
        max_error_pct=3.0,
        bbox_error_pct=0.4,
        printable=True,
        rounds=2,
        final_round=1,
        cost_usd=0.41,
        cost_source="api",
        seconds=1234.5,
        details=[score.FeatureScore("hole", 8.4, "hole_d", 8.5, 1.2)],
    )
    loaded = score.Score.from_dict(json.loads(json.dumps(original.to_dict())))
    assert loaded == original
    assert isinstance(loaded.details[0], score.FeatureScore)
