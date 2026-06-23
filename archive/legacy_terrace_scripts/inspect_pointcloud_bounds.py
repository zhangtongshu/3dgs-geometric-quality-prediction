import argparse
from pathlib import Path

import numpy as np
import open3d as o3d


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+")
    args = parser.parse_args()

    for path_text in args.paths:
        path = Path(path_text)
        cloud = o3d.io.read_point_cloud(str(path))
        points = np.asarray(cloud.points)
        print(path)
        print(f"  points: {len(points)}")
        print(f"  min: {points.min(axis=0)}")
        print(f"  max: {points.max(axis=0)}")
        print(f"  center: {points.mean(axis=0)}")
        print(f"  diag: {np.linalg.norm(points.max(axis=0) - points.min(axis=0))}")


if __name__ == "__main__":
    main()
