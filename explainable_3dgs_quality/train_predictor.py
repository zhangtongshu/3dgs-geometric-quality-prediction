from __future__ import annotations

import argparse

from arguments.config import load_config, resolve_path
from quality_predictor.model import predict_rows, train_rule_based_model
from quality_predictor.quality import risk_type_from_label
from quality_scene.schema import validate_feature_rows
from utils.table_io import read_csv_rows, write_csv_rows, write_json


def run(config_path: str) -> None:
    config = load_config(config_path)
    features_path = resolve_path(config_path, config["paths"]["features"])
    rows = read_csv_rows(features_path)
    validate_feature_rows(rows, require_target=True)
    model = train_rule_based_model(rows, config["model"]["target_column"], config["quality"])
    model_path = resolve_path(config_path, config["paths"]["model"])
    write_json(model_path, model)

    predictions = predict_rows(model, rows)
    prediction_rows = [
        {**row, "risk_type": risk_type_from_label(row["quality_label"])}
        for row in predictions
    ]
    predictions_path = resolve_path(config_path, config["paths"]["predictions"])
    write_csv_rows(predictions_path, prediction_rows)
    print(f"Wrote model: {model_path}")
    print(f"Wrote predictions: {predictions_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a local quality predictor.")
    parser.add_argument("--config", default="configs/example.yaml")
    args = parser.parse_args()
    run(args.config)


if __name__ == "__main__":
    main()
