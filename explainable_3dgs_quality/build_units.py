from __future__ import annotations

import argparse

from arguments.config import load_config, resolve_path
from quality_scene.units import build_units_auto
from utils.table_io import write_csv_rows


def run(config_path: str, mode_override: str | None = None) -> None:
    config = load_config(config_path)
    unit_config = config["spatial_units"]
    scene_root = unit_config.get("scene_root", "data")
    sparse_dir = unit_config.get("sparse_dir", "data/sparse/0")
    mode = mode_override or unit_config.get("mode", unit_config.get("unit_type", "auto"))
    units, source = build_units_auto(
        scene_root=scene_root,
        sparse_dir=sparse_dir,
        mode=mode,
        voxel_size=float(unit_config.get("voxel_size", unit_config.get("cell_size", 2.0))),
        patch_size=float(unit_config.get("patch_size", 1.0)),
        demo_count=int(unit_config.get("demo_count", 25)),
    )
    output = resolve_path(config_path, config["paths"]["units"])
    write_csv_rows(output, [unit.to_row() for unit in units])
    print(f"Wrote spatial units: {output}")
    print(f"Unit source: {source}")
    print(f"Unit count: {len(units)}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build local spatial units.")
    parser.add_argument("--config", default="configs/example.yaml")
    parser.add_argument("--mode", choices=["auto", "mesh", "voxel", "demo"], default=None)
    args = parser.parse_args()
    run(args.config, mode_override=args.mode)


if __name__ == "__main__":
    main()
