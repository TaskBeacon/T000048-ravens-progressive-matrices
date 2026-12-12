from __future__ import annotations

import random
from typing import Any, Iterable

from psychopy import logging
from psychopy.visual import Circle, Polygon, Rect, TextStim

OPTION_KEY_ORDER = ("1", "2", "3", "4")
OPTION_POSITION_ORDER = ("top_left", "top_right", "bottom_left", "bottom_right")

DEFAULT_OPTION_KEY_MAP = {
    "top_left": "1",
    "top_right": "2",
    "bottom_left": "3",
    "bottom_right": "4",
}

DEFAULT_MATRIX_POSITIONS = {
    "top_left": (-132.0, 180.0),
    "top_center": (0.0, 180.0),
    "top_right": (132.0, 180.0),
    "middle_left": (-132.0, 68.0),
    "middle_center": (0.0, 68.0),
    "middle_right": (132.0, 68.0),
    "bottom_left": (-132.0, -44.0),
    "bottom_center": (0.0, -44.0),
    "bottom_right": (132.0, -44.0),
}

DEFAULT_OPTION_POSITIONS = {
    "top_left": (-180.0, -148.0),
    "top_right": (180.0, -148.0),
    "bottom_left": (-180.0, -248.0),
    "bottom_right": (180.0, -248.0),
}

DEFAULT_MATRIX_PANEL_SIZE = 88.0
DEFAULT_OPTION_PANEL_SIZE = (132.0, 88.0)

