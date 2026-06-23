import argparse
from pathlib import Path

import open3d as o3d
import numpy as np


def write_binary_xyz_ply(path: Path, points: np.ndarray) -> None:
    points = np.asarray(points, dtype="<f4")
    header = (
        "ply\n"
        "format binary_little_endian 1.0\n"
        "comment Created for ETH3D official evaluation\n"
        f"element vertex {len(points)}\n"
        "property float x\n"
        "property float y\n"
        "property float z\n"
        "end_header\n"
    ).encode("ascii")
    with path.open("wb") as f:
        f.write(header)
        f.write(points.tobytes(order="C"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mesh", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--points", type=int, default=5_000_000)
    args = parser.parse_args()

    mesh_path = Path(args.mesh)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    mesh = o3d.io.read_triangle_mesh(str(mesh_path))
    print(
        f"mesh_empty={mesh.is_empty()} vertices={len(mesh.vertices)} "
        f"triangles={len(mesh.triangles)}"
    )
    if mesh.is_empty() or not mesh.has_triangles():
        raise RuntimeError(f"Invalid mesh: {mesh_path}")

    mesh.compute_vertex_normals()
    pcd = mesh.sample_points_uniformly(
        number_of_points=args.points,
        use_triangle_normal=True,
    )
    write_binary_xyz_ply(output_path, np.asarray(pcd.points))
    print(f"sampled_points={len(pcd.points)}")
    print(f"output={output_path}")
    print(f"bytes={output_path.stat().st_size}")


if __name__ == "__main__":
    main()
