from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUT = Path(r"F:\gs\2DGS_ETH3D_Terrace_实验报告.docx")

BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
INK = RGBColor(25, 38, 55)
MUTED = RGBColor(95, 105, 115)
LIGHT = "F2F4F7"
PALE_BLUE = "E8EEF5"
PALE_GOLD = "FFF4CE"
WHITE = "FFFFFF"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=100, start=120, bottom=100, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in (("top", top), ("start", start), ("bottom", bottom), ("end", end)):
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_widths(table, widths):
    table.autofit = False
    for row in table.rows:
        for idx, width in enumerate(widths):
            row.cells[idx].width = Inches(width)
            tc_pr = row.cells[idx]._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(int(width * 1440)))
            tc_w.set(qn("w:type"), "dxa")


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    set_table_widths(table, widths)
    header = table.rows[0]
    set_repeat_table_header(header)
    for idx, text in enumerate(headers):
        cell = header.cells[idx]
        set_cell_shading(cell, PALE_BLUE)
        set_cell_margins(cell)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(text)
        run.bold = True
        run.font.size = Pt(10)
    for row_data in rows:
        row = table.add_row()
        for idx, text in enumerate(row_data):
            cell = row.cells[idx]
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            run = p.add_run(str(text))
            run.font.size = Pt(9.5)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return table


def add_code(doc, text):
    p = doc.add_paragraph()
    p.style = "Code"
    for line in text.strip().splitlines():
        run = p.add_run(line + "\n")
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        run.font.size = Pt(8.5)
    return p


def add_bullet(doc, text):
    p = doc.add_paragraph(style="List Bullet")
    p.add_run(text)
    return p


def add_note(doc, title, text, fill=PALE_GOLD):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    set_table_widths(table, [6.5])
    cell = table.cell(0, 0)
    set_cell_shading(cell, fill)
    set_cell_margins(cell, top=140, bottom=140, start=180, end=180)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    r = p.add_run(f"{title}：")
    r.bold = True
    r.font.color.rgb = DARK_BLUE
    p.add_run(text)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.8)
section.bottom_margin = Inches(0.75)
section.left_margin = Inches(0.9)
section.right_margin = Inches(0.9)
section.header_distance = Inches(0.35)
section.footer_distance = Inches(0.35)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Microsoft YaHei"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
normal.font.size = Pt(10.5)
normal.font.color.rgb = INK
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.1

for name, size, color, before, after in [
    ("Title", 23, INK, 0, 5),
    ("Subtitle", 12, MUTED, 0, 16),
    ("Heading 1", 16, BLUE, 14, 7),
    ("Heading 2", 13, BLUE, 10, 5),
    ("Heading 3", 11.5, DARK_BLUE, 8, 4),
]:
    style = styles[name]
    style.font.name = "Microsoft YaHei"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    style.font.size = Pt(size)
    style.font.color.rgb = color
    style.font.bold = name != "Subtitle"
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.keep_with_next = True

code = styles.add_style("Code", 1)
code.font.name = "Consolas"
code._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
code.font.size = Pt(8.5)
code.paragraph_format.left_indent = Inches(0.2)
code.paragraph_format.right_indent = Inches(0.2)
code.paragraph_format.space_before = Pt(3)
code.paragraph_format.space_after = Pt(7)
code.paragraph_format.line_spacing = 1.0

for list_name in ("List Bullet", "List Number"):
    style = styles[list_name]
    style.font.name = "Microsoft YaHei"
    style._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
    style.font.size = Pt(10.5)
    style.paragraph_format.space_after = Pt(4)

header = section.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
run = header.add_run("2DGS 实验记录 | ETH3D Terrace")
run.font.name = "Microsoft YaHei"
run._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
run.font.size = Pt(8.5)
run.font.color.rgb = MUTED

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
footer._p.append(field)

title = doc.add_paragraph(style="Title")
title.add_run("2D Gaussian Splatting 实验报告")
subtitle = doc.add_paragraph(style="Subtitle")
subtitle.add_run("ETH3D Terrace 场景 · 30k 迭代 · 分辨率缩放 r=2")

