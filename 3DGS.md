# 3DGS相关研究

### 首选方向 A：3DGS 测绘质量评价

这是最稳的。

你们可以用小数据集，做严谨评价。比如选择 5–10 个典型小场景：

建筑立面、道路交叉口、树木遮挡区、开阔地、边坡、文物小构件。

比较：

3DGS、SfM/MVS、NeRF、LiDAR 或人工控制点。

评价：

平面误差、高程误差、边缘误差、点到面距离、正射影像误差、遮挡区误差、不同航高/重叠度/相机角度对结果的影响。

这类研究的优势是：**不拼数据规模，拼评价体系和测绘理解**。

### 首选方向 B：面向 UAV 真正射产品的 3DGS

这是最容易和遥感/GIS形成成果的。

选一个小区域，比如一栋楼、一个院落、一个小公园、一个路口。用无人机多视角影像训练 3DGS，然后研究如何生成：

真正射影像、立面正射影像、遮挡检测图、质量置信度图、DSM/表面近似产品。

优势是应用明确，容易被 GIS/遥感期刊接受。

### 首选方向 C：小场景语义 Gaussian Map

这是偏前沿的。

不要追求城市级语义地图，而是做“对象级、小样本、可编辑、可查询”的 3DGS。例如对校园道路资产或文物构件进行语义绑定。

最终目标不是只展示彩色语义，而是能回答：

哪里是路灯？
 某个构件的三维范围在哪里？
 语义对象能否导出为 GIS 要素？
 同一对象在多视角下是否一致？
 语义边界是否稳定？

这个方向更 AI，但也容易形成 GIS 特色。



| 排名 | 方向                              | 推荐程度   |
| ---- | --------------------------------- | ---------- |
| 1    | 3DGS 几何精度与质量评价           | 最推荐     |
| 2    | UAV 影像 3DGS 真正射/立面正射生成 | 很推荐     |
| 3    | 3DGS 不确定性与质量热力图         | 很推荐     |
| 4    | 小场景语义 3DGS 与 GIS 要素挂接   | 推荐       |
| 5    | 3DGS + 点云/BIM/GIS 混合表达      | 推荐       |
| 6    | 小型文物/建筑/边坡场景应用        | 推荐       |
| 7    | 城市级 3DGS 分块与流式            | 不建议主攻 |
| 8    | 大规模动态 4DGS                   | 不建议主攻 |

# 最值得优先读的最新文献

### 1. 直接相关：3DGS + UAV/摄影测量/正射影像

这些文献最接近你的方向，尤其适合做“3DGS 是否能满足测绘产品质量要求”的研究。

1. *Yang, J., Cai, Z., Wang, T., Ye, T., & Gao, H. (2025). Ortho-3DGS: True digital orthophoto generation from unmanned aerial vehicle imagery using the depth-regulated 3D Gaussian splatting. IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing. Link*
    这篇非常重要，主题就是 UAV 影像、真正射影像、3DGS 和几何精度评价。它可以作为你研究“3DGS 测绘产品化”的核心参考。
