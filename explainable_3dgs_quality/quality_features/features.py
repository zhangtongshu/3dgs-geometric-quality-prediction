from __future__ import annotations

from typing import Any

from quality_scene.schema import FEATURE_COLUMNS


def empty_feature_template() -> list[str]:
    return ["unit_id", "x", "y", "z", *FEATURE_COLUMNS, "target_error", "quality_label"]


def compute_local_observability(row: dict[str, Any]) -> float:
    visible_score = min(float(row["view_coverage"]), 1.0)
    angle_score = min(float(row["intersection_angle"]) / 35.0, 1.0)
    texture_score = min(float(row["texture_strength"]), 1.0)
    depth_score = min(float(row["depth_consistency"]), 1.0)
    reproj_penalty = min(float(row["reprojection_error"]) / 3.0, 1.0)
    occlusion_penalty = min(float(row["occlusion_probability"]), 1.0)
    score = (
        0.25 * visible_score
        + 0.20 * angle_score
        + 0.20 * texture_score
        + 0.15 * depth_score
        - 0.10 * reproj_penalty
        - 0.10 * occlusion_penalty
    )
    return round(max(0.0, min(1.0, score)), 6)
