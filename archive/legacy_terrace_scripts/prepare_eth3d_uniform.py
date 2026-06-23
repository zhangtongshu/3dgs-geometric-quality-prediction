#!/usr/bin/env python3
import argparse
import json
import shutil
from pathlib import Path

from PIL import Image


def parse_camera_table(path):
    cameras = {}
    comments = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            comments.append(line)
            continue
        fields = line.split()
        camera_id = int(fields[0])
        cameras[camera_id] = {
            "model": fields[1],
            "width": int(fields[2]),
            "height": int(fields[3]),
            "params": [float(value) for value in fields[4:]],
        }
    return comments, cameras


def parse_image_camera_ids(path):
    mapping = {}
    data_line = True
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        if data_line:
            fields = line.split()
            mapping[fields[-1]] = int(fields[-2])
        data_line = not data_line
    return mapping


def rewrite_image_names_as_png(source, target):
    output = []
    data_line = True
    for line in source.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            output.append(line)
            continue
        if data_line:
            fields = line.split()
            fields[-1] = f"{Path(fields[-1]).stem}.png"
            output.append(" ".join(fields))
        else:
            output.append(line)
        data_line = not data_line
    target.write_text("\n".join(output) + "\n", encoding="utf-8")


def format_number(value):
    return f"{value:.12g}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--target", type=Path, required=True)
    args = parser.parse_args()

    source = args.source.resolve()
    target = args.target.resolve()
    if target.exists():
        raise RuntimeError(f"Target already exists: {target}")

    source_sparse = source / "sparse" / "0"
    camera_comments, cameras = parse_camera_table(source_sparse / "cameras.txt")
    image_camera_ids = parse_image_camera_ids(source_sparse / "images.txt")

    target_width = min(camera["width"] for camera in cameras.values())
    target_height = min(camera["height"] for camera in cameras.values())

    (target / "images").mkdir(parents=True)
    (target / "sparse" / "0").mkdir(parents=True)

    crop_records = []
    for image_path in sorted((source / "images").glob("*")):
        if not image_path.is_file():
            continue
        camera_id = image_camera_ids[image_path.name]
        camera = cameras[camera_id]
        with Image.open(image_path) as image:
            if image.size != (camera["width"], camera["height"]):
                raise RuntimeError(
                    f"{image_path.name}: image size {image.size} does not match "
                    f"camera {camera_id} size {(camera['width'], camera['height'])}"
                )
            left = (image.width - target_width) // 2
            top = (image.height - target_height) // 2
            right = left + target_width
            bottom = top + target_height
            cropped = image.crop((left, top, right, bottom))
            output_name = f"{image_path.stem}.png"
            cropped.save(target / "images" / output_name, format="PNG")
        crop_records.append(
            {
                "image": image_path.name,
                "output_image": output_name,
                "camera_id": camera_id,
                "source_size": [camera["width"], camera["height"]],
                "crop_box": [left, top, right, bottom],
                "target_size": [target_width, target_height],
            }
        )

    output_camera_lines = camera_comments
    for camera_id in sorted(cameras):
        camera = cameras[camera_id]
        if camera["model"] != "PINHOLE" or len(camera["params"]) != 4:
            raise RuntimeError(f"Unsupported camera model: {camera}")
        left = (camera["width"] - target_width) // 2
        top = (camera["height"] - target_height) // 2
        fx, fy, cx, cy = camera["params"]
        params = [fx, fy, cx - left, cy - top]
        output_camera_lines.append(
            " ".join(
                [
                    str(camera_id),
                    camera["model"],
                    str(target_width),
                    str(target_height),
                    *[format_number(value) for value in params],
                ]
            )
        )

    target_sparse = target / "sparse" / "0"
    (target_sparse / "cameras.txt").write_text(
        "\n".join(output_camera_lines) + "\n", encoding="utf-8"
    )
    rewrite_image_names_as_png(
        source_sparse / "images.txt", target_sparse / "images.txt"
    )
    shutil.copy2(source_sparse / "points3D.txt", target_sparse / "points3D.txt")

    manifest = {
        "source": str(source),
        "target": str(target),
        "operation": "center crop for uniform SuGaR image dimensions",
        "target_size": [target_width, target_height],
        "images": crop_records,
        "original_data_modified": False,
    }
    (target / "uniform_crop_manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(json.dumps({"target": str(target), "size": [target_width, target_height],
                      "images": len(crop_records)}, indent=2))


if __name__ == "__main__":
    main()
