from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "figures" / "visual_patent"
EXPORT = ROOT / "outputs" / "figures" / "paperbanana" / "exports"
OUT.mkdir(parents=True, exist_ok=True)
EXPORT.mkdir(parents=True, exist_ok=True)

FONT_PATHS = [
    Path(r"C:\Windows\Fonts\msyh.ttc"),
    Path(r"C:\Windows\Fonts\simhei.ttf"),
    Path(r"C:\Windows\Fonts\simsun.ttc"),
]
FONT_PATH = next((p for p in FONT_PATHS if p.exists()), None)
if FONT_PATH is None:
    raise RuntimeError("Chinese font not found")


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    bold_font = Path(r"C:\Windows\Fonts\msyhbd.ttc")
    if bold and bold_font.exists():
        return ImageFont.truetype(str(bold_font), size)
    return ImageFont.truetype(str(FONT_PATH), size)


F_TITLE = font(42, True)
F_SECTION = font(30, True)
F_LABEL = font(23, True)
F_TEXT = font(21)
F_SMALL = font(18)
F_TINY = font(16)

INK = (32, 35, 38)
LINE = (75, 82, 88)
LIGHT = (248, 249, 250)
PANEL = (252, 252, 252)
BLUE = (223, 237, 249)
GREEN = (227, 243, 230)
YELLOW = (255, 247, 222)
RED = (255, 235, 232)
GRAY = (236, 238, 240)
WHITE = (255, 255, 255)


def text_size(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> tuple[int, int]:
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def center_text(draw: ImageDraw.ImageDraw, xy: tuple[int, int, int, int], text: str, fnt, fill=INK):
    x1, y1, x2, y2 = xy
    lines = text.split("\n")
    heights = [text_size(draw, line, fnt)[1] for line in lines]
    total = sum(heights) + (len(lines) - 1) * 8
    y = y1 + (y2 - y1 - total) / 2
    for line, h in zip(lines, heights):
        w, _ = text_size(draw, line, fnt)
        draw.text((x1 + (x2 - x1 - w) / 2, y), line, font=fnt, fill=fill)
        y += h + 8


def round_box(draw, xy, label="", fill=WHITE, outline=LINE, width=2, r=16, fnt=None):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)
    if label:
        center_text(draw, xy, label, fnt or F_LABEL)


def arrow(draw, p1, p2, label=None, color=LINE, width=4):
    import math

    x1, y1 = p1
    x2, y2 = p2
    draw.line((x1, y1, x2, y2), fill=color, width=width)
    ang = math.atan2(y2 - y1, x2 - x1)
    s = 16
    pts = [
        (x2, y2),
        (x2 - s * math.cos(ang - math.pi / 6), y2 - s * math.sin(ang - math.pi / 6)),
        (x2 - s * math.cos(ang + math.pi / 6), y2 - s * math.sin(ang + math.pi / 6)),
    ]
    draw.polygon(pts, fill=color)
    if label:
        w, h = text_size(draw, label, F_SMALL)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        draw.rectangle((mx - w / 2 - 5, my - h / 2 - 4, mx + w / 2 + 5, my + h / 2 + 4), fill=WHITE)
        draw.text((mx - w / 2, my - h / 2), label, font=F_SMALL, fill=INK)


def draw_file(draw, x, y, label="STEP"):
    draw.rectangle((x, y + 12, x + 72, y + 92), outline=LINE, fill=WHITE, width=2)
    draw.polygon([(x + 52, y + 12), (x + 72, y + 32), (x + 52, y + 32)], outline=LINE, fill=GRAY)
    center_text(draw, (x, y + 95, x + 72, y + 125), label, F_SMALL)


def draw_part(draw, x, y, scale=1.0):
    pts = [(x, y + 35), (x + 70 * scale, y), (x + 150 * scale, y + 20), (x + 120 * scale, y + 90), (x + 30 * scale, y + 105)]
    draw.polygon(pts, outline=LINE, fill=WHITE)
    for hx, hy in [(x + 40 * scale, y + 45), (x + 105 * scale, y + 38), (x + 83 * scale, y + 72)]:
        draw.ellipse((hx - 12, hy - 12, hx + 12, hy + 12), outline=LINE, width=2)
    draw.rounded_rectangle((x + 52 * scale, y + 78, x + 120 * scale, y + 96), radius=8, outline=LINE, width=2)


