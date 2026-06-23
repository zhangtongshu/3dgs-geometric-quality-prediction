from __future__ import annotations

import math
from collections.abc import Sequence

import numpy as np

try:
    import cv2
except ImportError:  # pragma: no cover - exercised only before environment setup.
    cv2 = None

Vector3 = tuple[float, float, float]


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


def vector_between(origin: Vector3, target: Vector3) -> Vector3:
    vector = np.asarray(target, dtype=np.float64) - np.asarray(origin, dtype=np.float64)
    return tuple(vector.tolist())  # type: ignore[return-value]


def norm(vector: Vector3) -> float:
    return float(np.linalg.norm(np.asarray(vector, dtype=np.float64)))


def distance(a: Vector3, b: Vector3) -> float:
    return norm(vector_between(a, b))


def normalize(vector: Vector3) -> Vector3:
    array = np.asarray(vector, dtype=np.float64)
    length = float(np.linalg.norm(array))
    if length == 0.0:
        return (0.0, 0.0, 0.0)
    return tuple((array / length).tolist())  # type: ignore[return-value]


def angle_degrees(a: Vector3, b: Vector3) -> float:
    a_unit = np.asarray(normalize(a), dtype=np.float64)
    b_unit = np.asarray(normalize(b), dtype=np.float64)
    dot = float(np.dot(a_unit, b_unit))
    return math.degrees(math.acos(clamp(dot, -1.0, 1.0)))


def mean(values: Sequence[float]) -> float:
    if not values:
        return 0.0
    return float(np.mean(np.asarray(values, dtype=np.float64)))


def variance(values: Sequence[float]) -> float:
    if not values:
        return 0.0
    return float(np.var(np.asarray(values, dtype=np.float64)))


def std(values: Sequence[float]) -> float:
    if not values:
        return 0.0
    return float(np.std(np.asarray(values, dtype=np.float64)))


def visible_image_count(visibility_flags: Sequence[bool]) -> int:
    return sum(1 for flag in visibility_flags if flag)


def view_coverage(count: int, expected_views: int) -> float:
    if expected_views <= 0:
        return 0.0
    return clamp(count / expected_views)


def camera_distances(unit_center: Vector3, camera_positions: Sequence[Vector3]) -> list[float]:
    if not camera_positions:
        return []
    cameras = np.asarray(camera_positions, dtype=np.float64)
    center = np.asarray(unit_center, dtype=np.float64)
    return np.linalg.norm(cameras - center, axis=1).astype(float).tolist()


def intersection_angles(unit_center: Vector3, camera_positions: Sequence[Vector3]) -> list[float]:
    rays = np.asarray([normalize(vector_between(position, unit_center)) for position in camera_positions])
    if len(rays) < 2:
        return []
    angles: list[float] = []
    for i, ray_a in enumerate(rays):
        dots = np.clip(rays[i + 1 :] @ ray_a, -1.0, 1.0)
        angles.extend(np.degrees(np.arccos(dots)).astype(float).tolist())
    return angles


def direction_entropy(directions: Sequence[Vector3], bins: int = 8) -> float:
    if not directions or bins <= 0:
        return 0.0
    units = np.asarray([normalize(direction) for direction in directions], dtype=np.float64)
    angles = np.arctan2(units[:, 1], units[:, 0])
    counts, _ = np.histogram(angles, bins=bins, range=(-math.pi, math.pi))
    total = int(np.sum(counts))
    if total == 0:
        return 0.0
    entropy = 0.0
    for count in counts:
        if count:
            probability = count / total
            entropy -= probability * math.log(probability)
    return clamp(entropy / math.log(bins))


def direction_dispersion(directions: Sequence[Vector3]) -> float:
    if not directions:
        return 0.0
    unit_vectors = np.asarray([normalize(direction) for direction in directions], dtype=np.float64)
    resultant = np.mean(unit_vectors, axis=0)
    return clamp(1.0 - float(np.linalg.norm(resultant)))


