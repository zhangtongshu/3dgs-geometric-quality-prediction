from pathlib import Path

from quality_features.colmap_features import extract_colmap_point_features
from utils.table_io import read_csv_rows
from extract_colmap_features import main


def test_extract_colmap_point_features_current_data():
    root = Path(__file__).resolve().parents[1]
    rows = extract_colmap_point_features(root / "data" / "sparse" / "0")
    assert len(rows) == 10676
    first = rows[0]
    assert first["unit_id"].startswith("sfm_")
    assert float(first["visible_image_count"]) >= 2
    assert "mean_intersection_angle" in first
    assert "bundle_adjustment_residual" in first


def test_extract_colmap_features_script(tmp_path, monkeypatch):
    root = Path(__file__).resolve().parents[1]
    output = tmp_path / "features.csv"
    monkeypatch.setattr(
        "sys.argv",
        [
            "extract_colmap_features.py",
            "--sparse",
            str(root / "data" / "sparse" / "0"),
            "--output",
            str(output),
        ],
    )
    main()
    rows = read_csv_rows(output)
    assert len(rows) == 10676
    assert rows[0]["unit_id"].startswith("sfm_")