def draw_graph(draw, cx, cy, nodes, edges, highlight=None):
    coords = []
    for dx, dy, label, color in nodes:
        coords.append((cx + dx, cy + dy, label, color))
    for a, b in edges:
        x1, y1, _, _ = coords[a]
        x2, y2, _, _ = coords[b]
        draw.line((x1, y1, x2, y2), fill=(145, 150, 154), width=3)
    for i, (x, y, label, color) in enumerate(coords):
        r = 23 if highlight is None or i not in highlight else 29
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color, outline=LINE, width=2)
        if label:
            w, h = text_size(draw, label, F_TINY)
            draw.text((x - w / 2, y - h / 2), label, font=F_TINY, fill=INK)


def draw_transformer(draw, x, y, title):
    round_box(draw, (x, y, x + 360, y + 260), fill=WHITE, outline=LINE)
    center_text(draw, (x, y + 10, x + 360, y + 42), title, F_LABEL)
    for i in range(4):
        yy = y + 62 + i * 48
        round_box(draw, (x + 70, yy, x + 290, yy + 34), "注意力+前馈", fill=GRAY, fnt=F_SMALL, r=10)
        if i < 3:
            arrow(draw, (x + 180, yy + 34), (x + 180, yy + 48), width=2)
    draw.text((x + 118, y + 236), "Transformer编码器", font=F_SMALL, fill=INK)


def draw_tokens(draw, x, y, labels):
    for i, lab in enumerate(labels):
        round_box(draw, (x + i * 62, y, x + i * 62 + 48, y + 38), lab, fill=WHITE, fnt=F_TINY, r=8)


def draw_cylinder(draw, x, y, w, h, label):
    draw.ellipse((x, y, x + w, y + 42), outline=LINE, fill=WHITE, width=2)
    draw.rectangle((x, y + 21, x + w, y + h - 21), outline=LINE, fill=WHITE, width=2)
    draw.ellipse((x, y + h - 42, x + w, y + h), outline=LINE, fill=WHITE, width=2)
    center_text(draw, (x + 10, y + 40, x + w - 10, y + h - 20), label, F_LABEL)