metadata = [
    ("实验日期", "2026-06-10"),
    ("计算平台", "AutoDL · NVIDIA GeForce RTX 4090 D 24 GB"),
    ("代码版本", "2D Gaussian Splatting，commit 335ad61"),
    ("实验状态", "训练、渲染、图像评估与几何评估均已完成"),
]
for label, value in metadata:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(f"{label}：")
    r.bold = True
    r.font.color.rgb = DARK_BLUE
    p.add_run(value)

add_note(
    doc,
    "核心结论",
    "本次实验成功跑通 2DGS 完整流程，图像渲染质量为 PSNR 19.463、SSIM 0.7648、"
    "LPIPS 0.3519。几何网格与 ETH3D 激光扫描真值相比误差较大；本次 distortion "
    "损失未启用，且 Terrace 仅使用 23 张图像，因此该结果更适合作为后续正则化与参数对照的基线。",
    PALE_BLUE,
)

doc.add_heading("1. 实验目标", level=1)
doc.add_paragraph(
    "验证 ETH3D Terrace 数据能否直接用于 2D Gaussian Splatting，完成环境验证、"
    "30,000 次迭代训练、测试视角渲染、网格提取，并同时评估新视角合成质量与几何重建质量。"
)
add_bullet(doc, "确认已整理的 ETH3D 数据无需重新运行 COLMAP。")
add_bullet(doc, "验证 2DGS CUDA 扩展和 RTX 4090 D 的训练稳定性。")
add_bullet(doc, "记录图像指标：PSNR、SSIM、LPIPS。")
add_bullet(doc, "补充几何指标：Accuracy、Completeness、Chamfer-L1、Precision、Recall、F-score 和法向一致性。")

doc.add_heading("2. 数据与环境", level=1)
add_table(
    doc,
    ["项目", "配置"],
    [
        ("数据集", "ETH3D Terrace"),
        ("图像", "23 张已去畸变 DSLR 图像，约 6200×4135"),
        ("相机与初始化", "ETH3D 提供的 COLMAP 模型与 10,676 个稀疏点"),
        ("几何真值", "scan1.ply、scan2.ply，按 scan_alignment.mlp 对齐"),
        ("GPU", "NVIDIA GeForce RTX 4090 D，24,564 MiB"),
        ("PyTorch / CUDA", "PyTorch 2.1.2+cu121 / CUDA 12.1"),
        ("关键依赖", "Open3D 0.18.0、NumPy 1.26.4、2DGS CUDA 扩展"),
        ("输出目录", "/root/autodl-tmp/output/2dgs_terrace_r2"),
    ],
    [1.55, 4.95],
)

doc.add_heading("3. 实验配置", level=1)
add_table(
    doc,
    ["参数", "取值", "说明"],
    [
        ("迭代次数", "30,000", "2DGS 默认完整训练周期"),
        ("图像分辨率", "-r 2", "输入图像宽高各缩小约 2 倍"),
        ("测试划分", "--eval", "启用训练/测试视角划分"),
        ("法向正则", "λ = 0.05", "第 7,001 次迭代后启用"),
        ("畸变正则", "未启用", "训练日志中 distort 始终为 0"),
        ("最终 Gaussian 数", "1,568,455", "densification 完成后的点数"),
        ("网格提取", "bounded + unbounded", "正式记录以 bounded 结果为主；unbounded 用于诊断"),
    ],
    [1.45, 1.35, 3.7],
)

doc.add_heading("4. 执行命令", level=1)
doc.add_heading("4.1 训练", level=2)
add_code(
    doc,
    """
source /root/miniconda3/etc/profile.d/conda.sh
conda activate 2dgs
cd /root/autodl-tmp/2d-gaussian-splatting

python train.py \
  -s /root/autodl-tmp/data/eth3d_terrace_3dgs \
  -m /root/autodl-tmp/output/2dgs_terrace_r2 \
  -r 2 \
  --eval
""",
)
doc.add_heading("4.2 渲染与图像指标", level=2)
add_code(
    doc,
    """
python render.py \
  -m /root/autodl-tmp/output/2dgs_terrace_r2 \
  --skip_train

python metrics.py \
  -m /root/autodl-tmp/output/2dgs_terrace_r2
""",
)
doc.add_heading("4.3 室外场景 unbounded 网格诊断", level=2)
add_code(
    doc,
    """
python render.py \
  -m /root/autodl-tmp/output/2dgs_terrace_r2 \
  --unbounded \
  --skip_train \
  --skip_test \
  --mesh_res 1024
""",
)

