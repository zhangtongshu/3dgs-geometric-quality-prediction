from __future__ import annotations

import argparse

from quality_features.colmap_features import write_colmap_point_features


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract real COLMAP/SfM features into a feature table.")
    parser.add_argument("--sparse", default="data/sparse/0")
    parser.add_argument("--output", default="outputs/tables/colmap_point_features.csv")
    parser.add_argument("--expected-views", type=int, default=None)
    args = parser.parse_args()

    output = write_colmap_point_features(args.sparse, args.output, args.expected_views)
    print(f"Wrote COLMAP point features: {output}")


if __name__ == "__main__":
    main()