def fig1():
    img = Image.new("RGB", (2200, 1080), WHITE)
    d = ImageDraw.Draw(img)
    center_text(d, (0, 20, 2200, 80), "图1 离线训练建库示意图", F_TITLE)
    d.rounded_rectangle((45, 95, 2155, 1015), radius=28, outline=(140, 140, 140), width=2, fill=PANEL)

    # Input examples
    center_text(d, (80, 120, 360, 155), "STEP模型库", F_SECTION)
    for i in range(3):
        draw_file(d, 100 + i * 88, 180, "STEP")
    draw_part(d, 105, 360, 0.9)
    center_text(d, (80, 515, 360, 555), "零件示例", F_LABEL)
    arrow(d, (370, 360), (500, 360), "解析")

    # Feature extraction
    center_text(d, (520, 120, 900, 155), "几何/制造特征", F_SECTION)
    draw_graph(
        d,
        710,
        330,
        [(-100, -55, "面", BLUE), (0, -80, "孔", GREEN), (95, -35, "槽", GREEN), (-70, 55, "基", YELLOW), (55, 65, "接", YELLOW)],
        [(0, 1), (1, 2), (0, 3), (3, 4), (2, 4), (1, 4)],
    )
    center_text(d, (520, 500, 900, 560), "构成制造语义图\n并抽取局部子图", F_LABEL)
    arrow(d, (910, 360), (1020, 360))

    # Network architecture
    center_text(d, (1000, 120, 1530, 155), "多分支编码网络", F_SECTION)
    draw_tokens(d, 1015, 215, ["孔", "槽", "基", "接", "尺"])
    arrow(d, (1160, 255), (1160, 295))
    draw_transformer(d, 980, 295, "图token分支")
    round_box(d, (1385, 220, 1510, 295), "CAD\n数值", fill=WHITE)
    round_box(d, (1385, 335, 1510, 410), "文本\n描述", fill=WHITE)
    round_box(d, (1385, 450, 1510, 525), "预览\n图像", fill=WHITE)
    for yy in [258, 372, 488]:
        arrow(d, (1510, yy), (1590, 430), width=3)
    arrow(d, (1340, 430), (1590, 430), width=3)
    round_box(d, (1590, 360, 1775, 500), "统一嵌入\n向量", fill=GRAY)

    # Training objectives as visual mini panels, not text-heavy boxes
    center_text(d, (680, 635, 1700, 670), "训练约束", F_SECTION)
    round_box(d, (430, 705, 720, 910), fill=WHITE)
    center_text(d, (430, 715, 720, 750), "跨模态对比", F_LABEL)
    draw_file(d, 462, 790, "CAD")
    d.text((575, 810), "+", font=F_LABEL, fill=INK)
    d.rectangle((625, 790, 680, 845), outline=LINE, width=2)
    d.line((450, 875, 695, 875), fill=LINE, width=2)

    round_box(d, (770, 705, 1100, 910), fill=WHITE)
    center_text(d, (770, 715, 1100, 750), "hard negative margin", F_LABEL)
    d.line((820, 850, 1065, 850), fill=LINE, width=2)
    d.ellipse((845, 810, 885, 850), fill=BLUE, outline=LINE)
    d.rectangle((950, 805, 990, 845), fill=GREEN, outline=LINE)
    d.polygon([(1040, 805), (1070, 845), (1010, 845)], fill=RED, outline=LINE)
    d.text((842, 875), "外形近，语义差异大→拉开", font=F_SMALL, fill=INK)

    round_box(d, (1150, 705, 1450, 910), fill=WHITE)
    center_text(d, (1150, 715, 1450, 750), "弱监督", F_LABEL)
    draw_graph(d, 1300, 825, [(-60, -30, "", BLUE), (0, -50, "", GREEN), (58, -20, "", GREEN), (-20, 45, "", YELLOW)], [(0, 1), (1, 2), (1, 3), (0, 3)])
    d.text((1238, 875), "规则标签→网络权重", font=F_SMALL, fill=INK)

    round_box(d, (1500, 705, 1845, 910), fill=WHITE)
    center_text(d, (1500, 715, 1845, 750), "token掩码重构", F_LABEL)
    draw_tokens(d, 1535, 805, ["孔", "?", "基", "?", "尺"])
    arrow(d, (1660, 850), (1660, 875), width=2)
    draw_tokens(d, 1535, 880, ["孔", "槽", "基", "接", "尺"])

    # Index output
    arrow(d, (1775, 430), (1930, 430), "写入")
    draw_cylinder(d, 1900, 290, 210, 270, "检索索引库\n向量索引\n语义图索引\n局部子图索引")
    img.save(OUT / "fig1_offline_training_index.png")
    img.save(EXPORT / "fig1_offline_training_index_cn_patent.png")


def draw_sketch(draw, x, y):
    draw.rectangle((x, y, x + 155, y + 105), outline=LINE, width=3)
    draw.rounded_rectangle((x + 45, y + 42, x + 115, y + 62), radius=9, outline=LINE, width=3)
    for hx, hy in [(x + 28, y + 26), (x + 128, y + 26), (x + 28, y + 80), (x + 128, y + 80)]:
        draw.ellipse((hx - 10, hy - 10, hx + 10, hy + 10), outline=LINE, width=3)


