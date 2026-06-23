# SuGaR ETH3D Terrace 实验报告

实验日期：2026-06-16  
实验场景：ETH3D Terrace，高分辨率室外场景，23 张 DSLR 图像  
实验目标：按照 SuGaR 官方流程完成重建，并使用 SuGaR 官方脚本与 ETH3D 官方几何评测工具进行定量评价。

## 1. 实验概述

本实验使用 ETH3D Terrace 场景评估 SuGaR 在室外高分辨率数据上的重建质量。实验分为三部分：

1. 使用 SuGaR 官方流程完成 3DGS 初始化、coarse SuGaR、refined SuGaR 和 mesh extraction。
2. 使用 ETH3D 官方 `multi-view-evaluation` 工具评价几何精度，得到 completeness、accuracy 和 F1-score。
3. 使用 SuGaR 官方 `metrics.py` 评价新视角渲染质量，得到 PSNR、SSIM 和 LPIPS。

## 2. 数据集与目录

本次实验使用的数据为 ETH3D Terrace，属于 outdoor 场景。训练输入使用官方 undistorted DSLR 图像和 COLMAP sparse 标定；评测使用官方 scan evaluation、occlusion 和 depth 数据。

服务器上的主要数据目录如下：

| 用途 | 路径 |
|---|---|
| 训练数据 | `/root/autodl-tmp/eth3d/eth3d_terrace_sugar_uniform` |
| 原始整理数据 | `/root/autodl-tmp/eth3d/eth3d_terrace_sugar` |
| 几何评测 GT | `/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/geometry` |
| 遮挡数据 | `/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/occlusion` |
| 深度 GT | `/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/depth` |

数据校验结果：

| 项目 | 数量 |
|---|---:|
| 图像 | 23 |
| NVS train/test | 20 / 3 |
| GT depth maps | 23 |
| occlusion masks | 26 |

## 3. 实验环境

| 项目 | 内容 |
|---|---|
| 代码库 | `https://github.com/Anttwo/SuGaR.git` |
| SuGaR commit | `7c10c4a` |
| ETH3D 官方评测工具 | `https://github.com/ETH3D/multi-view-evaluation.git` |
| ETH3D eval commit | `0daa4f4` |
| Python 环境 | `/root/autodl-tmp/conda-envs/sugar/bin/python` |
| TensorBoard 日志目录 | `/root/autodl-tmp/SuGaR/output` |

说明：ETH3D 官方评测工具原始 CMake 文件使用 `-std=c++11`，服务器上的 PCL 1.12 要求 C++14 以上，因此仅做了编译兼容性调整，将 C++ 标准改为 C++14；评测算法未修改。

## 4. SuGaR 重建配置

本次 SuGaR 实验采用高精度设置：

| 参数 | 值 |
|---|---:|
| vanilla 3DGS iteration | 7000 |
| coarse SuGaR regularization | density |
| estimation factor | 0.2 |
| normal factor | 0.2 |
| surface level | 0.3 |
| mesh decimation target | 1,000,000 |
| refined SuGaR iterations | 15,000 |
| normal consistency | 0.1 |
| gaussians per face | 1 |

最终 refined SuGaR 训练完成 15,000 iteration，最终 loss 约为 `0.06639`。

主要输出文件：

| 类型 | 路径 |
|---|---|
| textured mesh OBJ | `/root/autodl-tmp/SuGaR/output/refined_mesh/eth3d_terrace_sugar_uniform/sugarfine_3Dgs7000_densityestim02_sdfnorm02_level03_decim1000000_normalconsistency01_gaussperface1.obj` |
| material MTL | `/root/autodl-tmp/SuGaR/output/refined_mesh/eth3d_terrace_sugar_uniform/sugarfine_3Dgs7000_densityestim02_sdfnorm02_level03_decim1000000_normalconsistency01_gaussperface1.mtl` |
| texture PNG | `/root/autodl-tmp/SuGaR/output/refined_mesh/eth3d_terrace_sugar_uniform/sugarfine_3Dgs7000_densityestim02_sdfnorm02_level03_decim1000000_normalconsistency01_gaussperface1.png` |
| refined PLY | `/root/autodl-tmp/SuGaR/output/refined_ply/eth3d_terrace_sugar_uniform/sugarfine_3Dgs7000_densityestim02_sdfnorm02_level03_decim1000000_normalconsistency01_gaussperface1.ply` |

