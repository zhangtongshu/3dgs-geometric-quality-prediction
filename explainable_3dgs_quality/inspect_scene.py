from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

from utils.colmap import summarize_sparse_model
from utils.meshlab import read_mlp_transforms
from utils.table_io import write_json


IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}


def inspect_scene(scene_root: str | Path) -> dict[str, Any]:
    root = Path(scene_root)
    images_dir = root / "images"
    sparse_dir = root / "sparse" / "0"
    ground_truth_root = root / "ground_truth"
    gt_scan_dir = ground_truth_root / "scan_clean"
    evaluation_root = root / "evaluation"
    mlp_path = gt_scan_dir / "scan_alignment.mlp"

    images = sorted(
        path for path in images_dir.iterdir()
        if path.is_file() and path.suffix.lower() in IMAGE_SUFFIXES
    ) if images_dir.exists() else []

    sparse_summary: dict[str, Any] = {}
    sparse_files_present = all((sparse_dir / name).exists() for name in ["cameras.txt", "images.txt", "points3D.txt"])
    if sparse_files_present:
        sparse_summary = summarize_sparse_model(sparse_dir)

    gt_scans = sorted(gt_scan_dir.glob("*.ply")) if gt_scan_dir.exists() else []
    transforms = read_mlp_transforms(mlp_path) if mlp_path.exists() else {}

    trained_outputs = find_trained_outputs(root)

    return {
        "scene_root": str(root),
        "images": {
            "directory": str(images_dir),
            "exists": images_dir.exists(),
            "count": len(images),
            "first_image": images[0].name if images else None,
            "last_image": images[-1].name if images else None,
        },
        "sparse_model": {
            "directory": str(sparse_dir),
            "exists": sparse_dir.exists(),
            "text_files_present": sparse_files_present,
            **sparse_summary,
        },
        "ground_truth": {
            "directory": str(ground_truth_root),
            "exists": ground_truth_root.exists(),
            "scan_directory": str(gt_scan_dir),
            "scan_exists": gt_scan_dir.exists(),
            "scan_count": len(gt_scans),
            "scan_files": [scan.name for scan in gt_scans],
            "alignment_file": str(mlp_path),
            "alignment_exists": mlp_path.exists(),
            "aligned_scan_count": len(transforms),
            "aligned_scans": sorted(transforms),
        },
        "evaluation": {
            "directory": str(evaluation_root),
            "exists": evaluation_root.exists(),
            "depth_directory": str(evaluation_root / "dslr_depth"),
            "depth_count": count_files(evaluation_root / "dslr_depth", IMAGE_SUFFIXES),
            "occlusion_mask_directory": str(evaluation_root / "dslr_occlusion_masks"),
            "occlusion_mask_count": count_files(evaluation_root / "dslr_occlusion_masks", {".png"}),
            "occlusion_geometry_directory": str(evaluation_root / "occlusion_geometry"),
            "occlusion_geometry_count": count_files(evaluation_root / "occlusion_geometry", {".ply", ".obj"}),
            "scan_eval_directory": str(evaluation_root / "scan_eval"),
            "scan_eval_count": count_files(evaluation_root / "scan_eval", {".ply"}),
            "scan_eval_alignment_exists": (evaluation_root / "scan_eval" / "scan_alignment.mlp").exists(),
        },
        "trained_3dgs_outputs": trained_outputs,
        "readiness": {
            "can_compute_observation_geometry": sparse_files_present,
            "can_compute_sfm_features": sparse_files_present,
            "can_compute_image_features": bool(images),
            "can_compute_ground_truth_error_after_reconstruction": bool(gt_scans) and bool(transforms),
            "can_compute_depth_consistency": count_files(evaluation_root / "dslr_depth", IMAGE_SUFFIXES) > 0,
            "can_compute_occlusion_features": count_files(evaluation_root / "dslr_occlusion_masks", {".png"}) > 0,
            "needs_3dgs_training_or_output": not trained_outputs["has_any_known_output"],
        },
    }


def count_files(directory: Path, suffixes: set[str]) -> int:
    if not directory.exists():
        return 0
    return sum(
        1 for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() in suffixes
    )


def find_trained_outputs(root: Path) -> dict[str, Any]:
    candidates = []
    for directory_name in ["output", "outputs", "model", "models", "point_cloud"]:
        directory = root / directory_name
        if directory.exists():
            candidates.extend(path for path in directory.rglob("*") if path.is_file())
    known = [
        path for path in candidates
        if path.suffix.lower() in {".ply", ".obj", ".npz", ".pt", ".pth"}
    ]
    return {
        "has_any_known_output": bool(known),
        "count": len(known),
        "files": [str(path.relative_to(root)) for path in known[:20]],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect a 3DGS quality scene directory.")
    parser.add_argument("--scene", default="data")
    parser.add_argument("--output", default=None)
    args = parser.parse_args()

    summary = inspect_scene(args.scene)
    if args.output:
        output = write_json(args.output, summary)
        print(f"Wrote scene inspection: {output}")
    else:
        import json

        print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