def fig2():
    img = Image.new("RGB", (2200, 1120), WHITE)
    d = ImageDraw.Draw(img)
    center_text(d, (0, 20, 2200, 80), "图2 在线检索与制造语义重排序示意图", F_TITLE)
    d.rounded_rectangle((45, 95, 2155, 1045), radius=28, outline=(140, 140, 140), width=2, fill=PANEL)

    # Query examples
    center_text(d, (70, 120, 430, 155), "查询示例", F_SECTION)
    round_box(d, (75, 205, 425, 300), "“带长槽和四个安装孔的板件”", fill=WHITE, fnt=F_LABEL)
    draw_sketch(d, 120, 355)
    draw_file(d, 275, 350, "CAD")
    center_text(d, (80, 505, 430, 545), "文字 + 草图 + CAD均可输入", F_SMALL)
    arrow(d, (455, 365), (575, 365), "编码")

    # Query encoder
    center_text(d, (585, 120, 940, 155), "查询编码", F_SECTION)
    round_box(d, (590, 220, 900, 320), "查询嵌入向量", fill=GRAY)
    draw_tokens(d, 600, 390, ["槽", "孔", "板", "接口"])
    round_box(d, (590, 455, 900, 545), "查询制造语义图", fill=GRAY)
    arrow(d, (915, 280), (1060, 280), "向量召回")
    arrow(d, (915, 500), (1060, 500), "语义约束")

    # Index and recall
    draw_cylinder(d, 1035, 175, 230, 270, "索引库\n向量索引\n语义图索引\n局部子图")
    round_box(d, (1045, 505, 1280, 640), "Top-K候选\n候选A  候选B\n候选C  候选D", fill=WHITE)
    arrow(d, (1160, 445), (1160, 505), "读取候选")

    # Semantic attention with visual weights
    center_text(d, (1320, 120, 1700, 155), "查询条件化注意力", F_SECTION)
    round_box(d, (1320, 220, 1700, 565), fill=WHITE)
    draw_graph(
        d,
        1510,
        385,
        [(-95, -55, "孔", GREEN), (0, -72, "槽", GREEN), (92, -35, "基", YELLOW), (-55, 65, "接", YELLOW), (70, 70, "面", BLUE)],
        [(0, 1), (1, 2), (1, 3), (2, 4), (3, 4), (0, 3)],
        highlight={0, 1},
    )
    d.text((1375, 535), "查询“长槽/安装孔”→提高孔、槽权重", font=F_SMALL, fill=INK)

    # Local matching
    center_text(d, (1320, 655, 1700, 690), "局部制造子图匹配", F_SECTION)
    round_box(d, (1320, 725, 1700, 1035), fill=WHITE)
    draw_graph(d, 1425, 855, [(-45, -35, "孔", GREEN), (45, -35, "孔", GREEN), (0, 45, "基", YELLOW)], [(0, 1), (0, 2), (1, 2)])
    arrow(d, (1485, 855), (1535, 855), width=3)
    draw_graph(d, 1610, 855, [(-45, -35, "孔", GREEN), (45, -35, "孔", GREEN), (0, 45, "基", YELLOW)], [(0, 1), (0, 2), (1, 2)])
    d.text((1388, 980), "查询孔组接口", font=F_SMALL, fill=INK)
    d.text((1565, 980), "候选局部结构", font=F_SMALL, fill=INK)

    # Rerank and output
    round_box(d, (1815, 350, 2105, 650), fill=WHITE)
    center_text(d, (1815, 370, 2105, 420), "综合评分", F_SECTION)
    bars = [("向量", 0.78), ("语义", 0.88), ("子图", 0.92), ("尺寸", 0.73)]
    for i, (lab, val) in enumerate(bars):
        y = 445 + i * 43
        d.text((1855, y), lab, font=F_SMALL, fill=INK)
        d.rectangle((1915, y + 4, 2060, y + 24), outline=LINE, width=1)
        d.rectangle((1915, y + 4, 1915 + int(145 * val), y + 24), fill=GRAY)
    arrow(d, (1700, 420), (1815, 470), "语义得分")
    arrow(d, (1700, 880), (1815, 560), "子图得分")

    round_box(d, (1815, 760, 2105, 990), fill=WHITE)
    center_text(d, (1815, 775, 2105, 825), "检索结果", F_SECTION)
    for i in range(3):
        y = 850 + i * 55
        d.rectangle((1845, y - 16, 1888, y + 18), outline=LINE, width=2)
        d.ellipse((1854, y - 8, 1866, y + 4), outline=LINE, width=2)
        d.rounded_rectangle((1868, y - 4, 1884, y + 4), radius=3, outline=LINE, width=2)
        d.text((1905, y - 12), f"候选{i+1}  STEP路径  命中特征", font=F_SMALL, fill=INK)
    arrow(d, (1960, 650), (1960, 760), "排序")

    # Flow from candidates to scoring
    arrow(d, (1280, 570), (1320, 855), "候选语义图")
    arrow(d, (1280, 570), (1320, 385), "候选特征")

    img.save(OUT / "fig2_online_retrieval_rerank.png")
    img.save(EXPORT / "fig2_online_retrieval_rerank_cn_patent.png")


fig1()
fig2()
print(OUT)
print(EXPORT)
