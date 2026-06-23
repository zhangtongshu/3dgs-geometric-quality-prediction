from pathlib import Path

from docx import Document
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(r"F:\gs")
OUT = ROOT / "SuGaR_ETH3D_Terrace_实验报告.docx"

BLUE = RGBColor(46, 116, 181)
DARK_BLUE = RGBColor(31, 77, 120)
INK = RGBColor(25, 38, 55)
MUTED = RGBColor(90, 100, 110)
LIGHT_BLUE = "E8EEF5"
LIGHT_GRAY = "F5F6F8"
PALE_GOLD = "FFF4CE"


def set_font(run, size=None, bold=False, color=None, name="Microsoft YaHei"):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    if size:
        run.font.size = Pt(size)
    run.font.bold = bold
    if color:
        run.font.color.rgb = color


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


def add_table(doc, headers, rows, widths=None):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    if widths:
        set_table_widths(table, widths)
    for idx, text in enumerate(headers):
        cell = table.rows[0].cells[idx]
        set_cell_shading(cell, LIGHT_BLUE)
        set_cell_margins(cell)
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        set_font(p.add_run(str(text)), 9.5, bold=True, color=DARK_BLUE)
    for row_data in rows:
        row = table.add_row()
        for idx, text in enumerate(row_data):
            cell = row.cells[idx]
            set_cell_margins(cell)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
            set_font(p.add_run(str(text)), 9)
    doc.add_paragraph()
    return table


def add_code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.right_indent = Inches(0.2)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(7)
    for line in text.strip().splitlines():
        run = p.add_run(line + "\n")
        set_font(run, 8.2, name="Consolas")
    return p


def add_note(doc, title, text):
    table = doc.add_table(rows=1, cols=1)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    set_cell_shading(cell, PALE_GOLD)
    set_cell_margins(cell, top=140, bottom=140, start=180, end=180)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    set_font(p.add_run(f"{title}："), 10, bold=True, color=DARK_BLUE)
    set_font(p.add_run(text), 10)
    doc.add_paragraph()


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.75)
section.bottom_margin = Inches(0.75)
section.left_margin = Inches(0.85)
section.right_margin = Inches(0.85)

styles = doc.styles
normal = styles["Normal"]
normal.font.name = "Microsoft YaHei"
normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Microsoft YaHei")
normal.font.size = Pt(10.5)
normal.font.color.rgb = INK
normal.paragraph_format.line_spacing = 1.15
normal.paragraph_format.space_after = Pt(6)