def as_gray_patch(patch: Sequence[Sequence[float]]) -> np.ndarray:
    array = np.asarray(patch, dtype=np.float64)
    if array.size == 0:
        return np.empty((0, 0), dtype=np.float64)
    if array.ndim == 3:
        if cv2 is not None:
            array = cv2.cvtColor(array.astype(np.float32), cv2.COLOR_RGB2GRAY)
        else:
            array = np.mean(array, axis=2)
    if array.max(initial=0.0) > 1.0:
        array = array / 255.0
    return array.astype(np.float64)


def image_gradient(patch: Sequence[Sequence[float]]) -> float:
    gray = as_gray_patch(patch)
    if gray.shape[0] < 2 or gray.shape[1] < 2:
        return 0.0
    if cv2 is not None:
        sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
    else:
        sobel_y, sobel_x = np.gradient(gray)
    return float(np.mean(np.hypot(sobel_x, sobel_y)))


def texture_strength(patch: Sequence[Sequence[float]]) -> float:
    gray = as_gray_patch(patch)
    if gray.size == 0:
        return 0.0
    if cv2 is not None and min(gray.shape) >= 3:
        laplacian = cv2.Laplacian(gray, cv2.CV_64F)
        return float(np.std(laplacian))
    return float(np.std(gray))


def brightness_variation(patch: Sequence[Sequence[float]]) -> float:
    gray = as_gray_patch(patch)
    if gray.size == 0:
        return 0.0
    value_range = float(np.max(gray) - np.min(gray))
    scale = max(float(abs(np.max(gray))), float(abs(np.min(gray))), 1.0)
    return clamp(value_range / scale)


def shadow_ratio(patch: Sequence[Sequence[float]], threshold: float = 0.2) -> float:
    gray = as_gray_patch(patch)
    if gray.size == 0:
        return 0.0
    return float(np.mean(gray <= threshold))


def specular_ratio(patch: Sequence[Sequence[float]], threshold: float = 0.95) -> float:
    gray = as_gray_patch(patch)
    if gray.size == 0:
        return 0.0
    return float(np.mean(gray >= threshold))


def specular_low_texture_score(patch: Sequence[Sequence[float]]) -> float:
    return clamp(0.5 * specular_ratio(patch) + 0.5 * (1.0 - texture_strength(patch)))


def local_density(count: int, area_or_volume: float) -> float:
    if area_or_volume <= 0.0:
        return 0.0
    return count / area_or_volume


def mean_reprojection_error(errors: Sequence[float]) -> float:
    return mean([abs(error) for error in errors])


def gaussian_anisotropy(scales: Sequence[Vector3]) -> float:
    if not scales:
        return 0.0
    array = np.asarray(scales, dtype=np.float64)
    smallest = np.maximum(np.min(array, axis=1), 1e-12)
    ratios = np.max(array, axis=1) / smallest
    return float(np.mean(ratios))


def opacity_stats(opacities: Sequence[float]) -> tuple[float, float]:
    if not opacities:
        return 0.0, 0.0
    array = np.asarray(opacities, dtype=np.float64)
    return float(np.mean(array)), float(np.std(array))


def depth_variance(depths: Sequence[float]) -> float:
    return variance(depths)


def depth_consistency(depths: Sequence[float], tolerance: float = 0.05) -> float:
    if not depths:
        return 0.0
    depth_std = std(depths)
    if tolerance <= 0.0:
        return 1.0 if depth_std == 0.0 else 0.0
    return clamp(1.0 - depth_std / tolerance)


def summarize_observation_geometry(
    unit_center: Vector3,
    camera_positions: Sequence[Vector3],
    expected_views: int,
) -> dict[str, float]:
    distances = camera_distances(unit_center, camera_positions)
    angles = intersection_angles(unit_center, camera_positions)
    directions = [vector_between(position, unit_center) for position in camera_positions]
    count = len(camera_positions)
    return {
        "visible_image_count": float(count),
        "view_coverage": view_coverage(count, expected_views),
        "camera_distance": mean(distances),
        "mean_camera_distance": mean(distances),
        "intersection_angle": mean(angles),
        "mean_intersection_angle": mean(angles),
        "max_intersection_angle": max(angles) if angles else 0.0,
        "view_direction_entropy": direction_entropy(directions),
        "camera_direction_dispersion": direction_dispersion(directions),
    }
