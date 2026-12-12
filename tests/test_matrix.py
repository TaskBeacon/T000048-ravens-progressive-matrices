from collections import Counter
from hashlib import sha256
from math import dist, sqrt
from pathlib import Path

import pytest
from psyflow import TaskSettings, load_config
from src.utils import DEFAULT_TRIAL_BANK, get_trial_spec, option_order, _resolve_feature, _symbol_positions

ROOT = Path(__file__).resolve().parents[1]
DIGEST = "85f510cf761e35c8035f7caf840d343ac234a03a0f38e6771e03b8d04095e3e8"


def rendered(f):
    # A diamond is a square rotated 45 degrees. Collapse all rotational aliases.
    triangle = f["shape"] == "triangle"
    angle = f["rotation"] + 45 * (f["shape"] == "diamond")
    return triangle, f["count"], angle % (120 if triangle else 90)


@pytest.mark.parametrize("path", sorted((ROOT / "config").glob("config*.yaml")), ids=lambda p: p.stem)
def test_matrix_bank(path):
    settings = TaskSettings.from_dict(load_config(str(path))["task_config"])
    assert list(settings.block_seed) == [15613]
    assert (settings.response_open_duration, settings.response_warning_duration) == (25, 5)
    assert len(settings.conditions) == (15 if path.name == "config.yaml" else 6)
    keys, records, grids = [], [], set()
    for i, label in enumerate(settings.conditions):
        spec = get_trial_spec(settings, label)
        assert spec["practice"] == (i < 3)
        expected = _resolve_feature(spec, 2, 2)
        items = option_order(spec, settings.block_seed[0])
        assert len(set(map(rendered, items))) == len(items) == 4
        assert items.count(expected) == 1
        key = items.index(expected) + 1
        keys.append(key)
        grid = [_resolve_feature(spec, k // 3, k % 3) for k in range(8)]
        grids.add(tuple((rendered(f), f["layout"]) for f in grid))
        for f in grid + items:
            size = spec["symbol_size_scale"] * 88
            radius = size / sqrt(2) + spec["symbol_line_width"] / 2
            coords = _symbol_positions(f["count"], f["layout"], size * 1.65)
            for idx, pt in enumerate(coords):
                assert max(map(abs, pt)) + radius < 43
                assert all(dist(pt, other) > 2 * radius for other in coords[:idx])
        choices = ",".join(f"{x['shape']}/{x['count']}/{x['rotation']:g}/{x['layout']}" for x in items)
        records.append(f"{label}:{key}:{choices}")
    assert len(grids) == len(records)
    if path.name == "config.yaml":
        assert Counter(keys[3:]) == Counter({i: 3 for i in range(1, 5)})
        assert sha256("|".join(records).encode()).hexdigest() == DIGEST


def test_options_stable_across_rebuilds():
    for label, raw in DEFAULT_TRIAL_BANK.items():
        spec = dict(raw, condition_label=label)
        assert option_order(spec, 17) == option_order(spec, 17)
        with pytest.raises(ValueError):
            option_order(dict(spec, count_cycle=[1, 1, 2]), 17)
