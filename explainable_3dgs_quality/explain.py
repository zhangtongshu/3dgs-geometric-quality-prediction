from __future__ import annotations

import argparse

from arguments.config import load_config, resolve_path
from quality_scene.schema import FEATURE_GROUPS
from utils.table_io import read_json, write_json


def run(config_path: str) -> None:
    config = load_config(config_path)
    model_path = resolve_path(config_path, config["paths"]["model"])
    model = read_json(model_path)
    payload = {
        "method": "correlation_importance_fallback",
        "shap_status": "not_run_optional_dependency",
        "feature_importance": model.get("feature_importance", {}),
        "feature_groups": {
            **FEATURE_GROUPS,
            "risk_variables": ["occlusion_probability"],
        },
    }
    output = resolve_path(config_path, config["paths"]["explanations"])
    write_json(output, payload)
    print(f"Wrote explanations: {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Explain a quality prediction model.")
    parser.add_argument("--config", default="configs/example.yaml")
    args = parser.parse_args()
    run(args.config)


if __name__ == "__main__":
    main()
