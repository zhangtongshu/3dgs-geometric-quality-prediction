from pathlib import Path

from arguments.config import load_config
from quality_predictor.quality import label_from_error


def test_example_config_loads():
    root = Path(__file__).resolve().parents[1]
    config = load_config(root / "configs" / "example.yaml")
    assert config["project"]["name"] == "explainable_3dgs_quality_demo"


def test_quality_label_thresholds():
    assert label_from_error(0.01, 0.03, 0.08) == "measurable"
    assert label_from_error(0.05, 0.03, 0.08) == "caution"
    assert label_from_error(0.10, 0.03, 0.08) == "not_recommended"
