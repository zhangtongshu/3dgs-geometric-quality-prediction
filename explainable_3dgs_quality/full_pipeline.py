from __future__ import annotations

import argparse

import build_units
import explain
import export_layer
import extract_features
import train_predictor


def run(config_path: str) -> None:
    build_units.run(config_path)
    extract_features.run(config_path)
    train_predictor.run(config_path)
    explain.run(config_path)
    export_layer.run(config_path)


def main() -> None:
    parser = argparse.ArgumentParser(description="Run the full 3DGS quality prediction pipeline.")
    parser.add_argument("--config", default="configs/example.yaml")
    args = parser.parse_args()
    run(args.config)


if __name__ == "__main__":
    main()
