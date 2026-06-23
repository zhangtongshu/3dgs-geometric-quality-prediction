# Data Contract

Place future scene data under `data/scenes/<scene_id>/`.

Expected inputs can include:

- Multi-view images
- Camera intrinsics and poses
- SfM sparse points and residuals
- 3DGS Gaussian parameters
- Reference geometry, weak ground truth, or manual quality labels

The current scaffold does not parse real 3DGS outputs yet. It defines the
manifest and feature-table contracts so that parsers can be added without
changing the downstream model, explanation, or GIS export stages.

## Feature Table Contract

Each row represents one local spatial unit.

Required columns:

- `unit_id`
- `x`
- `y`
- `z`

Optional target columns:

- `target_error`
- `quality_label`

Core formula columns:

- `view_coverage`
- `intersection_angle`
- `camera_distance`
- `reprojection_error`
- `texture_strength`
- `occlusion_probability`
- `gaussian_scale`
- `depth_consistency`

Extended feature groups:

- Observation geometry: visibility count, camera distance, intersection angle,
  viewing-direction entropy
- Image quality: texture strength, gradient, brightness variation, low-texture score
- SfM: reprojection error, sparse point density, track length, BA residual
- 3DGS: Gaussian density, mean scale, anisotropy, opacity statistics, depth consistency

The full first-version schema mirrors the method document:

- Observation geometry: `visible_image_count`, `mean_camera_distance`,
  `max_intersection_angle`, `mean_intersection_angle`,
  `view_direction_entropy`, `camera_direction_dispersion`
- Image quality: `texture_strength`, `image_gradient`,
  `local_feature_density`, `brightness_variation`, `shadow_ratio`,
  `specular_low_texture_score`
- SfM / photogrammetry: `reprojection_error`, `sparse_point_density`,
  `camera_pose_covariance`, `track_length`, `bundle_adjustment_residual`
- 3DGS model: `gaussian_density`, `gaussian_mean_scale`,
  `gaussian_anisotropy`, `opacity_mean`, `opacity_std`,
  `local_rendered_depth_variance`, `multi_view_depth_consistency`
