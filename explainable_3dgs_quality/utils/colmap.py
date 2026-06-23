from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class ColmapCamera:
    camera_id: int
    model: str
    width: int
    height: int
    params: tuple[float, ...]


@dataclass(frozen=True)
class ColmapImage:
    image_id: int
    qvec: tuple[float, float, float, float]
    tvec: tuple[float, float, float]
    camera_id: int
    name: str
    observation_count: int
    triangulated_observation_count: int


@dataclass(frozen=True)
class ColmapPoint3D:
    point3d_id: int
    xyz: tuple[float, float, float]
    rgb: tuple[int, int, int]
    error: float
    track: tuple[tuple[int, int], ...]

    @property
    def track_length(self) -> int:
        return len(self.track)


def _data_lines(path: Path) -> list[str]:
    lines = []
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if line and not line.startswith("#"):
            lines.append(line)
    return lines


def read_cameras_text(path: str | Path) -> dict[int, ColmapCamera]:
    cameras: dict[int, ColmapCamera] = {}
    for line in _data_lines(Path(path)):
        parts = line.split()
        camera_id = int(parts[0])
        cameras[camera_id] = ColmapCamera(
            camera_id=camera_id,
            model=parts[1],
            width=int(parts[2]),
            height=int(parts[3]),
            params=tuple(float(value) for value in parts[4:]),
        )
    return cameras


def read_images_text(path: str | Path) -> dict[int, ColmapImage]:
    lines = _data_lines(Path(path))
    images: dict[int, ColmapImage] = {}
    for idx in range(0, len(lines), 2):
        header = lines[idx].split()
        observations = lines[idx + 1].split() if idx + 1 < len(lines) else []
        point_ids = observations[2::3]
        triangulated = sum(1 for point_id in point_ids if int(point_id) != -1)
        image_id = int(header[0])
        images[image_id] = ColmapImage(
            image_id=image_id,
            qvec=tuple(float(value) for value in header[1:5]),  # type: ignore[arg-type]
            tvec=tuple(float(value) for value in header[5:8]),  # type: ignore[arg-type]
            camera_id=int(header[8]),
            name=header[9],
            observation_count=len(point_ids),
            triangulated_observation_count=triangulated,
        )
    return images


def read_points3d_text(path: str | Path) -> dict[int, ColmapPoint3D]:
    points: dict[int, ColmapPoint3D] = {}
    for line in _data_lines(Path(path)):
        parts = line.split()
        point_id = int(parts[0])
        track_tokens = parts[8:]
        track = tuple(
            (int(track_tokens[idx]), int(track_tokens[idx + 1]))
            for idx in range(0, len(track_tokens), 2)
        )
        points[point_id] = ColmapPoint3D(
            point3d_id=point_id,
            xyz=tuple(float(value) for value in parts[1:4]),  # type: ignore[arg-type]
            rgb=tuple(int(value) for value in parts[4:7]),  # type: ignore[arg-type]
            error=float(parts[7]),
            track=track,
        )
    return points


def summarize_sparse_model(sparse_dir: str | Path) -> dict[str, float | int | str]:
    sparse_path = Path(sparse_dir)
    cameras = read_cameras_text(sparse_path / "cameras.txt")
    images = read_images_text(sparse_path / "images.txt")
    points = read_points3d_text(sparse_path / "points3D.txt")

    point_errors = [point.error for point in points.values()]
    track_lengths = [point.track_length for point in points.values()]
    observations = [image.observation_count for image in images.values()]
    triangulated = [image.triangulated_observation_count for image in images.values()]

    return {
        "camera_count": len(cameras),
        "image_count": len(images),
        "point3d_count": len(points),
        "mean_observations_per_image": _mean(observations),
        "mean_triangulated_observations_per_image": _mean(triangulated),
        "mean_reprojection_error": _mean(point_errors),
        "median_reprojection_error": _median(point_errors),
        "mean_track_length": _mean(track_lengths),
        "min_track_length": min(track_lengths) if track_lengths else 0,
        "max_track_length": max(track_lengths) if track_lengths else 0,
    }


def _mean(values: list[float] | list[int]) -> float:
    return float(sum(values) / len(values)) if values else 0.0


def _median(values: list[float] | list[int]) -> float:
    if not values:
        return 0.0
    sorted_values = sorted(values)
    mid = len(sorted_values) // 2
    if len(sorted_values) % 2:
        return float(sorted_values[mid])
    return float((sorted_values[mid - 1] + sorted_values[mid]) / 2.0)


def qvec_to_rotmat(qvec: tuple[float, float, float, float]) -> np.ndarray:
    qw, qx, qy, qz = qvec
    return np.array(
        [
            [
                1 - 2 * qy * qy - 2 * qz * qz,
                2 * qx * qy - 2 * qz * qw,
                2 * qx * qz + 2 * qy * qw,
            ],
            [
                2 * qx * qy + 2 * qz * qw,
                1 - 2 * qx * qx - 2 * qz * qz,
                2 * qy * qz - 2 * qx * qw,
            ],
            [
                2 * qx * qz - 2 * qy * qw,
                2 * qy * qz + 2 * qx * qw,
                1 - 2 * qx * qx - 2 * qy * qy,
            ],
        ],
        dtype=np.float64,
    )


def camera_center(image: ColmapImage) -> tuple[float, float, float]:
    rotation = qvec_to_rotmat(image.qvec)
    translation = np.asarray(image.tvec, dtype=np.float64)
    center = -rotation.T @ translation
    return tuple(center.astype(float).tolist())  # type: ignore[return-value]
