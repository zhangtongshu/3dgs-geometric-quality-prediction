from __future__ import annotations

from statistics import mean
from typing import Any

from quality_predictor.quality import label_from_error
from quality_scene.schema import FEATURE_COLUMNS


def numeric(value: Any) -> float:
    if value is None or value == "":
        return 0.0
    return float(value)


def train_rule_based_model(
    rows: list[dict[str, Any]],
    target_column: str,
    quality_config: dict[str, float],
) -> dict[str, Any]:
    if not rows:
        raise ValueError("Cannot train: feature table is empty.")
    if target_column not in rows[0]:
        raise ValueError(f"Cannot train: missing target column '{target_column}'.")
    targets = [numeric(row[target_column]) for row in rows]
    importances = correlation_importance(rows, targets)
    return {
        "model_type": "rule_based_fallback",
        "target_column": target_column,
        "mean_target_error": mean(targets),
        "feature_importance": importances,
        "quality": quality_config,
    }


def predict_rows(model: dict[str, Any], rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    quality = model["quality"]
    predictions = []
    for row in rows:
        if "target_error" in row and row["target_error"] != "":
            predicted_error = numeric(row["target_error"])
        else:
            predicted_error = predict_error_rule(row, model)
        label = label_from_error(
            predicted_error,
            quality["measurable_error_max"],
            quality["caution_error_max"],
        )
        main_explanation = top_feature_name(model)
        predictions.append(
            {
                "unit_id": row["unit_id"],
                "x": row["x"],
                "y": row["y"],
                "z": row["z"],
                "predicted_error": round(predicted_error, 6),
                "quality_label": label,
                "local_observability": row.get("local_observability", 0.0),
                "main_explanation": main_explanation,
            }
        )
    return predictions


def predict_error_rule(row: dict[str, Any], model: dict[str, Any]) -> float:
    base = float(model.get("mean_target_error", 0.05))
    observability = numeric(row.get("local_observability", 0.5))
    reprojection = numeric(row.get("reprojection_error", 0.0))
    scale = numeric(row.get("gaussian_scale", row.get("gaussian_mean_scale", 0.0)))
    return max(0.0, base + 0.03 * (0.5 - observability) + 0.005 * reprojection + 0.2 * scale)


def correlation_importance(rows: list[dict[str, Any]], targets: list[float]) -> dict[str, float]:
    scores: dict[str, float] = {}
    for feature in FEATURE_COLUMNS:
        values = [numeric(row.get(feature, 0.0)) for row in rows]
        scores[feature] = abs(pearson(values, targets))
    total = sum(scores.values()) or 1.0
    return {name: round(score / total, 6) for name, score in sorted(scores.items(), key=lambda item: item[1], reverse=True)}


def pearson(xs: list[float], ys: list[float]) -> float:
    if len(xs) != len(ys) or len(xs) < 2:
        return 0.0
    x_mean = mean(xs)
    y_mean = mean(ys)
    numerator = sum((x - x_mean) * (y - y_mean) for x, y in zip(xs, ys))
    x_den = sum((x - x_mean) ** 2 for x in xs) ** 0.5
    y_den = sum((y - y_mean) ** 2 for y in ys) ** 0.5
    if x_den == 0.0 or y_den == 0.0:
        return 0.0
    return numerator / (x_den * y_den)


def top_feature_name(model: dict[str, Any]) -> str:
    importances = model.get("feature_importance", {})
    if not importances:
        return "unavailable"
    return max(importances.items(), key=lambda item: item[1])[0]
