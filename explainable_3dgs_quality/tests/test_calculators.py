from quality_features.calculators import (
    angle_degrees,
    brightness_variation,
    depth_consistency,
    direction_dispersion,
    direction_entropy,
    distance,
    gaussian_anisotropy,
    image_gradient,
    intersection_angles,
    opacity_stats,
    shadow_ratio,
    specular_ratio,
    summarize_observation_geometry,
    texture_strength,
    view_coverage,
)


def test_geometry_calculations():
    assert distance((0, 0, 0), (3, 4, 0)) == 5.0
    assert round(angle_degrees((1, 0, 0), (0, 1, 0)), 6) == 90.0
    assert view_coverage(3, 6) == 0.5


def test_intersection_and_direction_metrics():
    unit = (0.0, 0.0, 0.0)
    cameras = [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (-1.0, 0.0, 0.0)]
    angles = intersection_angles(unit, cameras)
    assert len(angles) == 3
    assert max(angles) == 180.0
    assert direction_entropy(cameras) > 0.0
    assert direction_dispersion(cameras) > 0.0


def test_image_quality_calculations():
    patch = [[0.0, 0.5], [0.5, 1.0]]
    assert image_gradient(patch) > 0.0
    assert texture_strength(patch) > 0.0
    assert brightness_variation(patch) == 1.0
    assert shadow_ratio(patch, threshold=0.25) == 0.25
    assert specular_ratio(patch, threshold=0.95) == 0.25


def test_gaussian_and_depth_calculations():
    assert gaussian_anisotropy([(1.0, 2.0, 4.0), (2.0, 2.0, 2.0)]) == 2.5
    opacity_mean, opacity_std = opacity_stats([0.2, 0.4, 0.6])
    assert round(opacity_mean, 6) == 0.4
    assert opacity_std > 0.0
    assert depth_consistency([1.0, 1.0, 1.0]) == 1.0
    assert depth_consistency([1.0, 1.1], tolerance=0.05) == 0.0


def test_observation_geometry_summary():
    summary = summarize_observation_geometry(
        (0.0, 0.0, 0.0),
        [(1.0, 0.0, 0.0), (0.0, 1.0, 0.0)],
        expected_views=4,
    )
    assert summary["visible_image_count"] == 2.0
    assert summary["view_coverage"] == 0.5
    assert summary["max_intersection_angle"] == 90.0
