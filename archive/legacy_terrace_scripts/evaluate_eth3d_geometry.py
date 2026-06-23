#!/usr/bin/env python3
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import open3d as o3d
from scipy.spatial import cKDTree


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reconstruction", required=True)
    parser.add_argument("--ground-truth", required=True, nargs="+")
    parser.add_argument("--alignment")
    parser.add_argument("--output", required=True)
    parser.add_argument("--samples", type=int, default=1_000_000)
    parser.add_argument("--normal-samples", type=int, default=300_000)
    parser.add_argument("--thresholds-mm", type=float, nargs="+", default=[1, 2, 5, 10])
    parser.add_argument("--seed", type=int, default=20260610)
    return parser.parse_args()


def bounds(points):
    return points.min(axis=0), points.max(axis=0)


def sample_rows(points, count, rng):
    if len(points) <= count:
        return points
    return points[rng.choice(len(points), count, replace=False)]


def nearest_distances(source, target):
    tree = cKDTree(target)
    distances, indices = tree.query(source, k=1, workers=-1)
    return distances, indices


def estimate_normals(points, radius):
    cloud = o3d.geometry.PointCloud(o3d.utility.Vector3dVector(points))
    cloud.estimate_normals(
        o3d.geometry.KDTreeSearchParamHybrid(radius=radius, max_nn=40)
    )
    return np.asarray(cloud.normals)


def load_alignment(path):
    if not path:
        return {}
    root = ET.parse(path).getroot()
    transforms = {}
    for mesh in root.findall(".//MLMesh"):
        matrix_text = mesh.findtext("MLMatrix44")
        if matrix_text:
            matrix = np.fromstring(matrix_text, sep=" ", dtype=np.float64).reshape(4, 4)
            transforms[Path(mesh.attrib["filename"]).name] = matrix
    return transforms


def summary(distances):
    return {
        "mean": float(np.mean(distances)),
        "median": float(np.median(distances)),
        "rmse": float(np.sqrt(np.mean(np.square(distances)))),
        "p90": float(np.percentile(distances, 90)),
        "p95": float(np.percentile(distances, 95)),
    }


def main():
    args = parse_args()
    rng = np.random.default_rng(args.seed)

    mesh = o3d.io.read_triangle_mesh(args.reconstruction)
    if mesh.is_empty() or not mesh.has_triangles():
        raise RuntimeError("Reconstruction is not a triangle mesh")
    mesh.compute_triangle_normals()
    recon_cloud = mesh.sample_points_uniformly(
        number_of_points=args.samples, use_triangle_normal=True
    )
    recon_points = np.asarray(recon_cloud.points)
    recon_normals = np.asarray(recon_cloud.normals)

    alignments = load_alignment(args.alignment)
    gt_parts = []
    for path in args.ground_truth:
        cloud = o3d.io.read_point_cloud(path)
        if cloud.is_empty():
            raise RuntimeError(f"Empty ground-truth cloud: {path}")
        transform = alignments.get(Path(path).name)
        if transform is not None:
            cloud.transform(transform)
        gt_parts.append(np.asarray(cloud.points))
    gt_points_all = np.concatenate(gt_parts, axis=0)

    recon_min, recon_max = bounds(recon_points)
    gt_min, gt_max = bounds(gt_points_all)
    diagonal = float(np.linalg.norm(recon_max - recon_min))

    # ETH3D clean scans cover more space than the camera-visible reconstruction.
    # Restrict completeness to the reconstructed spatial support with a small margin.
    margin = max(0.01, diagonal * 0.002)
    support_mask = np.all(
        (gt_points_all >= recon_min - margin) & (gt_points_all <= recon_max + margin),
        axis=1,
    )
    gt_points = sample_rows(gt_points_all[support_mask], args.samples, rng)
    if len(gt_points) == 0:
        raise RuntimeError("No GT points overlap the reconstruction bounding box")

    accuracy_dist, accuracy_match = nearest_distances(recon_points, gt_points)
    completeness_dist, completeness_match = nearest_distances(gt_points, recon_points)

    thresholds = np.asarray(args.thresholds_mm, dtype=np.float64) / 1000.0
    threshold_metrics = {}
    for threshold_mm, threshold in zip(args.thresholds_mm, thresholds):
        precision = float(np.mean(accuracy_dist <= threshold))
        recall = float(np.mean(completeness_dist <= threshold))
        fscore = (
            float(2.0 * precision * recall / (precision + recall))
            if precision + recall > 0
            else 0.0
        )
        threshold_metrics[f"{threshold_mm:g}mm"] = {
            "precision": precision,
            "recall": recall,
            "fscore": fscore,
        }

    normal_count = min(args.normal_samples, len(recon_points), len(gt_points))
    recon_ids = rng.choice(len(recon_points), normal_count, replace=False)
    gt_ids = rng.choice(len(gt_points), normal_count, replace=False)
    normal_radius = max(0.005, diagonal * 0.003)

    gt_normals_all = estimate_normals(gt_points, normal_radius)
    gt_normals_for_recon = gt_normals_all[accuracy_match[recon_ids]]
    recon_normal_score = np.abs(
        np.einsum("ij,ij->i", recon_normals[recon_ids], gt_normals_for_recon)
    )

    gt_normals = gt_normals_all[gt_ids]
    recon_normals_for_gt = recon_normals[completeness_match[gt_ids]]
    gt_normal_score = np.abs(
        np.einsum("ij,ij->i", gt_normals, recon_normals_for_gt)
    )

    result = {
        "method": (
            "Approximate ETH3D geometry evaluation using bidirectional nearest-neighbor "
            "distances on uniformly sampled reconstruction surfaces and clean GT scans."
        ),
        "reconstruction": args.reconstruction,
        "ground_truth": args.ground_truth,
        "alignment": args.alignment,
        "seed": args.seed,
        "reconstruction_samples": int(len(recon_points)),
        "ground_truth_samples": int(len(gt_points)),
        "ground_truth_points_before_sampling": int(len(gt_points_all)),
        "ground_truth_points_in_reconstruction_support": int(np.count_nonzero(support_mask)),
        "support_margin": margin,
        "reconstruction_bounds": [recon_min.tolist(), recon_max.tolist()],
        "ground_truth_bounds": [gt_min.tolist(), gt_max.tolist()],
        "accuracy_reconstruction_to_gt": summary(accuracy_dist),
        "completeness_gt_to_reconstruction": summary(completeness_dist),
        "chamfer_l1": float((np.mean(accuracy_dist) + np.mean(completeness_dist)) / 2.0),
        "threshold_metrics": threshold_metrics,
        "normal_consistency": {
            "reconstruction_to_gt": float(np.mean(recon_normal_score)),
            "gt_to_reconstruction": float(np.mean(gt_normal_score)),
            "symmetric": float(
                (np.mean(recon_normal_score) + np.mean(gt_normal_score)) / 2.0
            ),
            "samples_per_direction": int(normal_count),
            "normal_estimation_radius": normal_radius,
        },
    }

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(json.dumps(result, indent=2))
    print("\nDistances in millimeters:")
    print(f"Accuracy:     {np.mean(accuracy_dist) * 1000:.4f} mm")
    print(f"Completeness: {np.mean(completeness_dist) * 1000:.4f} mm")
    print(f"Chamfer-L1:   {result['chamfer_l1'] * 1000:.4f} mm")


if __name__ == "__main__":
    main()
