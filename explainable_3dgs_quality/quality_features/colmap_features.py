from __future__ import annotations

from pathlib import Path
from typing import Any

from quality_features.calculators import (
    direction_dispersion,
    direction_entropy,
    intersection_angles,
    mean,
    summarize_observation_geometry,
    vector_between,
)
from quality_features.features import compute_local_observability, empty_feature_template
from utils.colmap import camera_center, read_images_text, read_points3d_text
from utils.table_io import write_csv_rows


def extract_colmap_point_features(
    sparse_dir: str | Path,
    expected_views: int | None = None,
) -> list[dict[str, Any]]:
    sparse_path = Path(sparse_dir)
    images = read_images_text(sparse_path / "images.txt")
    points = read_points3d_text(sparse_path / "points3D.txt")
    centers = {image_id: camera_center(image) for image_id, image in images.items()}
    expected = expected_views or len(images)

    rows: list[dict[str, Any]] = []
    for point in points.values():
        visible_centers = [
            centers[image_id]
            for image_id, _point2d_idx in point.track
            if image_id in centers
        ]
        row = colmap_point_feature_row(point.point3d_id, point.xyz, point.error, point.track_length, visible_centers, expected)
        rows.append(row)
    return rows


def colmap_point_feature_row(
    point_id: int,
    xyz: tuple[float, float, float],
    reprojection_error: float,
    track_length: int,
    camera_positions: list[tuple[float, float, float]],
    expected_views: int,
) -> dict[str, Any]:
    observation = summarize_observation_geometry(xyz, camera_positions, expected_views)
    directions = [vector_between(position, xyz) for position in camera_positions]
    angles = intersection_angles(xyz, camera_positions)
    row: dict[str, Any] = {
        "unit_id": f"sfm_{point_id}",
        "x": xyz[0],
        "y": xyz[1],
        "z": xyz[2],
        "view_coverage": observation["view_coverage"],
        "intersection_angle": observation["intersection_angle"],
        "camera_distance": observation["camera_distance"],
        "reprojection_error": reprojection_error,
        "texture_strength": "",
        "occlusion_probability": "",
        "gaussian_scale": "",
        "depth_consistency": "",
        "visible_image_count": int(observation["visible_image_count"]),
        "mean_camera_distance": observation["mean_camera_distance"],
        "max_intersection_angle": max(angles) if angles else 0.0,
        "mean_intersection_angle": mean(angles),
        "view_direction_entropy": direction_entropy(directions),
        "camera_direction_dispersion": direction_dispersion(directions),
        "image_gradient": "",
        "local_feature_density": "",
        "brightness_variation": "",
        "shadow_ratio": "",
        "specular_low_texture_score": "",
        "low_texture_score": "",
        "sparse_point_density": "",
        "camera_pose_covariance": "",
        "track_length": track_length,
        "bundle_adjustment_residual": reprojection_error,
        "gaussian_density": "",
        "gaussian_mean_scale": "",
        "gaussian_anisotropy": "",
        "opacity_mean": "",
        "opacity_std": "",
        "local_rendered_depth_variance": "",
        "multi_view_depth_consistency": "",
    }
    row["local_observability"] = compute_local_observability(
        {
            **row,
            "texture_strength": 0.0,
            "depth_consistency": 0.0,
            "occlusion_probability": 0.0,
        }
    )
    return row


def write_colmap_point_features(
    sparse_dir: str | Path,
    output: str | Path,
    expected_views: int | None = None,
) -> Path:
    rows = extract_colmap_point_features(sparse_dir, expected_views)
    return write_csv_rows(output, rows, fieldnames=empty_feature_template())
