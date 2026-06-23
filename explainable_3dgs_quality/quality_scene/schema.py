from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class SceneManifest:
    scene_id: str
    description: str = ""
    images: list[str] = field(default_factory=list)
    camera_poses: str | None = None
    sfm: str | None = None
    gaussians: str | None = None
    ground_truth: str | None = None
    weak_truth: str | None = None
    coordinate_reference_system: str | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class SpatialUnit:
    unit_id: str
    unit_type: str
    x: float
    y: float
    z: float
    size: float
    area: float | None = None
    source: str | None = None

    def to_row(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PredictionResult:
    unit_id: str
    x: float
    y: float
    z: float
    predicted_error: float
    quality_label: str
    risk_type: str
    local_observability: float
    main_explanation: str

    def to_row(self) -> dict[str, Any]:
        return asdict(self)


REQUIRED_FEATURE_COLUMNS = ["unit_id", "x", "y", "z"]

CORE_FEATURE_COLUMNS = [
    "view_coverage",
    "intersection_angle",
    "camera_distance",
    "reprojection_error",
    "texture_strength",
    "occlusion_probability",
    "gaussian_scale",
    "depth_consistency",
]

FEATURE_GROUPS = {
    "core_formula": CORE_FEATURE_COLUMNS,
    "observation_geometry": [
    "visible_image_count",
    "mean_camera_distance",
    "max_intersection_angle",
    "mean_intersection_angle",
    "view_direction_entropy",
    "camera_direction_dispersion",
    ],
    "image_quality": [
    "image_gradient",
    "local_feature_density",
    "brightness_variation",
    "shadow_ratio",
    "specular_low_texture_score",
    "low_texture_score",
    ],
    "sfm_photogrammetry": [
    "sparse_point_density",
    "camera_pose_covariance",
    "track_length",
    "bundle_adjustment_residual",
    ],
    "gaussian_model": [
    "gaussian_density",
    "gaussian_mean_scale",
    "gaussian_anisotropy",
    "opacity_mean",
    "opacity_std",
    "local_rendered_depth_variance",
    "multi_view_depth_consistency",
    ],
    "derived": [
    "local_observability",
    ],
}

FEATURE_COLUMNS = [
    column
    for group_columns in FEATURE_GROUPS.values()
    for column in group_columns
]

TARGET_COLUMNS = ["target_error", "quality_label"]


def validate_feature_rows(rows: list[dict[str, Any]], require_target: bool = False) -> None:
    if not rows:
        return
    columns = set(rows[0])
    missing = [name for name in REQUIRED_FEATURE_COLUMNS if name not in columns]
    if missing:
        raise ValueError(f"Feature table missing required columns: {missing}")
    if require_target and not any(name in columns for name in TARGET_COLUMNS):
        raise ValueError("Feature table must include target_error or quality_label.")
