from pathlib import Path

from inspect_scene import inspect_scene
from utils.colmap import read_cameras_text, read_images_text, read_points3d_text
from utils.meshlab import read_mlp_transforms


def test_colmap_text_parsers_on_minimal_model(tmp_path):
    sparse = tmp_path / "sparse" / "0"
    sparse.mkdir(parents=True)
    (sparse / "cameras.txt").write_text(
        "1 PINHOLE 100 80 50 50 40 30\n",
        encoding="utf-8",
    )
    (sparse / "images.txt").write_text(
        "1 1 0 0 0 0 0 0 1 image.jpg\n"
        "10 20 -1 30 40 7\n",
        encoding="utf-8",
    )
    (sparse / "points3D.txt").write_text(
        "7 1 2 3 10 20 30 0.5 1 1 2 2\n",
        encoding="utf-8",
    )

    assert len(read_cameras_text(sparse / "cameras.txt")) == 1
    images = read_images_text(sparse / "images.txt")
    assert images[1].observation_count == 2
    assert images[1].triangulated_observation_count == 1
    points = read_points3d_text(sparse / "points3D.txt")
    assert points[7].track_length == 2


def test_mlp_parser(tmp_path):
    mlp = tmp_path / "scan_alignment.mlp"
    mlp.write_text(
        "<MeshLabProject><MeshGroup><MLMesh filename=\"scan1.ply\">"
        "<MLMatrix44>1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1</MLMatrix44>"
        "</MLMesh></MeshGroup></MeshLabProject>",
        encoding="utf-8",
    )
    transforms = read_mlp_transforms(mlp)
    assert transforms["scan1.ply"][0] == [1.0, 0.0, 0.0, 0.0]


def test_inspect_scene_current_data():
    root = Path(__file__).resolve().parents[1]
    summary = inspect_scene(root / "data")
    assert summary["images"]["count"] == 23
    assert summary["sparse_model"]["camera_count"] == 4
    assert summary["sparse_model"]["image_count"] == 23
    assert summary["sparse_model"]["point3d_count"] > 0
    assert summary["ground_truth"]["scan_count"] == 2
    assert summary["readiness"]["needs_3dgs_training_or_output"] is True
