from __future__ import annotations

from typing import Any

from quality_predictor.quality import risk_type_from_label


def predictions_to_geojson(rows: list[dict[str, Any]]) -> dict[str, Any]:
    features = []
    for row in rows:
        label = row["quality_label"]
        properties = {
            "unit_id": row["unit_id"],
            "predicted_error": float(row["predicted_error"]),
            "quality_label": label,
            "risk_type": risk_type_from_label(label),
            "local_observability": float(row.get("local_observability", 0.0)),
            "main_explanation": row.get("main_explanation", "unavailable"),
        }
        features.append(
            {
                "type": "Feature",
                "properties": properties,
                "geometry": {
                    "type": "Point",
                    "coordinates": [float(row["x"]), float(row["y"]), float(row["z"])],
                },
            }
        )
    return {
        "type": "FeatureCollection",
        "name": "3dgs_quality_layer",
        "features": features,
    }