## 5. ETH3D 官方几何评测

ETH3D 官方 `multi-view-evaluation` 工具要求输入 reconstruction point cloud PLY。因此，本实验从最终 SuGaR textured mesh 的 OBJ 表面均匀采样 1,000,000 个点，写成 PCL 兼容的 `float x/y/z` binary PLY，再交给官方评测程序。

评测输入：

| 项目 | 路径 |
|---|---|
| reconstruction PLY | `/root/autodl-tmp/eth3d/eval_inputs/sugar_terrace_mesh_sampled_1000000_xyzfloat.ply` |
| ground truth MLP | `/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/geometry/scan_alignment.mlp` |
| 结果日志 | `/root/autodl-tmp/eth3d/results/official_sugar_terrace_mesh_1m_xyzfloat/official_eval.log` |

官方几何评测结果：

| tolerance | completeness | accuracy | F1-score |
|---:|---:|---:|---:|
| 0.01 m | 0.0239 | 0.0646 | 0.0349 |
| 0.02 m | 0.1367 | 0.1214 | 0.1286 |
| 0.05 m | 0.4152 | 0.2522 | 0.3138 |
| 0.10 m | 0.6105 | 0.3932 | 0.4784 |
| 0.20 m | 0.7748 | 0.5653 | 0.6537 |
| 0.50 m | 0.8783 | 0.7912 | 0.8325 |

## 6. SuGaR 官方渲染评测

SuGaR 官方 `metrics.py` 会同时加载 vanilla 3DGS 的 7k 和 30k checkpoint。原 SuGaR pipeline 已生成 7k checkpoint；为严格运行官方脚本，本实验额外补训 vanilla 3DGS 到 30k，仅用于官方渲染指标评价。

配置文件：

```json
{
  "/root/autodl-tmp/eth3d/eth3d_terrace_sugar_uniform": "/root/autodl-tmp/SuGaR/output/vanilla_gs/eth3d_terrace_sugar_uniform/"
}
```

结果文件：

`/root/autodl-tmp/SuGaR/output/metrics/results_density02_normal02.json`

渲染评测结果：

| model | SSIM | PSNR | LPIPS |
|---|---:|---:|---:|
| 3DGS 7k | 0.8904 | 31.5984 | 0.2355 |
| 3DGS 30k | 0.9267 | 34.3857 | 0.1675 |
| SuGaR refined 15k | 0.7451 | 20.8777 | 0.3012 |

## 7. 结果分析

几何评测中，随着 tolerance 从 0.01 m 增大到 0.50 m，F1-score 从 0.0349 提升到 0.8325，说明重建整体结构在较宽容差下能够覆盖较多 GT 表面，但在厘米级精度下仍存在明显偏差。

渲染指标中，vanilla 3DGS 30k 的 SSIM、PSNR 和 LPIPS 均优于 7k，符合训练迭代增加带来的渲染质量提升。SuGaR refined 15k 的渲染指标低于 3DGS，说明本次配置下 SuGaR 更偏向表面/网格提取，最终 surface-bound Gaussian 渲染在该室外场景上的测试视角图像质量较弱。

需要注意的是，ETH3D 官方几何评测输入为 point cloud，因此本报告中的 SuGaR 几何结果是从最终 mesh 表面采样 1M 点后得到的官方评测结果。该过程没有修改 SuGaR mesh 本身。

## 8. 结论

本次实验完成了 ETH3D Terrace 场景上的 SuGaR 高精度重建与官方评价。重建流程成功生成 textured mesh、refined PLY 和 TensorBoard 日志；评测部分完成 ETH3D 官方几何指标和 SuGaR 官方渲染指标。

总体来看，本次 SuGaR 重建在较大容差下具有较好的场景覆盖能力，但厘米级几何精度和新视角渲染指标仍有提升空间。后续可以尝试 DN-Consistency regularization、不同 surface level、更多 mesh 采样点、UV texture rendering 评测，以及与 2DGS 或 vanilla 3DGS 做统一表格对比。

