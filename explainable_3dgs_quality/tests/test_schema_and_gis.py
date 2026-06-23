from quality_layers.geojson import predictions_to_geojson
from quality_scene.schema import validate_feature_rows


def test_feature_schema_accepts_required_columns():
    validate_feature_rows(
        [{"unit_id": "u_1", "x": 0.0, "y": 0.0, "z": 0.0, "target_error": 0.02}],
        require_target=True,
    )


def test_feature_schema_rejects_missing_coordinates():
    try:
        validate_feature_rows([{"unit_id": "u_1"}])
    except ValueError as exc:
        assert "missing required columns" in str(exc).lower()
    else:
        raise AssertionError("Expected missing-coordinate validation error")


def test_geojson_fields_are_complete():
    geojson = predictions_to_geojson(
        [
            {
                "unit_id": "u_1",
                "x": 1.0,
                "y": 2.0,
                "z": 0.0,
                "predicted_error": 0.04,
                "quality_label": "caution",
                "local_observability": 0.5,
                "main_explanation": "reprojection_error",
            }
        ]
    )
    feature = geojson["features"][0]
    assert feature["properties"]["risk_type"] == "quality_warning"
    assert feature["geometry"]["coordinates"] == [1.0, 2.0, 0.0]