doc.add_heading("5. 训练过程", level=1)
doc.add_paragraph(
    "训练从 10,676 个 COLMAP 稀疏点初始化，densification 后稳定在约 156.8 万个 Gaussian。"
    "总训练时间约 1 小时 31 分钟，吞吐约 5.1–6.8 it/s。显存随 Gaussian 数增加而波动，"
    "观察到的峰值约 20.9 GB，未发生 CUDA OOM。"
)
add_table(
    doc,
    ["阶段", "迭代", "现象"],
    [
        ("初始化", "0–600", "Loss 从约 0.286 快速下降；法向项为 0"),
        ("densification", "600–7,000", "Gaussian 数由约 1 万增长至百万级"),
        ("法向约束启用", ">7,000", "normal 项约 0.004–0.020"),
        ("稳定优化", "15,000–30,000", "Gaussian 数稳定在 1,568,455；Loss 多在 0.025–0.045"),
        ("网格与评估", "30,000 后", "导出 bounded/unbounded 网格并计算图像与几何指标"),
    ],
    [1.55, 1.25, 3.7],
)

doc.add_heading("6. 图像重建结果", level=1)
add_table(
    doc,
    ["指标", "结果", "方向"],
    [
        ("PSNR", "19.4627 dB", "越高越好"),
        ("SSIM", "0.7648", "越高越好"),
        ("LPIPS", "0.3519", "越低越好"),
    ],
    [2.0, 2.2, 2.3],
)
doc.add_paragraph(
    "该结果表明测试视角具备可辨识的重建质量，但仍存在较明显的外观误差。"
    "可能因素包括图像数量较少、室外场景尺度大、曝光变化以及 r=2 的分辨率缩放。"
)

doc.add_heading("7. 几何评估方法", level=1)
doc.add_paragraph(
    "几何真值由 scan1.ply 与 scan2.ply 构成。评估前先应用 ETH3D 提供的 "
    "scan_alignment.mlp 中每个扫描对应的 4×4 变换矩阵。随后从重建网格均匀采样 "
    "1,000,000 个表面点，并从与重建包围盒重叠的 GT 区域采样 1,000,000 个点，"
    "计算双向最近邻距离。法向一致性使用每个方向 300,000 个匹配点，取法向绝对余弦。"
)
add_note(
    doc,
    "评估口径",
    "这是为当前实验实现的近似 ETH3D 几何评估，不是 ETH3D 官方排行榜脚本。"
    "Accuracy 表示重建到 GT 的平均距离，Completeness 表示 GT 到重建的平均距离，"
    "Chamfer-L1 为两者均值。GT 被裁剪到重建空间支持范围，因此结果适合方法内对照，"
    "不应直接与不同裁剪规则的论文数字横向比较。",
)

doc.add_heading("8. 几何结果", level=1)
doc.add_heading("8.1 bounded 网格", level=2)
add_table(
    doc,
    ["指标", "结果"],
    [
        ("Accuracy", "373.7 mm"),
        ("Completeness", "370.9 mm"),
        ("Chamfer-L1", "372.3 mm"),
        ("法向一致性", "0.8135"),
    ],
    [3.2, 3.3],
)
add_table(
    doc,
    ["距离阈值", "Precision", "Recall", "F-score"],
    [
        ("1 mm", "0.0003", "0.0002", "0.0003"),
        ("2 mm", "0.0019", "0.0019", "0.0019"),
        ("5 mm", "0.0213", "0.0189", "0.0200"),
        ("10 mm", "0.0873", "0.0691", "0.0772"),
        ("20 mm", "0.2101", "0.1446", "0.1713"),
        ("50 mm", "0.3578", "0.2396", "0.2870"),
        ("100 mm", "0.4512", "0.3220", "0.3758"),
    ],
    [1.6, 1.65, 1.6, 1.65],
)

doc.add_heading("8.2 unbounded 网格诊断", level=2)
add_table(
    doc,
    ["指标", "结果"],
    [
        ("Accuracy", "1,975.2 mm"),
        ("Completeness", "450.8 mm"),
        ("Chamfer-L1", "1,213.0 mm"),
        ("法向一致性", "0.6454"),
        ("10 mm F-score", "0.0033"),
    ],
    [3.2, 3.3],
)
doc.add_paragraph(
    "虽然 Terrace 属于室外非物体中心场景，但本次 unbounded 网格提取结果比 bounded 更差。"
    "因此本报告将 bounded 网格作为当前基线结果，unbounded 仅作为诊断记录。"
)

