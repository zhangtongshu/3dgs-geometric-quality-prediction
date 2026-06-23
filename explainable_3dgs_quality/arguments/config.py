from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ConfigError(ValueError):
    """Raised when an experiment config is missing required fields."""


def load_config(path: str | Path) -> dict[str, Any]:
    config_path = Path(path)
    text = config_path.read_text(encoding="utf-8")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        try:
            import yaml  # type: ignore
        except ImportError as exc:
            raise ConfigError(
                f"{config_path} is not JSON-compatible YAML and PyYAML is not installed."
            ) from exc
        data = yaml.safe_load(text)
    if not isinstance(data, dict):
        raise ConfigError("Config must be a mapping.")
    validate_config(data)
    return data


def validate_config(config: dict[str, Any]) -> None:
    for key in ["project", "paths", "spatial_units", "model", "quality"]:
        if key not in config:
            raise ConfigError(f"Missing required config section: {key}")
    paths = config["paths"]
    for key in ["units", "features", "predictions", "model", "explanations", "gis"]:
        if key not in paths:
            raise ConfigError(f"Missing required path: paths.{key}")
    model = config["model"]
    if "target_column" not in model:
        raise ConfigError("Missing model.target_column")


def resolve_path(config_path: str | Path, value: str | Path) -> Path:
    path = Path(value)
    if path.is_absolute():
        return path
    return Path(config_path).resolve().parent.parent / path


def write_default_config(destination: str | Path) -> Path:
    root = Path(destination)
    root.parent.mkdir(parents=True, exist_ok=True)
    source = Path(__file__).resolve().parents[1] / "configs" / "example.yaml"
    root.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
    return root
