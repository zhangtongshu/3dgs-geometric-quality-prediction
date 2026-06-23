#!/usr/bin/env python3
import argparse
import json
import sys
from pathlib import Path

from PIL import Image


def model_image_names(path):
    names = []
    data_line = True
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        if data_line:
            names.append(line.split()[-1])
        data_line = not data_line
    return names


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, required=True)
    parser.add_argument("--sugar-repo", type=Path, required=True)
    args = parser.parse_args()

    dataset = args.dataset.resolve()
    manifest = json.loads(
        (dataset / "uniform_crop_manifest.json").read_text(encoding="utf-8")
    )
    expected_size = tuple(manifest["target_size"])

    files = sorted((dataset / "images").glob("*.png"))
    assert len(files) == 23, len(files)
    sizes = {}
    for path in files:
        with Image.open(path) as image:
            sizes[path.name] = image.size
            assert image.size == expected_size, (path.name, image.size)

    names = model_image_names(dataset / "sparse" / "0" / "images.txt")
    assert set(names) == set(sizes), "COLMAP image names and files differ"

    sys.path.insert(0, str(args.sugar_repo / "gaussian_splatting"))
    from scene.dataset_readers import readColmapSceneInfo

    scene = readColmapSceneInfo(str(dataset), images=None, eval=True)
    assert len(scene.train_cameras) == 20, len(scene.train_cameras)
    assert len(scene.test_cameras) == 3, len(scene.test_cameras)
    loaded_sizes = {(camera.width, camera.height) for camera in scene.train_cameras}
    loaded_sizes |= {(camera.width, camera.height) for camera in scene.test_cameras}
    assert loaded_sizes == {expected_size}, loaded_sizes

    print("Uniform SuGaR dataset verification passed")
    print(f"  images: {len(files)}")
    print(f"  dimensions: {expected_size[0]}x{expected_size[1]}")
    print(f"  3DGS train/test cameras: {len(scene.train_cameras)}/{len(scene.test_cameras)}")
    print(f"  source preserved: {manifest['original_data_modified'] is False}")


if __name__ == "__main__":
    main()
