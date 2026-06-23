from __future__ import annotations

import xml.etree.ElementTree as ET
from pathlib import Path


def read_mlp_transforms(path: str | Path) -> dict[str, list[list[float]]]:
    root = ET.parse(path).getroot()
    transforms: dict[str, list[list[float]]] = {}
    for mesh in root.findall(".//MLMesh"):
        filename = Path(mesh.attrib.get("filename", mesh.attrib.get("label", ""))).name
        matrix_text = mesh.findtext("MLMatrix44")
        if not filename or not matrix_text:
            continue
        values = [float(value) for value in matrix_text.split()]
        if len(values) != 16:
            raise ValueError(f"Expected 16 matrix values for {filename}, got {len(values)}")
        transforms[filename] = [
            values[row * 4 : (row + 1) * 4]
            for row in range(4)
        ]
    return transforms