DEFAULT_TRIAL_BANK: dict[str, dict[str, Any]] = {
    "practice_01": {'practice': True, 'category': 'practice', 'template': 'shape_cols_count_rows', 'shape_cycle': ['square', 'triangle', 'diamond'], 'count_cycle': [1, 2, 3], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "practice_02": {'practice': True, 'category': 'practice', 'template': 'shape_rows_count_cols', 'shape_cycle': ['triangle', 'diamond', 'square'], 'count_cycle': [1, 3, 2], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "practice_03": {'practice': True, 'category': 'practice', 'template': 'shape_cols_count_rows_rotation_phase', 'shape_cycle': ['diamond', 'square', 'triangle'], 'count_cycle': [2, 1, 3], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "easy_01": {'practice': False, 'category': 'easy', 'template': 'shape_cols_count_rows', 'shape_cycle': ['square', 'triangle', 'diamond'], 'count_cycle': [3, 1, 2], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "easy_02": {'practice': False, 'category': 'easy', 'template': 'shape_rows_count_cols', 'shape_cycle': ['triangle', 'square', 'diamond'], 'count_cycle': [3, 1, 2], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "easy_03": {'practice': False, 'category': 'easy', 'template': 'shape_cols_count_rows', 'shape_cycle': ['diamond', 'triangle', 'square'], 'count_cycle': [3, 2, 1], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "easy_04": {'practice': False, 'category': 'easy', 'template': 'shape_rows_count_cols', 'shape_cycle': ['square', 'diamond', 'triangle'], 'count_cycle': [1, 2, 3], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'horizontal', 'symbol_size_scale': 0.18},
    "medium_01": {'practice': False, 'category': 'medium', 'template': 'shape_cols_count_rows_rotation_phase', 'shape_cycle': ['square', 'diamond', 'triangle'], 'count_cycle': [1, 3, 2], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'vertical', 'symbol_size_scale': 0.18},
    "medium_02": {'practice': False, 'category': 'medium', 'template': 'shape_rows_count_cols_rotation_phase', 'shape_cycle': ['triangle', 'square', 'diamond'], 'count_cycle': [2, 1, 3], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'vertical', 'symbol_size_scale': 0.18},
    "medium_03": {'practice': False, 'category': 'medium', 'template': 'shape_cols_count_rows_rotation_phase', 'shape_cycle': ['diamond', 'triangle', 'square'], 'count_cycle': [2, 3, 1], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'vertical', 'symbol_size_scale': 0.18},
    "medium_04": {'practice': False, 'category': 'medium', 'template': 'shape_rows_count_cols_rotation', 'shape_cycle': ['square', 'triangle', 'diamond'], 'count_cycle': [3, 1, 2], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'vertical', 'symbol_size_scale': 0.18},
    "hard_01": {'practice': False, 'category': 'hard', 'template': 'shape_cols_count_rows_rotation_phase', 'shape_cycle': ['diamond', 'square', 'triangle'], 'count_cycle': [3, 2, 1], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'triad', 'symbol_size_scale': 0.18},
    "hard_02": {'practice': False, 'category': 'hard', 'template': 'shape_rows_count_cols_rotation_phase', 'shape_cycle': ['triangle', 'diamond', 'square'], 'count_cycle': [1, 2, 3], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'triad', 'symbol_size_scale': 0.18},
    "hard_03": {'practice': False, 'category': 'hard', 'template': 'shape_cols_count_rows_rotation_phase', 'shape_cycle': ['square', 'triangle', 'diamond'], 'count_cycle': [1, 3, 2], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'triad', 'symbol_size_scale': 0.18},
    "hard_04": {'practice': False, 'category': 'hard', 'template': 'shape_rows_count_cols_rotation_phase', 'shape_cycle': ['diamond', 'triangle', 'square'], 'count_cycle': [2, 1, 3], 'rotation_cycle': [0, 30, 60], 'symbol_layout': 'triad', 'symbol_size_scale': 0.18},
}


def parse_condition(condition: Any) -> str:
    if isinstance(condition, dict):
        return str(condition.get("condition", condition.get("condition_label", "practice_01")))
    if isinstance(condition, tuple) and condition:
        return str(condition[0])
    return str(condition)


def _coerce_position(value: Any, fallback: tuple[float, float]) -> tuple[float, float]:
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return float(value[0]), float(value[1])
        except Exception:
            return fallback
    return fallback


def _coerce_size(value: Any, fallback: tuple[float, float]) -> tuple[float, float]:
    if isinstance(value, (list, tuple)) and len(value) >= 2:
        try:
            return float(value[0]), float(value[1])
        except Exception:
            return fallback
    if isinstance(value, (int, float)):
        size = float(value)
        return size, size
    return fallback


def _coerce_sequence(value: Any, default: Iterable[Any]) -> list[Any]:
    if isinstance(value, (list, tuple)):
        items = list(value)
        if items:
            return items
    return list(default)


def get_trial_spec(settings: Any, condition_label: str) -> dict[str, Any]:
    trial_bank = dict(getattr(settings, "trial_bank", {}) or {})
    if not trial_bank and isinstance(getattr(settings, "item_bank", None), dict):
        trial_bank = dict(getattr(settings, "item_bank", {}) or {})
    if not trial_bank:
        trial_bank = dict(DEFAULT_TRIAL_BANK)

    label = str(condition_label)
    if label not in trial_bank:
        raise KeyError(f"Unknown Raven trial label: {label!r}")

    spec = dict(trial_bank[label])
    spec["condition_label"] = label
    spec["practice"] = bool(spec.get("practice", False))
    spec["category"] = str(spec.get("category", "practice" if spec["practice"] else "scored"))
    spec["template"] = str(spec.get("template", "shape_cols_count_rows_rotation"))
    spec["shape_cycle"] = [str(item) for item in _coerce_sequence(spec.get("shape_cycle"), ("square", "triangle", "diamond"))]
    spec["count_cycle"] = [int(item) for item in _coerce_sequence(spec.get("count_cycle"), (1, 2, 3))]
    spec["rotation_cycle"] = [float(item) for item in _coerce_sequence(spec.get("rotation_cycle"), (0.0, 30.0, 60.0))]
    spec["symbol_layout"] = str(spec.get("symbol_layout", "horizontal"))
    spec["symbol_color"] = str(spec.get("symbol_color", "#111111"))
    spec["panel_fill_color"] = str(spec.get("panel_fill_color", "#F6F6F6"))
    spec["panel_line_color"] = str(spec.get("panel_line_color", "#111111"))
    spec["panel_line_width"] = float(spec.get("panel_line_width", 2.0))
    spec["symbol_size_scale"] = float(spec.get("symbol_size_scale", 0.24))
    spec["symbol_line_width"] = float(spec.get("symbol_line_width", 2.0))
    return spec


def _feature_index(template: str, row: int, col: int) -> tuple[int, int, int]:
    if template == "shape_cols_count_fixed":
        return col, 0, 0
    if template == "shape_rows_count_fixed":
        return row, 0, 0
    if template == "shape_rows_count_cols":
        return row, col, 0
    if template == "shape_cols_count_rows":
        return col, row, 0
    if template == "shape_rows_count_cols_rotation":
        return row, col, row + col
    if template == "shape_cols_count_rows_rotation_phase":
        return col, row, (2 * row) + col
    if template == "shape_rows_count_cols_rotation_phase":
        return row, col, (2 * row) + col
    return col, row, row + col


def _resolve_feature(spec: dict[str, Any], row: int, col: int) -> dict[str, Any]:
    shape_idx, count_idx, rotation_idx = _feature_index(str(spec.get("template", "")), row, col)
    shape_cycle = list(spec["shape_cycle"])
    count_cycle = list(spec["count_cycle"])
    rotation_cycle = list(spec["rotation_cycle"])
    shape = str(shape_cycle[shape_idx % len(shape_cycle)])
    count = int(count_cycle[count_idx % len(count_cycle)])
    rotation = float(rotation_cycle[rotation_idx % len(rotation_cycle)])
    return {
        "shape": shape,
        "count": count,
        "rotation": rotation,
        "layout": str(spec["symbol_layout"]),
    }


def _feature_signature(feature: dict[str, Any]) -> tuple[Any, ...]:
    return (
        str(feature.get("shape", "")),
        int(feature.get("count", 0)),
        round(float(feature.get("rotation", 0.0)), 4),
        str(feature.get("layout", "")),
    )


def option_order(spec: dict[str, Any], seed: int) -> list[dict[str, Any]]:
    """Balance the answer position in each four-item level, independently of trial IDs."""
    correct = _resolve_feature(spec, 2, 2)
    shape, count, angle = [spec[k] for k in ("shape_cycle", "count_cycle", "rotation_cycle")]
    if any(len(set(v)) != 3 for v in (shape, count, angle)):
        raise ValueError("Each feature must have three distinct values")
    variants = [
        dict(correct, shape=shape[0]),
        dict(correct, count=count[0]),
        dict(correct, rotation=angle[(angle.index(correct["rotation"]) + 1) % 3]),
    ]
    label = spec["condition_label"]
    level, index = label.split("_")
    rng = random.Random(seed + sum(ord(c) for c in level))
    keys = list(range(4))
    rng.shuffle(keys)
    for _ in range(int(index)):
        rng.shuffle(variants)
    variants.insert(keys[int(index)-1], correct)
    return variants


def _symbol_positions(count: int, layout: str, spread: float) -> list[tuple[float, float]]:
    count = max(1, int(count))
    if count == 1:
        return [(0.0, 0.0)]

    if layout == "vertical":
        if count == 2:
            return [(0.0, spread / 2.0), (0.0, -spread / 2.0)]
        if count == 3:
            return [(0.0, spread), (0.0, 0.0), (0.0, -spread)]

    if layout == "triad" and count >= 3:
        return [(0.0, spread * 0.85), (-spread * 0.8, -spread * 0.55), (spread * 0.8, -spread * 0.55)]

    if count == 2:
        return [(-spread / 2.0, 0.0), (spread / 2.0, 0.0)]
    if count == 3:
        return [(-spread, 0.0), (0.0, 0.0), (spread, 0.0)]

    positions: list[tuple[float, float]] = []
    for idx in range(count):
        x = (idx - (count - 1) / 2.0) * spread
        positions.append((x, 0.0))
    return positions


def _build_symbol(
    *,
    win,
    center: tuple[float, float],
    shape: str,
    rotation: float,
    size: float,
    color: str,
    line_width: float,
) -> Any:
    x, y = center
    if shape == "square":
        return Rect(
            win=win,
            pos=(x, y),
            width=size,
            height=size,
            ori=rotation,
            fillColor=color,
            lineColor=color,
            lineWidth=line_width,
        )
    if shape == "diamond":
        return Rect(
            win=win,
            pos=(x, y),
            width=size,
            height=size,
            ori=rotation + 45.0,
            fillColor=color,
            lineColor=color,
            lineWidth=line_width,
        )
    if shape == "triangle":
        return Polygon(
            win=win,
            pos=(x, y),
            edges=3,
            radius=size * 0.55,
            ori=rotation,
            fillColor=color,
            lineColor=color,
            lineWidth=line_width,
        )
    if shape == "pentagon":
        return Polygon(
            win=win,
            pos=(x, y),
            edges=5,
            radius=size * 0.55,
            ori=rotation,
            fillColor=color,
            lineColor=color,
            lineWidth=line_width,
        )
    return Circle(
        win=win,
        pos=(x, y),
        radius=size * 0.35,
        fillColor=color,
        lineColor=color,
        lineWidth=line_width,
    )


def _build_symbol_cluster(
    *,
    win,
    center: tuple[float, float],
    feature: dict[str, Any],
    symbol_size: float,
    symbol_color: str,
    line_width: float,
) -> list[Any]:
    layout = str(feature.get("layout", "horizontal"))
    count = int(feature.get("count", 1))
    rotation = float(feature.get("rotation", 0.0))
    shape = str(feature.get("shape", "square"))
    spread = float(symbol_size) * 1.65
    offsets = _symbol_positions(count, layout, spread)
    stimuli: list[Any] = []
    for dx, dy in offsets:
        stimuli.append(
            _build_symbol(
                win=win,
                center=(center[0] + dx, center[1] + dy),
                shape=shape,
                rotation=rotation,
                size=symbol_size,
                color=symbol_color,
                line_width=line_width,
            )
        )
    return stimuli


def _build_panel(
    *,
    win,
    pos: tuple[float, float],
    size: tuple[float, float],
    fill_color: str,
    line_color: str,
    line_width: float,
) -> Rect:
    return Rect(
        win=win,
        pos=pos,
        width=size[0],
        height=size[1],
        fillColor=fill_color,
        lineColor=line_color,
        lineWidth=line_width,
    )


def build_matrix_scene(
    *,
    win,
    settings: Any,
    trial_id: int,
    block_idx: int,
    trial_spec: dict[str, Any],
    show_numbers: bool,
    show_clock_warning: bool = False,
) -> dict[str, Any]:
    """Build the 3x3 matrix and the four answer cards for a Raven-style item."""
    layout = dict(getattr(settings, "layout", {}) or {})
    option_key_map = dict(getattr(settings, "option_key_map", {}) or {})
    if not option_key_map and isinstance(layout.get("option_key_map"), dict):
        option_key_map = dict(layout.get("option_key_map", {}) or {})
    if not option_key_map:
        option_key_map = dict(DEFAULT_OPTION_KEY_MAP)
    for position, default_key in DEFAULT_OPTION_KEY_MAP.items():
        option_key_map.setdefault(position, default_key)

    matrix_positions_cfg = dict(layout.get("matrix_positions_px", {}) or {})
    option_positions_cfg = dict(layout.get("option_positions_px", {}) or {})
    matrix_panel_size = _coerce_size(layout.get("matrix_panel_size_px", DEFAULT_MATRIX_PANEL_SIZE), (DEFAULT_MATRIX_PANEL_SIZE, DEFAULT_MATRIX_PANEL_SIZE))
    option_panel_size = _coerce_size(layout.get("option_panel_size_px", DEFAULT_OPTION_PANEL_SIZE), DEFAULT_OPTION_PANEL_SIZE)
    symbol_size_scale = float(layout.get("symbol_size_scale", trial_spec.get("symbol_size_scale", 0.24)))
    panel_fill_color = str(layout.get("panel_fill_color", trial_spec.get("panel_fill_color", "#F6F6F6")))
    panel_line_color = str(layout.get("panel_line_color", trial_spec.get("panel_line_color", "#111111")))
    panel_line_width = float(layout.get("panel_line_width", trial_spec.get("panel_line_width", 2.0)))
    option_fill_color = str(layout.get("option_fill_color", panel_fill_color))
    option_line_color = str(layout.get("option_line_color", panel_line_color))
    option_line_width = float(layout.get("option_line_width", panel_line_width))
    symbol_color = str(layout.get("symbol_color", trial_spec.get("symbol_color", "#111111")))
    symbol_line_width = float(layout.get("symbol_line_width", trial_spec.get("symbol_line_width", 2.0)))
    number_color = str(layout.get("number_color", "#444444"))
    number_height = float(layout.get("number_height_px", 18.0))
    number_font = str(layout.get("number_font", "Arial"))

    matrix_cells: list[dict[str, Any]] = []
    stimuli: list[Any] = []

    for row, row_name in enumerate(("top", "middle", "bottom")):
        for col, col_name in enumerate(("left", "center", "right")):
            cell_name = f"{row_name}_{col_name}"
            pos = _coerce_position(
                matrix_positions_cfg.get(cell_name),
                DEFAULT_MATRIX_POSITIONS[f"{row_name}_{col_name}"],
            )
            feature = _resolve_feature(trial_spec, row, col)
            is_missing = row == 2 and col == 2
            panel = _build_panel(
                win=win,
                pos=pos,
                size=matrix_panel_size,
                fill_color=panel_fill_color,
                line_color=panel_line_color,
                line_width=panel_line_width,
            )
            stimuli.append(panel)
            if not is_missing:
                symbol_size = float(min(matrix_panel_size)) * symbol_size_scale
                stimuli.extend(
                    _build_symbol_cluster(
                        win=win,
                        center=pos,
                        feature=feature,
                        symbol_size=symbol_size,
                        symbol_color=symbol_color,
                        line_width=symbol_line_width,
                    )
                )
            matrix_cells.append(
                {
                    "cell": cell_name,
                    "pos": [float(pos[0]), float(pos[1])],
                    "feature": feature,
                    "is_missing": is_missing,
                }
            )

    correct_feature = _resolve_feature(trial_spec, 2, 2)
    options = option_order(trial_spec, int(settings.block_seed[block_idx]))

    option_records: list[dict[str, Any]] = []
    correct_key = ""
    correct_position = ""
    option_position_label_map = {
        "top_left": "top-left",
        "top_right": "top-right",
        "bottom_left": "bottom-left",
        "bottom_right": "bottom-right",
    }

    for position_name, feature in zip(OPTION_POSITION_ORDER, options, strict=True):
        pos = _coerce_position(option_positions_cfg.get(position_name), DEFAULT_OPTION_POSITIONS[position_name])
        panel = _build_panel(
            win=win,
            pos=pos,
            size=option_panel_size,
            fill_color=option_fill_color,
            line_color=option_line_color,
            line_width=option_line_width,
        )
        stimuli.append(panel)
        symbol_size = float(min(option_panel_size)) * symbol_size_scale
        stimuli.extend(
            _build_symbol_cluster(
                win=win,
                center=pos,
                feature=feature,
                symbol_size=symbol_size,
                symbol_color=symbol_color,
                line_width=symbol_line_width,
            )
        )

        key_label = str(option_key_map.get(position_name, ""))
        if not key_label:
            raise ValueError(f"Missing response key for option position {position_name!r}.")
        if show_numbers:
            number_text = TextStim(
                win=win,
                text=key_label,
                pos=(pos[0] - option_panel_size[0] * 0.38, pos[1] + option_panel_size[1] * 0.32),
                color=number_color,
                height=number_height,
                font=number_font,
                alignText="center",
                anchorHoriz="center",
                anchorVert="center",
            )
            stimuli.append(number_text)

        is_correct = _feature_signature(feature) == _feature_signature(correct_feature)
        if is_correct:
            correct_key = key_label
            correct_position = position_name

        option_records.append(
            {
                "position": position_name,
                "position_label": option_position_label_map[position_name],
                "key": key_label,
                "feature": feature,
                "is_correct": is_correct,
                "pos": [float(pos[0]), float(pos[1])],
            }
        )

    if not correct_key:
        raise RuntimeError(f"Failed to assign the correct option for {trial_spec['condition_label']!r}.")

    logging.data(
        "[Raven] trial=%s condition=%s correct_key=%s template=%s"
        % (trial_id, trial_spec["condition_label"], correct_key, trial_spec["template"])
    )

    return {
        "stimuli": stimuli,
        "matrix_cells": matrix_cells,
        "options": option_records,
        "correct_key": correct_key,
        "correct_position": correct_position,
        "correct_label": option_position_label_map[correct_position],
        "display_order": [record["position_label"] for record in option_records],
        "template": str(trial_spec["template"]),
        "category": str(trial_spec["category"]),
        "practice": bool(trial_spec["practice"]),
    }
