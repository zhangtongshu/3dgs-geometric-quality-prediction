# 特征计算定义

本文档说明第一版中每个局部空间单元的特征如何计算。实现对应
`quality_features/calculators.py`。几何和统计计算使用 NumPy；影像 patch 指标优先使用 OpenCV，环境未安装 OpenCV 时使用 NumPy fallback。

## 空间单元

每个空间单元有一个中心点 `p` 和尺度 `s`。第一版可以先使用正射网格或体素：

- 正射网格：`p = (x, y, z0)`，`s` 是格网边长。
- 体素：`p = (x, y, z)`，`s` 是体素边长。
- 表面 patch：`p` 是 patch 中心，`s` 可用 patch 半径或面积近似。

## 观测几何变量

- 可见影像数量 `visible_image_count`：能观测到该单元的图像数量。
- 视角覆盖 `view_coverage`：`visible_image_count / expected_views`，截断到 `[0, 1]`。
- 平均相机距离 `mean_camera_distance`：可见相机中心到单元中心的距离均值。
- 最大交会角 `max_intersection_angle`：所有可见视线两两夹角的最大值。
- 平均交会角 `mean_intersection_angle`：所有可见视线两两夹角的均值。
- 视线方向分布熵 `view_direction_entropy`：把视线方位角分桶后计算归一化熵。
- 相机观测方向离散度 `camera_direction_dispersion`：`1 - ||mean(unit viewing directions)||`。

## 影像质量变量

- 纹理强度 `texture_strength`：局部灰度 patch 的标准差。
- 图像梯度 `image_gradient`：OpenCV Sobel 梯度幅值均值。
- 局部特征点密度 `local_feature_density`：该单元投影区域内特征点数量除以面积。
- 亮度变化 `brightness_variation`：`(max intensity - min intensity) / intensity scale`。
- 阴影比例 `shadow_ratio`：低于亮度阈值的像素比例。
- 反光/低纹理指标 `specular_low_texture_score`：高亮像素比例与低纹理分数的组合指标。

## SfM/摄影测量变量

- 重投影误差 `reprojection_error`：单元关联特征点的重投影误差均值。
- 稀疏点密度 `sparse_point_density`：单元内 SfM 稀疏点数量除以面积或体积。
- 相机位姿协方差 `camera_pose_covariance`：若 SfM 工具提供协方差，取关联相机位姿不确定性的均值；否则先置空或使用近似值。
- 匹配轨迹长度 `track_length`：关联三维点被多少张图像观测到的平均值。
- `bundle_adjustment_residual`：关联观测的 BA 残差均值。

## 3DGS 模型变量

- Gaussian 数量密度 `gaussian_density`：单元内 Gaussian 数量除以面积或体积。
- Gaussian 平均尺度 `gaussian_mean_scale`：单元内 Gaussian scale 的均值。
- Gaussian 尺度各向异性 `gaussian_anisotropy`：`max(scale) / min(scale)` 的均值。
- opacity 分布：`opacity_mean` 和 `opacity_std`。
- 局部渲染深度方差 `local_rendered_depth_variance`：多个可见视角渲染深度的方差。
- 多视角深度一致性 `multi_view_depth_consistency`：`1 - depth_std / tolerance`，截断到 `[0, 1]`。

## 局部可观测性

第一版使用一个可解释综合指标：

```text
local_observability =
  0.25 * view_coverage
+ 0.20 * normalized_intersection_angle
+ 0.20 * texture_strength
+ 0.15 * depth_consistency
- 0.10 * normalized_reprojection_error
- 0.10 * occlusion_probability
```

这个指标不是最终模型的替代品，而是一个便于解释、采集规划和质量预警的中间变量。
