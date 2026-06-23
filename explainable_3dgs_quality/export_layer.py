from __future__ import annotations

import argparse

from arguments.config import load_config, resolve_path
from quality_layers.geojson import predictions_to_geojson
from utils.table_io import read_csv_rows, write_json


def run(config_path: str) -> None:
    config = load_config(config_path)
    predictions_path = resolve_path(config_path, config["paths"]["predictions"])
    predictions = read_csv_rows(predictions_path)
    geojson = predictions_to_geojson(predictions)
    output = resolve_path(config_path, config["paths"]["gis"])
    write_json(output, geojson)
    print(f"Wrote GIS quality layer: {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Export quality predictions as a GIS layer.")
    parser.add_argument("--config", default="configs/example.yaml")
    args = parser.parse_args()
    run(args.config)


if __name__ == "__main__":
    main()