for name, size, color, before, after in [
    ("Title", 22, INK, 0, 8),
    ("Subtitle", 11, MUTED, 0, 14),
    ("Heading 1", 15, BLUE, 13, 6),
    ("Heading 2", 12.5, DARK_BLUE, 9, 5),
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

header = section.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
set_font(header.add_run("SuGaR 实验报告 | ETH3D Terrace"), 8.5, color=MUTED)

footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
footer._p.append(field)

title = doc.add_paragraph(style="Title")
title.add_run("SuGaR ETH3D Terrace 实验报告")
subtitle = doc.add_paragraph(style="Subtitle")
subtitle.add_run("官方重建流程、ETH3D 几何评测与 SuGaR 渲染指标汇总")

add_table(
    doc,
    ["项目", "内容"],
    [
        ["实验日期", "2026-06-16"],
        ["实验场景", "ETH3D Terrace，outdoor，23 张 DSLR 图像"],
        ["实验目标", "完成 SuGaR 高精度重建，并按官方工具评估几何与渲染质量"],
        ["SuGaR commit", "7c10c4a"],
        ["ETH3D eval commit", "0daa4f4"],
    ],
    [1.8, 4.8],
)

doc.add_heading("1. 实验概述", level=1)
doc.add_paragraph(
    "本实验使用 ETH3D Terrace 场景评估 SuGaR 在室外高分辨率数据上的重建质量。"
    "实验包含三部分：SuGaR 官方流程重建、ETH3D 官方几何评测，以及 SuGaR 官方渲染指标评测。"
)

doc.add_heading("2. 数据集与目录", level=1)
doc.add_paragraph(
    "训练输入使用官方 undistorted DSLR 图像和 COLMAP sparse 标定；评测使用官方 scan evaluation、"
    "occlusion 和 depth 数据。数据校验通过：23 张图像，NVS train/test 为 20/3，"
    "GT depth maps 为 23，occlusion masks 为 26。"
)
add_table(
    doc,
    ["用途", "服务器路径"],
    [
        ["训练数据", "/root/autodl-tmp/eth3d/eth3d_terrace_sugar_uniform"],
        ["原始整理数据", "/root/autodl-tmp/eth3d/eth3d_terrace_sugar"],
        ["几何评测 GT", "/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/geometry"],
        ["遮挡数据", "/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/occlusion"],
        ["深度 GT", "/root/autodl-tmp/eth3d/eth3d_terrace_sugar/evaluation/depth"],
    ],
    [1.7, 4.9],
)

doc.add_heading("3. 实验环境", level=1)
add_table(
    doc,
    ["项目", "内容"],
    [
        ["SuGaR 仓库", "https://github.com/Anttwo/SuGaR.git"],
        ["SuGaR commit", "7c10c4a"],
        ["ETH3D 官方评测工具", "https://github.com/ETH3D/multi-view-evaluation.git"],
        ["ETH3D eval commit", "0daa4f4"],
        ["Python 环境", "/root/autodl-tmp/conda-envs/sugar/bin/python"],
        ["TensorBoard 日志目录", "/root/autodl-tmp/SuGaR/output"],
    ],
    [1.8, 4.8],
)
add_note(
    doc,
    "编译说明",
    "ETH3D 官方评测工具原始 CMake 文件使用 -std=c++11，服务器 PCL 1.12 要求 C++14 以上。"
    "本实验仅将编译标准改为 C++14，未修改评测算法。"
)

doc.add_heading("4. SuGaR 重建配置", level=1)
add_table(
    doc,
    ["参数", "值"],
    [
        ["vanilla 3DGS iteration", "7000"],
        ["coarse SuGaR regularization", "density"],
        ["estimation factor", "0.2"],
        ["normal factor", "0.2"],
        ["surface level", "0.3"],
        ["mesh decimation target", "1,000,000"],
        ["refined SuGaR iterations", "15,000"],
        ["normal consistency", "0.1"],
        ["gaussians per face", "1"],
        ["final refined loss", "约 0.06639"],
    ],
    [2.3, 4.3],
)

doc.add_heading("5. ETH3D 官方几何评测", level=1)
doc.add_paragraph(
    "ETH3D 官方 multi-view-evaluation 工具要求输入 reconstruction point cloud PLY。"
    "因此，本实验从最终 SuGaR textured mesh 的 OBJ 表面均匀采样 1,000,000 个点，"
    "写成 PCL 兼容的 float x/y/z binary PLY，再交给官方评测程序。"
)
add_table(
    doc,
    ["tolerance", "completeness", "accuracy", "F1-score"],
    [
        ["0.01 m", "0.0239", "0.0646", "0.0349"],
        ["0.02 m", "0.1367", "0.1214", "0.1286"],
        ["0.05 m", "0.4152", "0.2522", "0.3138"],
        ["0.10 m", "0.6105", "0.3932", "0.4784"],
        ["0.20 m", "0.7748", "0.5653", "0.6537"],
        ["0.50 m", "0.8783", "0.7912", "0.8325"],
    ],
    [1.6, 1.6, 1.6, 1.6],
)
add_code(
    doc,
    """
Result log:
/root/autodl-tmp/eth3d/results/official_sugar_terrace_mesh_1m_xyzfloat/official_eval.log
Input point cloud:
/root/autodl-tmp/eth3d/eval_inputs/sugar_terrace_mesh_sampled_1000000_xyzfloat.ply
""",
)

doc.add_heading("6. SuGaR 官方渲染评测", level=1)
doc.add_paragraph(
    "SuGaR 官方 metrics.py 会同时加载 vanilla 3DGS 的 7k 和 30k checkpoint。"
    "原 SuGaR pipeline 已生成 7k checkpoint；为严格运行官方脚本，本实验额外补训 vanilla 3DGS 到 30k，"
    "仅用于官方渲染指标评价。"
)
add_table(
    doc,
    ["model", "SSIM", "PSNR", "LPIPS"],
    [
        ["3DGS 7k", "0.8904", "31.5984", "0.2355"],
        ["3DGS 30k", "0.9267", "34.3857", "0.1675"],
        ["SuGaR refined 15k", "0.7451", "20.8777", "0.3012"],
    ],
    [2.1, 1.4, 1.4, 1.4],
)
add_code(
    doc,
    """
Result JSON:
/root/autodl-tmp/SuGaR/output/metrics/results_density02_normal02.json
Scene config:
/root/autodl-tmp/SuGaR/output/metrics/terrace_uniform_scene_config.json
""",
)

doc.add_heading("7. 结果分析", level=1)
doc.add_paragraph(
    "几何评测中，随着 tolerance 从 0.01 m 增大到 0.50 m，F1-score 从 0.0349 提升到 0.8325，"
    "说明重建整体结构在较宽容差下能够覆盖较多 GT 表面，但在厘米级精度下仍存在明显偏差。"
)
doc.add_paragraph(
    "渲染指标中，vanilla 3DGS 30k 的 SSIM、PSNR 和 LPIPS 均优于 7k，符合训练迭代增加带来的渲染质量提升。"
    "SuGaR refined 15k 的渲染指标低于 3DGS，说明本次配置下 SuGaR 更偏向表面/网格提取，"
    "最终 surface-bound Gaussian 渲染在该室外场景上的测试视角图像质量较弱。"
)
doc.add_paragraph(
    "需要注意的是，ETH3D 官方几何评测输入为 point cloud，因此本报告中的 SuGaR 几何结果是从最终 mesh 表面采样 "
    "1M 点后得到的官方评测结果。该过程没有修改 SuGaR mesh 本身。"
)

doc.add_heading("8. 结论与后续方向", level=1)
doc.add_paragraph(
    "本次实验完成了 ETH3D Terrace 场景上的 SuGaR 高精度重建与官方评价。重建流程成功生成 textured mesh、"
    "refined PLY 和 TensorBoard 日志；评测部分完成 ETH3D 官方几何指标和 SuGaR 官方渲染指标。"
)
doc.add_paragraph(
    "后续可以尝试 DN-Consistency regularization、不同 surface level、更多 mesh 采样点、UV texture rendering 评测，"
    "以及与 2DGS 或 vanilla 3DGS 做统一表格对比。"
)

doc.save(OUT)
print(OUT)
