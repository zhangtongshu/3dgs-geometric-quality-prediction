from __future__ import annotations

import math
from collections import defaultdict
from pathlib import Path

from .schema import SpatialUnit
from utils.colmap import read_points3d_text


def build_demo_units(count: int, unit_type: str = "orthogrid", cell_size: float = 1.0) -> list[SpatialUnit]:
    side = max(1, math.ceil(math.sqrt(count)))
    units: list[SpatialUnit] = []
    for idx in range(count):
        row = idx // side
        col = idx % side
        units.append(
            SpatialUnit(
                unit_id=f"u_{idx:04d}",
                unit_type=unit_type,
                x=float(col) * cell_size,
                y=float(row) * cell_size,
                z=0.0,
                size=cell_size,
            )
        )
    return units


def build_occupied_voxels_from_colmap(
    sparse_dir: str | Path,
    voxel_size: float,
) -> list[SpatialUnit]:
    points = read_points3d_text(Path(sparse_dir) / "points3D.txt")
    if not points:
        return []
    xs = [point.xyz[0] for point in points.values()]
    ys = [point.xyz[1] for point in points.values()]
    zs = [point.xyz[2] for point in points.values()]
    origin = (min(xs), min(ys), min(zs))

    buckets: dict[tuple[int, int, int], list[tuple[float, float, float]]] = defaultdict(list)
    for point in points.values():
        key = (
            math.floor((point.xyz[0] - origin[0]) / voxel_size),
            math.floor((point.xyz[1] - origin[1]) / voxel_size),
            math.floor((point.xyz[2] - origin[2]) / voxel_size),
        )
        buckets[key].append(point.xyz)

    units: list[SpatialUnit] = []
    for key, xyzs in sorted(buckets.items()):
        center = tuple(sum(point[axis] for point in xyzs) / len(xyzs) for axis in range(3))
        units.append(
            SpatialUnit(
                unit_id=f"voxel_{key[0]}_{key[1]}_{key[2]}",
                unit_type="voxel",
                x=center[0],
                y=center[1],
                z=center[2],
                size=voxel_size,
                area=voxel_size * voxel_size,
                source=f"colmap_points:{len(xyzs)}",
            )
        )
    return units


def find_mesh(scene_root: str | Path) -> Path | None:
    root = Path(scene_root)
    for pattern in ["*.obj", "*.ply", "*.off"]:
        matches = sorted(
            path for path in root.rglob(pattern)
            if "ground_truth" not in path.parts and "evaluation" not in path.parts
        )
        if matches:
            return matches[0]
    return None


def build_mesh_patches(mesh_path: str | Path, patch_size: float) -> list[SpatialUnit]:
    raise NotImplementedError(
        "Mesh patch construction is reserved for trained reconstruction meshes. "
        "Use auto mode to fall back to occupied voxels until a reconstruction mesh is available."
    )


def build_units_auto(
    scene_root: str | Path,
    sparse_dir: str | Path,
    mode: str,
    voxel_size: float,
    patch_size: float,
    demo_count: int,
) -> tuple[list[SpatialUnit], str]:
    if mode == "demo":
        return build_demo_units(demo_count, unit_type="orthogrid", cell_size=voxel_size), "demo"
    if mode in {"auto", "mesh"}:
        mesh_path = find_mesh(scene_root)
        if mesh_path is not None:
            return build_mesh_patches(mesh_path, patch_size), f"mesh:{mesh_path}"
        if mode == "mesh":
            raise FileNotFoundError(f"No reconstruction mesh found under {scene_root}")
    if mode in {"auto", "voxel"}:
        return build_occupied_voxels_from_colmap(sparse_dir, voxel_size), "voxel:colmap_points"
    raise ValueError(f"Unsupported spatial unit mode: {mode}")
