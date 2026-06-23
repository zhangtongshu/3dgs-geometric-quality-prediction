from __future__ import annotations

import argparse

from arguments.config import load_config, resolve_path
from quality_features.features import empty_feature_template
from quality_features.synthetic import synthetic_feature_row
from utils.table_io import read_csv_rows, write_csv_rows


def run(config_path: str) -> None:
    config = load_config(config_path)
    units_path = resolve_path(config_path, config["paths"]["units"])
    output = resolve_path(config_path, config["paths"]["features"])
    if not units_path.exists():
        write_csv_rows(output, [], fieldnames=empty_feature_template())
        print(f"No spatial units found. Wrote empty feature template: {output}")
        return

    units = read_csv_rows(units_path)
    if not config.get("features", {}).get("synthetic_demo", False):
        write_csv_rows(output, [], fieldnames=empty_feature_template())
        print(f"Synthetic demo disabled. Wrote empty feature template: {output}")
        return

    rows = [
        synthetic_feature_row(unit, int(config["project"].get("random_seed", 0)), config["quality"])
        for unit in units
    ]
    write_csv_rows(output, rows, fieldnames=empty_feature_template())
    print(f"Wrote synthetic feature table: {output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract explainable quality features.")
    parser.add_argument("--config", default="configs/example.yaml")
    args = parser.parse_args()
    run(args.config)


if __name__ == "__main__":
    main()
