from __future__ import annotations

import random
from typing import Any

from quality_features.features import compute_local_observability
from quality_predictor.quality import label_from_error


def synthetic_feature_row(unit_row: dict[str, Any], seed: int, quality_config: dict[str, float]) -> dict[str, Any]:
    rng = random.Random(f"{seed}:{unit_row['unit_id']}")
    visible = rng.randint(2, 12)
    texture = rng.uniform(0.05, 1.0)
    reprojection = rng.uniform(0.1, 3.0)
    gaussian_scale = rng.uniform(0.005, 0.08)
    occlusion_probability = rng.uniform(0.0, 1.0)
    camera_distance = rng.uniform(3.0, 30.0)
    intersection_angle = rng.uniform(3.0, 45.0)
    view_coverage = min(1.0, visible / 10.0)
    depth_consistency = rng.uniform(0.0, 1.0)
    low_texture_score = max(0.0, 1.0 - texture)
    shadow_ratio = rng.uniform(0.0, 0.6)

    row = {
        "unit_id": unit_row["unit_id"],
        "x": unit_row["x"],
        "y": unit_row["y"],
        "z": unit_row["z"],
        "view_coverage": view_coverage,
        "intersection_angle": intersection_angle,
        "camera_distance": camera_distance,
        "reprojection_error": reprojection,
        "texture_strength": texture,
        "occlusion_probability": occlusion_probability,
        "gaussian_scale": gaussian_scale,
        "depth_consistency": depth_consistency,
        "visible_image_count": visible,
        "mean_camera_distance": camera_distance,
        "max_intersection_angle": rng.uniform(5.0, 75.0),
        "mean_intersection_angle": intersection_angle,
        "view_direction_entropy": rng.uniform(0.0, 1.0),
        "camera_direction_dispersion": rng.uniform(0.0, 1.0),
        "image_gradient": texture * rng.uniform(0.6, 1.4),
        "local_feature_density": rng.uniform(0.0, 80.0) * texture,
        "brightness_variation": rng.uniform(0.02, 0.7),
        "shadow_ratio": shadow_ratio,
        "specular_low_texture_score": min(1.0, 0.6 * low_texture_score + 0.4 * rng.uniform(0.0, 1.0)),
        "low_texture_score": low_texture_score,
        "sparse_point_density": rng.uniform(0.0, 50.0),
        "camera_pose_covariance": rng.uniform(0.0, 0.05),
        "track_length": rng.uniform(1.0, 8.0),
        "bundle_adjustment_residual": reprojection * rng.uniform(0.7, 1.3),
        "gaussian_density": rng.uniform(5.0, 200.0),
        "gaussian_mean_scale": gaussian_scale,
        "gaussian_anisotropy": rng.uniform(1.0, 8.0),
        "opacity_mean": rng.uniform(0.05, 0.95),
        "opacity_std": rng.uniform(0.0, 0.35),
        "local_rendered_depth_variance": rng.uniform(0.0, 0.2),
        "multi_view_depth_consistency": depth_consistency,
    }
    row["local_observability"] = compute_local_observability(row)
    error = synthetic_target_error(row)
    row["target_error"] = error
    row["quality_label"] = label_from_error(
        error,
        quality_config["measurable_error_max"],
        quality_config["caution_error_max"],
    )
    return row


def synthetic_target_error(row: dict[str, Any]) -> float:
    observability = float(row["local_observability"])
    reprojection = float(row["reprojection_error"])
    scale = float(row["gaussian_scale"])
    occlusion = float(row["occlusion_probability"])
    depth_consistency = float(row["depth_consistency"])
    error = (
        0.015
        + 0.08 * (1.0 - observability)
        + 0.008 * reprojection
        + 0.30 * scale
        + 0.02 * occlusion
        + 0.015 * (1.0 - depth_consistency)
    )
    return round(error, 6)