2. *Cai, Z., Huang, H., Ye, T., & Bian, W. (2025). Orthophoto generation from sparse views via structurally consistent prior-guided 3D Gaussian splatting. Journal of Applied Remote Sensing, 19(4), 044506. [Link](https://www.spiedigitallibrary.org/journals/journal-of-applied-remote-sensing/volume-19/issue-4/044506/Orthophoto-generation-from-sparse-views-via-structurally-consistent-prior-guided/10.1117/1.JRS.19.044506.short)*
    关注稀疏 UAV 视角下的正射影像生成，适合小团队借鉴，因为稀疏视角意味着采集成本和数据量较小。
3. *Previtali, M., Barazzetti, L., & Roncoroni, F. (2024). Orthophoto generation with Gaussian splatting: Mitigating reflective surface artifacts in imagery from low-cost sensors. ISPRS Archives. PDF*
    这篇适合关注低成本传感器、反光表面和正射产品质量问题。对“小团队低成本采集 + 测绘评价”很有参考价值。
4. *Murtiyoso, A., & Macher, H. (2025). Gaussian Splatting for Facade Orthophoto Generation: Comparison with MVS and TLS. ISPRS Archives. [Link](https://isprs-archives.copernicus.org/articles/XLVIII-M-9-2025/1059/2025/isprs-archives-XLVIII-M-9-2025-1059-2025.html)*
    这篇很适合你们，因为立面正射比城市级重建更小、更可控，而且可以用 TLS 或高精度点云作为参考真值。
5. *Wang, X., Xu, Y., & Zhang, W. (2025). HyGS-TDOM: A Hybrid Gaussian Splatting Framework for generating TDOMs from both dense and sparse views. ISPRS Archives. [Link](https://isprs-archives.copernicus.org/articles/XLVIII-1-W5-2025/139/2025/isprs-archives-XLVIII-1-W5-2025-139-2025.html)*
    TDOM 即真正射数字影像图，和测绘成果直接相关。你可以重点看它如何处理 dense/sparse views、如何评价正射质量。
6. *Wang, Q., Zhan, Z., He, J., Tu, Z., Zhu, X., & Yuan, J. (2025). High-Quality Spatial Reconstruction and Orthoimage Generation Using Efficient 2D Gaussian Splatting. arXiv preprint. [Link](https://arxiv.org/abs/2503.19703)*
    这篇虽然是 2D Gaussian Splatting 路线，但对正射影像、空间重建和效率优化有参考价值。

### 2. 几何精度评价：3DGS 点云/表面/多源融合

这类文献更适合你构建“测绘质量评价指标”。

1. *Atik, M. E. (2025). Comparative assessment of neural radiance fields and 3D Gaussian splatting for point cloud generation from UAV imagery. Sensors, 25(10), 2995. [Link](https://www.mdpi.com/1424-8220/25/10/2995)*
    这篇是我最推荐你优先读的之一。它直接比较 NeRF、3DGS 与 UAV 影像点云生成，并使用 M3C2 等方式评估几何精度，很适合作为你设计评价实验的模板。
2. *Qin, K., Li, J., Zlatanova, S., Wu, H., Gao, Y., & Li, Y. (2025). Novel UAV-based 3D reconstruction using dense LiDAR point cloud and imagery: A geometry-aware 3D Gaussian splatting approach. International Journal of Applied Earth Observation and Geoinformation. [Link](https://www.sciencedirect.com/science/article/pii/S1569843225002377)*
    这篇强调 LiDAR 点云、影像与 geometry-aware 3DGS 的结合。对“用 LiDAR 或高精点云作为参考真值评价 3DGS”很有价值。
3. *Yan, L., Song, J., Xie, H., Wei, P., Li, G., Zhu, L., & Fan, Z. (2025). LiDGS: An efficient 3D reconstruction framework integrating lidar point clouds and multi-view images for enhanced geometric fidelity. International Journal of Applied Earth Observation and Geoinformation. [Link](https://www.sciencedirect.com/science/article/pii/S1569843225003772)*
    关注 LiDAR 与多视图影像融合提升几何保真度。你可以借鉴其“几何保真度”评价思路。
4. *Li, P., Hong, Q., Liu, Z., & Cao, Y. (2025). A comprehensive Gaussian splatting evaluation system: From geometric consistency to novel view synthesis. SPIE Proceedings. [Link](https://www.spiedigitallibrary.org/conference-proceedings-of-spie/13557/135570P/A-comprehensive-Gaussian-splatting-evaluation-system--from-geometric-consistency/10.1117/12.3062498.short)*
    这篇题目就很贴合“评价系统”。它不仅看新视图合成，也强调几何一致性，适合你们从“视觉评价”转向“测绘评价”。
5. *Billi, D., Caroti, G., & Piemonte, A. (2025). Metric Error Assessment Regarding Geometric 3D Reconstruction of Transparent Surfaces via SfM Enhanced by 2D and 3D Gaussian Splatting. Sensors, 25(14), 4410. [Link](https://www.mdpi.com/1424-8220/25/14/4410)*
    透明/反光表面是摄影测量和 3DGS 都很难的对象。它的价值在于“metric error assessment”，也就是以量测误差为核心，而不是只看视觉效果。
6. *Wu, Y. Z., Liu, J., & Ji, S. (2024). 3D Gaussian Splatting for large-scale surface reconstruction from aerial images. arXiv preprint. [Link](https://arxiv.org/abs/2409.00381)*
    虽然是大尺度表面重建，但你不必做大场景。重点看它如何处理 aerial images、surface reconstruction 和 geometric accuracy。
7. *Li, Z., Yao, S., Wu, T., Yue, Y., Zhao, W., & Qin, R. (2024). ULSR-GS: Ultra large-scale surface reconstruction Gaussian splatting with multi-view geometric consistency. arXiv preprint. [Link](https://arxiv.org/abs/2412.01402)*
    这篇也偏大尺度，但“multi-view geometric consistency”很值得借鉴。你们可以把它的几何一致性思想缩小到小场景中做质量评价。

### 3. GIS/遗产/小场景应用，适合小团队参考

1. *Yu, Y., Verbree, E., van Oosterom, P., et al. (2025). 3D Gaussian Splatting for modern architectural heritage: Integrating UAV-based data acquisition and advanced photorealistic 3D techniques. AGILE: GIScience Series, 6, 51. [Link](https://agile-giss.copernicus.org/articles/6/51/2025/)*
    这篇很适合 GIS 团队，因为它把 3DGS 放在建筑遗产、UAV 采集、GIScience 语境下讨论，应用尺度也相对可控。
2. *Okutu-Ayiku, S. (2025). The use of Gaussian splatting for 3D digitization for rock mass characterization and visualization. Master’s thesis, Aalto University. [Link](https://aaltodoc.aalto.fi/items/c4f3a668-be2e-472c-afcd-0df11b3dd3be)*
    适合地质、边坡、岩体三维可视化方向。虽然是学位论文，但对小场景应用和几何精度评估有启发。
3. *Sommer, E., Murtiyoso, A., & Koehl, M. (2025). Radiance Fields for Archaeological Documentation of Medieval Rhine Valley Castle Ruins. IEEE International Conference on Imaging Systems and Techniques. Link*
    适合考古、文物、遗址测绘方向。重点可看它如何将 radiance fields / 3DGS 类方法用于文档化和测绘记录。
4. *Shende, R. (2024). Heritage3DMtl: A Multi-modal UAV Dataset of Heritage Buildings for Digital Preservation. Master’s thesis, Concordia University. [PDF](https://spectrum.library.concordia.ca/id/eprint/993780/1/Shende_MCompSc_S2024.pdf)*
    适合找小规模多源数据、遗产建筑数据集和评价方式。

### 二、用于搭建评价体系的基础文献

1. *Kerbl, B., Kopanas, G., Leimkühler, T., & Drettakis, G. (2023). 3D Gaussian Splatting for Real-Time Radiance Field Rendering. ACM Transactions on Graphics, 42(4). [DOI](https://doi.org/10.1145/3592433)*
    这是 3DGS 原始论文，必须引用。但它主要是图形学/新视图合成视角，不是测绘质量评价视角。
2. *Fei, B., Xu, J., Zhang, R., Zhou, Q., Yang, W., & He, Y. (2024). 3D Gaussian Splatting as New Era: A Survey. IEEE Transactions / arXiv preprint. [Link](https://arxiv.org/abs/2402.07181)*
    适合作为综述性引用，帮助你定位 3DGS 的发展脉络。
3. *Xu, Z., Chen, G., Li, F., Chen, L., & Cheng, Y. (2025). A survey on surface reconstruction based on 3D Gaussian splatting. PeerJ Computer Science. [Link](https://peerj.com/articles/cs-3034/)*
    如果你要强调“表面重建质量”而不只是渲染质量，这篇综述值得看。
4. *Lague, D., Brodu, N., & Leroux, J. (2013). Accurate 3D comparison of complex topography with terrestrial laser scanner: Application to the Rangitikei canyon. ISPRS Journal of Photogrammetry and Remote Sensing, 82, 10–26. DOI*
    这篇不是 3DGS，但非常重要，因为 M3C2 是点云变化检测和点云误差评价中常用方法。你做 3DGS 生成点云/表面与 TLS/LiDAR 真值对比时可以引用。
5. *James, M. R., Robson, S., & Smith, M. W. (2017). 3-D uncertainty-based topographic change detection with structure-from-motion photogrammetry: Precision maps for ground control and directly georeferenced surveys. Earth Surface Processes and Landforms, 42(12), 1769–1788. DOI*
    这篇对“不确定性图”“精度图”“控制点/直接地理定位误差”很有帮助。你可以把它的方法思想迁移到 3DGS 质量热力图上。

# 最推荐优先考虑的数据集

### 1. Heritage3DMtl：文化遗产建筑多模态 UAV 数据集

这是我认为最适合你起步的公开数据之一。

它面向建筑遗产数字化，包含 UAV 图像、相机位姿、点云等数据，论文中也讨论了 NeRF 和 Gaussian Splatting 的使用。对你来说，它的优势是场景尺度适中，和 GIS、摄影测量、建筑遗产、3DGS 都比较贴近，不像自动驾驶数据集那样过于偏移动感知。

适合做：

3DGS 几何质量评价；
 UAV 影像重建与点云对比；
 建筑立面/屋顶局部质量分析；
 3DGS 与摄影测量结果对比；
 GIS 质量图层表达。

参考：
 *Shende, R. (2024). Heritage3DMtl: A Multi-modal UAV Dataset of Heritage Buildings for Digital Preservation. Master’s thesis, Concordia University. [PDF](https://spectrum.library.concordia.ca/id/eprint/993780/1/Shende_MCompSc_S2024.pdf)*

------

### 2. Tanks and Temples

这是三维重建领域非常经典的数据集，包含多视图图像和激光扫描获得的参考三维模型/点云，常用于评估 MVS、NeRF、3DGS 等重建质量。

优点是质量高、评测传统成熟、很多论文引用。缺点是它不是 GIS/测绘场景，更多是计算机视觉三维重建基准，坐标、控制点、GIS 产品化属性较弱。

适合做：

算法验证；
 误差指标测试；
 点云/mesh 与 3DGS 重建结果比较；
 作为第一阶段练手数据。

参考：
 *Knapitsch, A., Park, J., Zhou, Q.-Y., & Koltun, V. (2017). Tanks and Temples: Benchmarking Large-Scale Scene Reconstruction. ACM Transactions on Graphics, 36(4). https://doi.org/10.1145/3072959.3073599*

------

### 3. ETH3D Benchmark

ETH3D 也是很适合做几何质量评价的数据集，提供高分辨率多视图图像和激光扫描真值，常用于多视图立体匹配和三维重建评估。

它比很多 NeRF 数据集更适合“几何精度”问题，因为它本来就是为了三维重建评估设计的。缺点同样是 GIS 属性不强，但作为质量预测模型的训练/验证数据很合适。

适合做：

MVS/3DGS 几何误差评价；
 局部误差预测；
 点到面距离、完整性、精度评价；
 跨场景泛化实验。

参考：
 *Schöps, T., Schönberger, J. L., Galliani, S., Sattler, T., Schindler, K., Pollefeys, M., & Geiger, A. (2017). A Multi-View Stereo Benchmark with High-Resolution Images and Multi-Camera Videos. CVPR. https://www.eth3d.net/*

------

## 二、可以作为补充验证的数据集

### 4. ScanNet / ScanNet++

这类数据集包含室内 RGB-D、点云/mesh、相机轨迹等，适合做室内三维重建和质量分析。但它不是测绘/GIS 场景，尺度偏室内，且很多点云来自 RGB-D 而不是测绘级 TLS。

适合做：

方法调试；
 室内局部质量预测；
 RGB-D/点云/图像联合实验；
 语义质量评价。

不太适合直接作为“测绘级 3DGS 质量评价”的主数据。

参考：
 *Dai, A., Chang, A. X., Savva, M., Halber, M., Funkhouser, T., & Nießner, M. (2017). ScanNet: Richly-annotated 3D Reconstructions of Indoor Scenes. CVPR. https://www.scan-net.org/*

------

### 5. KITTI / SemanticKITTI / nuScenes / Waymo Open Dataset

这些自动驾驶数据集通常包含相机图像、LiDAR 点云、位姿、标定信息，是“同一场景图像 + 点云”的典型代表。

但它们的问题是：
 场景是车载动态道路环境；
 LiDAR 点云稀疏、扫描线结构明显；
 不一定适合做高精度三维表面重建；
 动态物体多；
 3DGS 训练需要处理长序列、运动物体和视角分布问题。

适合做：

道路场景 3DGS/LiDAR 融合；
 车载场景几何可靠性分析；
 动态干扰影响研究；
 道路资产/交通场景探索。

不建议你第一步就从这类数据集开始，除非你想转向自动驾驶或道路资产方向。

参考：
 *Geiger, A., Lenz, P., Stiller, C., & Urtasun, R. (2013). Vision meets Robotics: The KITTI Dataset. IJRR, 32(11), 1231–1237. http://www.cvlibs.net/datasets/kitti/*
 *Caesar, H., Bankiti, V., Lang, A. H., et al. (2020). nuScenes: A multimodal dataset for autonomous driving. CVPR. https://www.nuscenes.org/*
 *Behley, J., Garbade, M., Milioto, A., et al. (2019). SemanticKITTI: A Dataset for Semantic Scene Understanding of LiDAR Sequences. ICCV. http://www.semantic-kitti.org/*

------

### 6. UrbanScene3D / Mill 19 / MatrixCity / GauU-Scene / Culture3D

这些更接近“大场景 3DGS / 城市场景 / UAV 场景”的方向。它们对研究 3DGS 和大场景重建有价值，但未必都有高精度 LiDAR 真值或测绘级评估条件。

例如 GauU-Scene 和 Culture3D 这类数据集更偏向高斯泼溅、大规模场景或文化地标渲染基准；适合做 3DGS 训练和视觉质量评价，但是否适合作为“几何质量真值评价”要具体检查其是否提供 LiDAR/TLS 参考点云和可靠位姿。

适合做：

第二阶段扩展；
 大场景泛化验证；
 3DGS 可视化和渲染质量测试；
 文化遗产/城市地标方向探索。

不建议作为第一批核心数据。

参考：
 *Xiong, B., Li, Z., & Li, Z. (2024). GauU-Scene: A Scene Reconstruction Benchmark on Large Scale 3D Reconstruction Dataset Using Gaussian Splatting. arXiv. https://arxiv.org/abs/2401.14032*
 *Zheng, X., Zhang, S., Lin, W., & Zhang, A. (2025). CULTURE3D: A Large-Scale and Diverse Dataset of Cultural Landmarks and Terrains for Gaussian-Based Scene Rendering. arXiv. https://arxiv.org/abs/2501.06927*



| 优先级 | 数据集类型                              | 推荐理由                                       |
| ------ | --------------------------------------- | ---------------------------------------------- |
| 1      | ETH3D / Tanks and Temples               | 数据成熟，有图像和几何真值，适合先跑通质量评价 |
| 2      | Heritage3DMtl                           | 更接近 UAV、建筑、GIS/遗产场景，适合做应用论文 |
| 3      | 自采小场景 + 少量控制点/TLS             | 最能体现 GIS/测绘特色                          |
| 4      | KITTI/nuScenes/SemanticKITTI            | 适合道路/自动驾驶方向，不建议第一步用          |
| 5      | GauU-Scene/Culture3D 等 3DGS 大场景数据 | 适合后续扩展，不适合刚起步做几何质量评价       |

# 论文建议

------

## 一、你真正要避免的论文形态

你担心的论文形态大概是这样：

我选了 3 个场景；
分别训练 3DGS；
用点云真值算误差；
发现影像数量多误差小、遮挡区域误差大、弱纹理区域误差大；
最后总结一些经验。

这种论文的问题是：

泛化性弱；
机理解释浅；
结论容易显而易见；
场景一换，规律可能变；
审稿人会问：这和普通摄影测量质量分析有什么本质区别？

所以，你的判断是对的：**单纯做案例实验不够。**

------

## 二、把问题改成“质量预测”，创新性会明显提高

更好的研究问题是：

> **3DGS 几何误差能否由一组可解释的观测几何、影像质量和模型参数共同预测？**

也就是说，你不只是说“视角覆盖会影响误差”，而是构建一个局部质量预测函数：

```text
局部几何误差 ≈ f(视角覆盖、交会角、相机距离、重投影误差、纹理强度、遮挡概率、Gaussian尺度、深度一致性)
```

这样论文的创新点就从“现象观察”变成了“模型构建”。

你可以把目标设成两类：

第一类是回归问题：预测某个局部区域的点到面误差、M3C2 距离或高程误差。

第二类是分类问题：判断某个区域是否达到测绘可用标准，比如“可量测 / 谨慎使用 / 不建议量测”。

对 GIS 来说，第二类反而更有工程价值。

------

## 三、这个方向的“机理”可以从摄影测量和多视几何解释

3DGS 虽然是新方法，但它的几何质量并不是完全黑箱。它的几何基础仍然强烈依赖 SfM、多视影像、相机位姿、视角覆盖和图像匹配质量。

因此，你可以用摄影测量和多视几何的机制来解释，而不是只靠经验描述。

### 1. 交会几何解释

一个表面点如果被多个相机从不同方向观测到，三维位置约束更强；如果所有相机都在差不多同一个方向，深度方向就很不稳定。

所以可以定义：

视角数量；
平均观测距离；
最大/平均交会角；
视线方向分布熵；
基高比或基线深度比。

这些变量与几何误差之间有明确的摄影测量解释。

### 2. 重投影误差解释

SfM 阶段如果某个区域的特征点重投影误差大，说明相机位姿、匹配点或局部几何本身不稳定。3DGS 后续即便渲染得很好，也可能是在不稳定几何上优化外观。

所以重投影误差可以作为质量预测变量。

### 3. 纹理与匹配稳定性解释

弱纹理、重复纹理、玻璃、反光表面会导致匹配不稳定。3DGS 可以通过颜色和透明度优化“看起来对”，但不保证几何位置对。

可以用图像梯度、局部纹理熵、特征点密度来解释。

### 4. 遮挡解释

遮挡区的观测次数少，且可见视角不连续，容易产生漂浮 Gaussian、错误表面或孔洞。遮挡不是一个经验因素，而是可计算的“可见性问题”。

可以用每个空间单元被多少张图像看到、从哪些方向看到来建模。

### 5. Gaussian 参数解释

3DGS 自身的参数也可以成为质量线索。例如：

Gaussian 尺度过大，可能表示局部几何不确定或表面被过度平滑；
Gaussian 各向异性强，可能表示表面方向明确，也可能表示不稳定拉伸；
不透明度异常、局部 Gaussian 密度异常，可能对应遮挡或重建不稳定区域；
不同视角渲染深度不一致，可能表示几何不可靠。

这样你就能把 3DGS 的“模型内部状态”引入质量评价，而不是只做外部误差对比。

------

## 四、建议你把论文定位成“可解释质量预测框架”

我建议题目不要写成：

“3DGS 几何质量影响因素分析”

而写成：

**面向地理空间应用的 3DGS 几何质量可解释预测方法**

或者：

**基于观测几何与模型参数的 3D Gaussian Splatting 重建质量估计**

或者：

**无需密集真值点云的 3DGS 局部几何可靠性预测与 GIS 表达**

这样论文立意会高很多。

------

## 五、可以设计一个比较清晰的方法框架

### 第一步：空间单元划分

把场景划分成小的空间单元，例如：

体素；
表面 patch；
影像投影网格；
立面网格；
正射影像像元块。

每个单元对应一个局部区域。

### 第二步：为每个单元计算解释变量

可以分四组。

**观测几何变量：**

```text
可见影像数量
平均相机距离
最大交会角
平均交会角
视线方向分布熵
相机观测方向离散度
```

**影像质量变量：**

```text
纹理强度
图像梯度
局部特征点密度
亮度变化
阴影比例
反光/低纹理指标
```

**SfM/摄影测量变量：**

```text
重投影误差
稀疏点密度
相机位姿协方差，如果能获得
匹配轨迹长度
bundle adjustment 残差
```

**3DGS 模型变量：**

```text
Gaussian 数量密度
Gaussian 平均尺度
Gaussian 尺度各向异性
opacity 分布
局部渲染深度方差
多视角深度一致性
```

### 第三步：计算目标变量

如果有 TLS 或高精点云真值，就计算：

```text
点到面距离
M3C2 距离
平面误差
高程误差
边缘偏差
```

如果没有高精点云，也可以用检查点、已知平面、建筑边线或人工量测作为弱真值。

### 第四步：建立预测模型

不要一开始用复杂深度学习。你可以用可解释模型：

线性回归；
广义加性模型 GAM；
随机森林；
XGBoost；
SHAP 解释；
分层贝叶斯模型，如果你有统计基础。

对于第一篇论文，随机森林/XGBoost + SHAP 已经足够形成“可解释质量预测”。

### 第五步：跨场景验证

这是解决你担心“不能泛化”的关键。

不要只做同场景随机划分，而要做：

场景 A、B 训练，场景 C 测试；
建筑场景训练，立面场景测试；
不同影像数量下测试；
不同采集高度/距离下测试。

哪怕预测精度不是特别高，只要能证明某些变量具有稳定解释力，论文就比单纯实验分析强很多。

### 第六步：生成 GIS 质量图层

最后输出：

可量测区；
风险区；
遮挡不可靠区；
高误差预测区；
质量等级图；
质量元数据。

这就是 GIS 特色。

------

## 六、你可以提出一个很有价值的核心指标：局部可观测性

我建议你重点围绕一个概念做文章：

> **Local Observability，局部可观测性。**

它比“影响因素分析”更像一个学术概念。

你可以定义局部可观测性指数，例如：

```text
O = w1 × 视角数量
  + w2 × 交会角质量
  + w3 × 纹理质量
  + w4 × 特征点密度
  - w5 × 遮挡程度
  - w6 × 重投影误差
```

或者不用手工权重，用模型学习权重。

然后验证：

局部可观测性越高，几何误差越小；
局部可观测性可以预测 3DGS 的几何可靠区域；
该指标在不同场景中具有一定稳定性；
该指标可用于采集规划和质量控制。

这就不是简单案例分析了，而是提出一个**可计算、可解释、可迁移的质量评价指标**。

------

## 七、这篇论文可以形成三个层次的创新

### 创新 1：从结果评价转向过程评价

传统做法是重建完成后拿真值点云比误差。你的方法是根据重建过程中的可观测变量预测误差。

这有工程意义，因为真实生产中不一定有高精真值点云。

### 创新 2：从全局平均误差转向局部空间质量

很多论文只报告一个 RMSE 或 Chamfer Distance。GIS 应用更关心哪里可靠、哪里不可靠。

你可以提出局部质量图层。

### 创新 3：从黑箱结果转向可解释机制

你不是只说“纹理影响质量”，而是用观测几何、重投影误差、Gaussian 参数和 SHAP/统计模型解释为什么影响。

这会明显增强论文的理论性。

------

## 八、你可以把实验设计得更像“控制变量实验”

为了避免案例味太重，你可以设计小规模但严谨的控制变量实验。

例如同一个场景，构造不同数据条件：

```text
影像数量：30 / 60 / 120 / 240
视角类型：仅正视 / 正视+斜视 / 环绕式
纹理条件：原始 / 模糊 / 降采样 / 加噪
控制点：无控制点 / 少量控制点 / 多控制点
遮挡比例：无遮挡 / 部分遮挡
```

这样你不是“碰巧观察到”，而是在实验上构建因果线索。

你甚至可以用合成数据补充实验，因为合成数据能控制相机位置、纹理、噪声、遮挡。真实数据用于验证，合成数据用于机制分析。这样机理解释会更强。

------

## 九、一个更强的论文问题表述

你可以把论文问题写成三个研究问题：

**RQ1：3DGS 局部几何误差是否可以由可观测的采集几何、影像质量和模型参数预测？**

**RQ2：哪些变量对几何质量具有跨场景稳定解释力？**

**RQ3：预测得到的局部质量图层能否用于 GIS 场景下的测绘可用性分级？**

这个问题表述比“分析影响因素”高级很多。

------

## 十、可能的论文框架

标题：

**面向 GIS 应用的 3D Gaussian Splatting 局部几何质量可解释预测方法**

摘要主线：

3DGS 视觉效果好，但几何质量不稳定；
现有评价依赖真值点云，难以用于实际生产；
本文提出一个局部几何质量预测框架；
从观测几何、影像质量、SfM 残差和 Gaussian 参数提取可解释变量；
建立局部误差预测模型；
在多个小场景上验证跨场景泛化能力；
输出 GIS 可用的质量等级图层。

方法部分：

1. 局部空间单元构建。
2. 多源解释变量提取。
3. 真值误差计算。
4. 质量预测模型。
5. GIS 质量图层生成。

实验部分：

1. 同场景预测。
2. 跨场景预测。
3. 变量重要性分析。
4. 控制变量实验。
5. 与简单指标对比，比如仅用点密度、仅用重投影误差。

讨论部分：

3DGS 哪些区域适合测量；
哪些区域只能用于可视化；
质量预测失败的原因；
对采集规划的启示。

------

## 十一、这个方向的风险和应对

### 风险 1：预测精度不高

这很正常。几何误差受很多复杂因素影响。你不一定要追求特别高的回归精度，可以转为质量分级：

```text
高可靠 / 中等可靠 / 低可靠
```

分类比精确预测误差更稳，也更符合工程应用。

### 风险 2：跨场景泛化一般

可以把论文目标改成“识别稳定风险因素”和“质量预警”，而不是声称精确预测所有场景误差。

### 风险 3：变量太多，机理混乱

一开始不要贪多。建议第一版只用三类变量：

观测几何；
SfM 残差；
Gaussian 尺度/密度。

影像纹理变量可以作为增强项。

### 风险 4：没有 LiDAR 真值

可以用三种替代：

高质量 MVS 点云作为近似真值；
人工检查点/控制点；
规则建筑平面和边线作为局部真值。

但如果要发更好的期刊，最好至少拿到一个小场景 TLS 或手持 LiDAR 点云。

------

## 十二、我建议你最终把创新点改成这样

不要写：

“分析影像数量、视角、纹理、遮挡等因素对 3DGS 几何质量的影响。”

改成：

> **提出一种面向 GIS 应用的 3DGS 局部几何质量可解释预测框架。该框架基于观测几何、SfM 残差和 Gaussian 参数，在缺少密集真值点云的应用条件下，对三维模型局部几何可靠性进行估计，并生成可接入 GIS 的质量等级图层。**

这个表述明显更像一个方法贡献。

------

## 十三、我的判断

你这个担心不是阻碍，反而说明你已经抓到了论文成败的关键。

**不建议你做“影响因素分析型论文”。**
**建议你做“局部几何质量预测与可靠性分级型论文”。**

这样既有理论抓手，也有工程出口：

理论抓手：多视几何、可观测性、不确定性、可解释建模；
方法抓手：局部质量预测模型；
GIS 抓手：质量图层、可量测性分区、空间元数据；
项目抓手：低成本实景三维重建质量控制。

这是一个比单纯实验分析更稳、更容易持续发展的方向。

------

## 可重点参考的文献

- Zou, Q. (2025). 3D Mapping with Probabilistic Uncertainty Measures. *Doctoral thesis, Leibniz Universität Hannover*. https://repo.uni-hannover.de/items/18349e6d-ac52-4fdd-83e7-b649d4c49c40
- Winiwarter, L., Schulte, F., Wang, J., et al. (2025). Assessing the Potential of Neural Radiance Fields and Gaussian Splatting for Change Detection and Change Quantification. *JISDM 2025*. https://jisdm2025.gik.kit.edu/downloads/JISDM2025_Winiwarter_et_al.pdf
- Petrovska, I., & Jutzi, B. (2025). Impact of Rain on 3D Reconstruction with Multi-View Stereo, Neural Radiance Fields and Gaussian Splatting. *ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences*. https://isprs-annals.copernicus.org/articles/X-4-W6-2025/169/2025/
- Zhang, H. X., Yang, Y., & Zou, Z. (2025). Autonomous unmanned aerial vehicles exploration for semantic indoor reconstruction using 3D Gaussian splatting. *Data-Centric Engineering*. https://www.cambridge.org/core/journals/data-centric-engineering/article/autonomous-unmanned-aerial-vehicles-exploration-for-semantic-indoor-reconstruction-using-3d-gaussian-splatting/3BAD58F4DE5C0CDD31183FDB03174DA1
- Younis, T., & Cheng, Z. (2025). Sparse-view 3D reconstruction: Recent advances and open challenges. *arXiv preprint*. https://arxiv.org/abs/2507.16406
- Wang, T., Wang, X., Hou, Y., Xu, Y., & Zhang, W. (2025). PG-SAG: Parallel Gaussian splatting for fine-grained large-scale urban buildings reconstruction via semantic-aware grouping. *Journal of Photogrammetry and Remote Sensing / arXiv*. https://arxiv.org/pdf/2501.01677
- Kang, X. (2025). Geometric Deep Learning for Camera Pose Prediction, Registration, Depth Estimation, and 3D Reconstruction. *Doctoral thesis / arXiv*. https://arxiv.org/abs/2509.01873
- Zhu, H., Zhang, Z., Zhao, J., Duan, H., Ding, Y., & Xiao, X. (2024). Scene reconstruction techniques for autonomous driving: A review of 3D Gaussian splatting. *Artificial Intelligence Review*. https://doi.org/10.1007/s10462-024-10955-4



# 论文推荐

下面这些都是真实可检索文献。我按用途分成三类：**评价指标/测绘质量评估**、**改善 3DGS 几何质量的方法**、**综述/入口文献**。

## 总体建议

如果你的目标是评价 3DGS 的“几何质量”或“测绘质量”，不要只看 PSNR/SSIM/LPIPS。3DGS 原始论文主要优化新视角渲染，几何上常出现“浮点 Gaussian、表面厚度、深度不连续、边缘毛刺、透明/反光表面错误”等问题。更适合的评价体系是：
**点云/网格到真值的 accuracy、completeness、Chamfer distance、F-score、normal consistency、depth RMSE、尺度误差、控制点/检查点 RMSE、与 TLS/LiDAR/SfM-MVS 的配准残差，以及 SLAM 场景下的 ATE/RPE。**

------

## 一、强烈推荐：直接改善 3DGS 几何/表面质量

1. *Guédon, A., & Lepetit, V. (2024). SuGaR: Surface-Aligned Gaussian Splatting for Efficient 3D Mesh Reconstruction and High-Quality Mesh Rendering. CVPR 2024. [CVF](https://openaccess.thecvf.com/content/CVPR2024/html/Guedon_SuGaR_Surface-Aligned_Gaussian_Splatting_for_Efficient_3D_Mesh_Reconstruction_and_CVPR_2024_paper.html)*
   经典必读。它把 Gaussian 约束到更贴近表面的结构上，并用于高质量网格提取。适合你关注“3DGS 结果能否作为测绘/建模几何成果”的问题。
2. *Huang, B., Yu, Z., Chen, A., Geiger, A., & Gao, S. (2024). 2D Gaussian Splatting for Geometrically Accurate Radiance Fields. SIGGRAPH 2024 / ACM Transactions on Graphics. [arXiv](https://arxiv.org/abs/2403.17888)*
   这是几何准确性方向非常重要的工作。核心思想是用 2D surfel-like Gaussian 替代体状 3D Gaussian，减少表面厚度和多层漂浮问题，对表面重建和深度一致性更友好。
3. *Yu, Z., Sattler, T., & Geiger, A. (2024). Gaussian Opacity Fields: Efficient Adaptive Surface Reconstruction in Unbounded Scenes. ACM Transactions on Graphics, 43(6). [DOI](https://dl.acm.org/doi/10.1145/3687937)*
   适合大场景/无界场景表面提取。它关注如何从 Gaussian 表达中提取可靠 surface，是从“渲染表示”走向“几何实体”的关键论文。
4. *Turkulainen, M., Ren, X., Melekhov, I., et al. (2025). DN-Splatter: Depth and Normal Priors for Gaussian Splatting and Meshing. CVPR 2025. [arXiv](https://arxiv.org/abs/2403.17822)*
   直接针对深度和法向先验，引入 depth-normal priors 来提升几何一致性和 mesh 质量。适合 RGB-D、室内扫描、移动端建图等场景。
5. *Wolf, Y., Bracha, A., & Kimmel, R. (2024). GS2Mesh: Surface Reconstruction from Gaussian Splatting via Novel Stereo Views. ECCV 2024. [arXiv](https://arxiv.org/abs/2404.01810)*
   通过从 3DGS 渲染新的立体视图再做表面重建。适合研究“已有 3DGS 模型如何后处理成可评价网格”。
6. *Fan, L., Yang, Y., Li, M., Li, H., & Zhang, Z. (2024). Trim 3D Gaussian Splatting for Accurate Geometry Representation. arXiv:2406.07499. [arXiv](https://arxiv.org/abs/2406.07499)*
   重点处理几何表达不准确和冗余 Gaussian 问题，常被后续几何增强方法引用。适合看“剪枝/正则化/几何清理”路线。
7. *Li, Z., Yao, S., Wu, T., Yue, Y., Zhao, W., & Qin, R. (2024). ULSR-GS: Ultra Large-Scale Surface Reconstruction Gaussian Splatting with Multi-View Geometric Consistency. arXiv:2412.01402. [arXiv](https://arxiv.org/abs/2412.01402)*
   与城市级、超大规模、测绘级重建更接近。它强调多视几何一致性，对航测、街景、城市建模方向很有参考价值。
8. *Ren, X., Turkulainen, M., Wang, J., et al. (2025). AGS-Mesh: Adaptive Gaussian Splatting and Meshing with Geometric Priors for Indoor Room Reconstruction Using Smartphones. 3DV 2025. [arXiv](https://arxiv.org/abs/2411.19271)*
   面向手机室内重建，用几何先验提升 mesh。适合看低成本采集条件下如何保证房间级几何质量。

------

## 二、测绘/度量误差评价相关

1. *Billi, D., Caroti, G., & Piemonte, A. (2025). Metric Error Assessment Regarding Geometric 3D Reconstruction of Transparent Surfaces via SfM Enhanced by 2D and 3D Gaussian Splatting. Sensors, 25(14), 4410. [DOI](https://doi.org/10.3390/s25144410)*
   这篇很贴近你说的“测绘质量评价”。它不是只看视觉效果，而是做 metric error assessment，尤其关注透明表面这类传统 SfM/MVS 与 3DGS 都容易出错的对象。
2. *Wijaya, H. M., & Handayani, H. H. (2024). Gaussian Splatting for Rapid and Precise 3D Modeling in Mapping Application: Literature Review. IEEE Asia-Pacific Conference proceedings. [IEEE](https://ieeexplore.ieee.org/document/10932937)*
   测绘应用综述性质，适合快速了解 Gaussian Splatting 在 mapping/3D modeling 中的潜力、限制和评价关注点。
3. *Knapitsch, A., Park, J., Zhou, Q.-Y., & Koltun, V. (2017). Tanks and Temples: Benchmarking Large-Scale Scene Reconstruction. ACM Transactions on Graphics, 36(4). [DOI](https://doi.org/10.1145/3072959.3073599)*
   不是 3DGS 论文，但它的 accuracy、completeness、F-score 评价体系非常适合拿来评价 3DGS 生成的点云/网格。
4. *Schöps, T., Schönberger, J. L., Galliani, S., Sattler, T., Schindler, K., Pollefeys, M., & Geiger, A. (2017). A Multi-View Stereo Benchmark with High-Resolution Images and Multi-Camera Videos. CVPR 2017. [DOI](https://doi.org/10.1109/CVPR.2017.272)*
   ETH3D 基准。适合严肃评价 MVS/3DGS 表面重建精度，尤其是与高精度真值点云比较。
5. *Jensen, R., Dahl, A., Vogiatzis, G., Tola, E., & Aanæs, H. (2014). Large Scale Multi-view Stereopsis Evaluation. CVPR 2014. [DOI](https://doi.org/10.1109/CVPR.2014.406)*
   DTU 数据集相关评价文献。很多 3DGS 表面重建论文会在 DTU 上报告 Chamfer distance、F-score 等几何指标。

------

## 三、综述入口：帮你系统追文献

1. *Fei, B., Xu, J., Zhang, R., Zhou, Q., Yang, W., & He, Y. (2024). 3D Gaussian Splatting as New Era: A Survey. IEEE Transactions on Visualization and Computer Graphics. [arXiv](https://arxiv.org/abs/2402.07181)*
   综合性强，适合建立 3DGS 技术谱系。里面会涉及几何、压缩、动态、SLAM、编辑等方向。
2. *Dalal, A., Hagen, D., Robbersmyr, K. G., et al. (2024). Gaussian Splatting: 3D Reconstruction and Novel View Synthesis—A Review. IEEE Access. [IEEE](https://ieeexplore.ieee.org/document/10545567)*
   更偏重 3D 重建和新视角合成的综述，适合作为入门和查相关工作的索引。
3. *Xu, Z., Chen, G., Li, F., Chen, L., & Cheng, Y. (2025). A Survey on Surface Reconstruction Based on 3D Gaussian Splatting. PeerJ Computer Science. [PeerJ](https://peerj.com/articles/cs-3034/)*
   这篇最贴近“3DGS 表面重建/几何质量改善”的综述，可以优先读。
4. *Tosi, F., Zhang, Y., Gong, Z., Mattoccia, S., et al. (2026). How NeRFs and 3D Gaussian Splatting Are Reshaping SLAM: A Survey. IEEE Transactions paper / arXiv version. [arXiv](https://arxiv.org/abs/2402.13255)*
   如果你关注“建图质量”而不只是离线重建，这篇值得看。它会涉及 SLAM 中的地图质量、轨迹误差、深度/几何一致性等问题。

------

## 建议阅读顺序

先读：**SuGaR → 2DGS → GOF → DN-Splatter → GS2Mesh**。
如果你偏测绘/工程评价，再读：**Billi et al. 2025 → Tanks and Temples → ETH3D → DTU**。
如果你做城市级或航测大场景，重点看：**ULSR-GS、GOF、2DGS、Tanks and Temples/ETH3D 的评价体系**。

## 你可以重点关注的评价指标

| 评价目标          | 推荐指标                                                     |
| ----------------- | ------------------------------------------------------------ |
| 点云/网格几何精度 | accuracy, completeness, Chamfer distance, F-score            |
| 表面质量          | normal consistency, mesh completeness, hole ratio, edge artifacts |
| 深度质量          | depth RMSE, AbsRel, depth-normal consistency                 |
| 测绘度量质量      | GCP/check point RMSE, scale error, ICP residual, cloud-to-cloud distance |
| SLAM/建图         | ATE, RPE, map completeness, trajectory consistency           |
| 可视化质量        | PSNR, SSIM, LPIPS，但不能替代几何评价                        |

**You've experienced ScholarGPT — now meet what's next.**
*Scholar Deep Research Agent* 将你的研究体验提升到下一层：
🔍 覆盖 3.5 亿+ 来自顶级学术出版商的可信论文，并按小时更新。
🧠 多个高级 AI 模型深入检索数百万来源，快速定位关键洞见。
📝 自动生成重点、高质量笔记和可视化报告。
📁 全部直接保存到你的 AI 知识库。
ScholarGPT 帮你搜索；现在，进一步改变你的思考方式。
[探索 Scholar Deep Research](https://bit.ly/43rXgSx)