from pathlib import Path

from quality_scene.units import build_occupied_voxels_from_colmap, build_units_auto


def test_voxel_units_from_current_colmap_data():
    root = Path(__file__).resolve().parents[1]
    units = build_occupied_voxels_from_colmap(root / "data" / "sparse" / "0", voxel_size=5.0)
    assert units
    assert all(unit.unit_type == "voxel" for unit in units)
    assert all(unit.source and unit.source.startswith("colmap_points:") for unit in units)


def test_auto_units_fall_back_to_voxels_without_mesh():
    root = Path(__file__).resolve().parents[1]
    units, source = build_units_auto(
        scene_root=root / "data",
        sparse_dir=root / "data" / "sparse" / "0",
        mode="auto",
        voxel_size=5.0,
        patch_size=1.0,
        demo_count=25,
    )
    assert source == "voxel:colmap_points"
    assert units