doc.add_heading("9. 结果分析", level=1)
doc.add_heading("9.1 有效结论", level=2)
add_bullet(doc, "数据目录可被 2DGS 直接读取，23 个相机和 COLMAP 稀疏模型均正常。")
add_bullet(doc, "训练稳定完成 30k，无显存溢出，法向正则在 7k 后按代码默认逻辑生效。")
add_bullet(doc, "图像指标可作为后续 SuGaR、GOF 和不同 2DGS 配置的共同基线。")
add_bullet(doc, "scan_alignment.mlp 必须应用；直接合并 scan1/scan2 会得到无效的几何距离。")

doc.add_heading("9.2 几何质量偏低的可能原因", level=2)
add_bullet(doc, "本次 distortion 项未启用，日志中 distort 全程为 0，可能削弱表面几何约束。")
add_bullet(doc, "Terrace 场景尺度大，但仅使用 23 张 DSLR 图像，可见区域与激光扫描覆盖范围差异明显。")
add_bullet(doc, "网格提取方法对室外场景敏感；bounded 与 unbounded 均存在较多离群表面。")
add_bullet(doc, "当前几何评估采用包围盒支持裁剪，仍可能包含相机可见性不足的 GT 区域。")
add_bullet(doc, "本次只做了全局最近邻评估，尚未按官方 ETH3D visibility mask 或观测射线进行裁剪。")

doc.add_heading("10. 后续实验建议", level=1)
for text in [
    "保留本次结果作为“法向开启、distortion 关闭”的 baseline。",
    "按 2DGS 官方推荐权重开启 distortion 正则，保持相同 r=2、30k 和数据划分，进行严格对照。",
    "保存并比较 bounded/unbounded 网格，同时增加连通域、深度截断和离群面过滤实验。",
    "基于相机可见性构建 GT evaluation mask，再计算更公平的 Accuracy、Completeness 和 F-score。",
    "后续 SuGaR 与 GOF 使用同一批图像、相机、测试划分和几何评估脚本。",
    "记录每次实验的峰值显存、训练时间、Gaussian 数量和网格顶点/三角形数量。",
]:
    add_bullet(doc, text)

doc.add_heading("11. 产物清单", level=1)
add_table(
    doc,
    ["产物", "服务器路径"],
    [
        ("训练模型", "/root/autodl-tmp/output/2dgs_terrace_r2/point_cloud/iteration_30000/"),
        ("bounded 网格", "/root/autodl-tmp/output/2dgs_terrace_r2/train/ours_30000/fuse_post.ply"),
        ("unbounded 网格", "/root/autodl-tmp/output/2dgs_terrace_r2/train/ours_30000/fuse_unbounded_post.ply"),
        ("图像指标", "/root/autodl-tmp/output/2dgs_terrace_r2/results.json"),
        ("正式几何指标", "/root/autodl-tmp/output/2dgs_terrace_r2/geometry_metrics_bounded.json"),
        ("训练日志", "/root/autodl-tmp/logs/2dgs_terrace_r2.log"),
    ],
    [1.55, 4.95],
)

doc.add_heading("附录：复现实验检查项", level=1)
for text in [
    "激活环境：conda activate 2dgs。",
    "确认 GPU：torch.cuda.is_available() 为 True，设备为 RTX 4090 D。",
    "确认数据：images 为 23 张，sparse/0 中包含 cameras、images、points3D。",
    "训练参数保持 -r 2、--eval、30k。",
    "几何 GT 必须先应用 scan_alignment.mlp。",
    "报告图像指标与几何指标时分别说明评估口径，不混为单一质量结论。",
]:
    add_bullet(doc, text)

props = doc.core_properties
props.title = "2D Gaussian Splatting ETH3D Terrace 实验报告"
props.subject = "2DGS 训练、渲染与几何评估"
props.author = "Codex"
props.keywords = "2DGS, ETH3D, Terrace, Gaussian Splatting, geometry evaluation"

doc.save(OUT)
print(OUT)
