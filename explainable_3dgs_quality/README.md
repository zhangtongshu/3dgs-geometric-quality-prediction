# 3DGS 可解释质量预测

这是一个面向 3D Gaussian Splatting 的质量评估与质量预测软件原型。项目目标不是只做论文实验脚本，而是逐步发展成一个工程化工具：输入一个 3DGS 场景及其相关数据，输出局部几何质量预测、解释结果和 GIS 质量图层。

核心思想：

```text
局部几何误差 ≈ f(视角覆盖、交会角、相机距离、重投影误差、纹理强度、遮挡概率、Gaussian 尺度、深度一致性)
```

同时保留文档中的四组完整解释变量：观测几何变量、影像质量变量、SfM/摄影测量变量和 3DGS 模型变量。

## 环境配置

推荐使用 Conda：

```bash
conda env create -f environment.yml
conda activate gsp-quality
```

也可以使用 pip：

```bash
python -m pip install -r requirements.txt
```

开发时建议安装为 editable 模式：

```bash
python -m pip install -e .
```

## 当前运行方式

先检查场景数据是否齐全：

```bash
python inspect_scene.py --scene data
```

构建空间单元时默认使用 `auto` 策略：如果检测到重建 mesh，则优先构建 mesh surface patches；如果没有 mesh，则退回到 COLMAP 稀疏点 occupied voxels。

```bash
python build_units.py --config configs/example.yaml --mode auto
```

提取真实 COLMAP/SfM 特征：

```bash
python extract_colmap_features.py --sparse data/sparse/0 --output outputs/tables/colmap_point_features.csv
```

第一版仍提供合成 demo，用来验证完整流程：

```bash
python build_units.py --config configs/example.yaml
python extract_features.py --config configs/example.yaml
python train_predictor.py --config configs/example.yaml
python explain.py --config configs/example.yaml
python export_layer.py --config configs/example.yaml
```

也可以一键运行：

```bash
python full_pipeline.py --config configs/example.yaml
```

运行产物会生成到 `outputs/`。该目录默认不纳入版本管理。

## 项目结构

```text
arguments/              参数和配置解析
quality_scene/          场景、相机、空间单元、特征表
quality_features/       四组解释变量计算
quality_predictor/      质量预测模型
quality_layers/         GIS/GeoJSON 质量图层
utils/                  IO、数学、图像、点云工具
scripts/                辅助脚本

build_units.py          局部空间单元构建入口
inspect_scene.py        场景数据检查入口
extract_features.py     多源解释变量提取入口
extract_colmap_features.py  COLMAP/SfM 真实特征提取入口
train_predictor.py      质量预测模型训练入口
explain.py              模型解释入口
export_layer.py         GIS 图层导出入口
full_pipeline.py        一键流程入口

configs/                配置文件
data/                   数据说明和场景 manifest 示例
docs/                   方法说明与特征计算定义
outputs/                运行时输出目录
tests/                  单元测试和端到端测试

environment.yml   Conda 环境
requirements.txt  pip 依赖
pyproject.toml    包元数据与测试配置
```

整体结构参考 3DGS 原始项目的风格：根目录提供可直接运行的任务脚本，核心功能按领域目录组织。

## 方法流程

1. 局部空间单元构建：体素、表面 patch、影像投影网格、立面网格或正射影像像元块。
2. 多源解释变量提取：观测几何、影像质量、SfM/摄影测量、3DGS 模型变量。
3. 真值误差计算：点到面距离、M3C2 距离、高程误差、边缘误差或弱真值标签。
4. 质量预测模型：回归或质量分级。
5. GIS 质量图层生成：输出可量测区、谨慎使用区和不建议量测区。

## 四组解释变量

观测几何变量：

- 可见影像数量
- 平均相机距离
- 最大交会角
- 平均交会角
- 视线方向分布熵
- 相机观测方向离散度

影像质量变量：

- 纹理强度
- 图像梯度
- 局部特征点密度
- 亮度变化
- 阴影比例
- 反光/低纹理指标

SfM/摄影测量变量：

- 重投影误差
- 稀疏点密度
- 相机位姿协方差
- 匹配轨迹长度
- bundle adjustment 残差

3DGS 模型变量：

- Gaussian 数量密度
- Gaussian 平均尺度
- Gaussian 尺度各向异性
- opacity 分布
- 局部渲染深度方差
- 多视角深度一致性

## 开发原则

- demo 代码和真实实现分离。
- 计算定义优先放在可复用模块中，而不是散落在脚本里。
- 运行产物放在 `outputs/`，源码目录保持干净。
- 后续真实数据接入优先补充 COLMAP、图像、Gaussian、点云/mesh 和 GIS 图层适配器。
