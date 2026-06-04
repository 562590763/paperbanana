from __future__ import annotations

import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs" / "figures" / "patent_line"
EXPORT = ROOT / "outputs" / "figures" / "paperbanana" / "exports"
OUT.mkdir(parents=True, exist_ok=True)
EXPORT.mkdir(parents=True, exist_ok=True)


COMMON = r'''
graph [
  charset="UTF-8",
  bgcolor="white",
  fontname="Microsoft YaHei",
  fontsize=20,
  labelloc="t",
  labeljust="c",
  nodesep=0.55,
  ranksep=0.7,
  splines=ortho,
  pad=0.25
];
node [
  shape=box,
  style="rounded,filled",
  fillcolor="#f7f7f7",
  color="#333333",
  penwidth=1.5,
  fontname="Microsoft YaHei",
  fontsize=15,
  margin="0.10,0.08"
];
edge [
  color="#333333",
  penwidth=1.4,
  arrowsize=0.8,
  fontname="Microsoft YaHei",
  fontsize=12
];
'''


FIG1 = r'''
digraph G {
label="图1 CAD检索系统总体框架图";
rankdir=LR;
''' + COMMON + r'''

subgraph cluster_offline {
  label="离线建库与训练链路";
  color="#777777";
  style="rounded,dashed";
  fillcolor="#ffffff";

  step [label="STEP模型输入\nSTEP/B-rep文件\n模型标识、路径、元数据\n预览图或可渲染模型"];
  parse [label="几何与制造特征解析\n尺寸代理、曲面/曲线统计\n孔、槽、倒角、阵列\n基准面、装配接口候选"];
  semgraph [label="制造语义图构建\n几何节点、制造特征节点\n组成/邻接/孔组/接口关系边\n局部制造子图摘要"];
  train [label="编码器训练\nCAD数值分支、图token分支\n文本/图像分支对齐\n语义差异margin、弱监督\n图token掩码重构"];
  index [label="索引库\n向量索引\n制造语义图索引\n局部子图摘要\nSTEP路径和预览图"];

  step -> parse -> semgraph -> train -> index;
  semgraph -> index [label="图结构入库"];
}

subgraph cluster_online {
  label="在线查询与重排序链路";
  color="#777777";
  style="rounded,dashed";
  fillcolor="#ffffff";

  query [label="查询输入\n自然语言文本\n草图或渲染图\n已有CAD模型"];
  qrepr [label="查询表示生成\n文本/图像查询嵌入\n或查询制造语义图\n提取查询关键词与约束"];
  recall [label="候选召回\n基于向量索引取Top-K候选\n读取候选制造语义图"];
  rerank [label="制造语义重排序\n查询条件化注意力\n局部制造子图匹配\n尺寸相似度与约束一致性"];
  output [label="结果输出\nTop-K候选CAD\nSTEP路径、预览图\n命中特征与解释信息"];

  query -> qrepr -> recall -> rerank -> output;
}

attn [label="查询条件化制造语义注意力\n孔、槽、接口、基准面\n按查询动态加权", fillcolor="#eeeeee"];
index -> recall [label="候选向量+候选语义图"];
attn -> rerank [label="语义权重"];
output -> index [label="用户复核与检索闭环", style=dashed];
}
'''


FIG2 = r'''
digraph G {
label="图2 制造语义图与训练目标示意图";
rankdir=LR;
''' + COMMON + r'''

subgraph cluster_graph {
  label="制造语义图";
  color="#777777";
  style="rounded,dashed";

  geom [label="几何节点\n平面、圆柱面\n尺寸代理"];
  feat [label="制造特征节点\n孔、槽、倒角、阵列"];
  rel [label="关系边\n组成关系\n拓扑邻接关系\n孔组关系\n接口语义关系"];
  local [label="局部制造子图\n孔组、槽、基准面\n装配接口、自由曲面区域"];

  geom -> feat [label="组成"];
  feat -> rel [label="建立关系"];
  rel -> local [label="抽取可复用结构"];
}

weak [label="规则语义弱监督\n由制造语义图自动生成多标签\n网络学习制造语义权重"];
hard [label="制造语义差异自适应\nhard negative margin\n外形相似但制造语义差异大的负样本\n获得更大margin"];
mask [label="制造语义图token掩码重构\n随机遮蔽图token\n由上下文预测节点或关系"];
attn [label="查询条件化制造语义注意力\n根据查询词或查询图\n动态提高孔、槽、接口或基准面权重"];
match [label="局部制造子图匹配评分\n查询子图与候选子图\n进行节点、边和属性匹配"];
score [label="综合评分输出\n全局向量相似度\n制造语义图匹配度\n局部子图匹配\n尺寸相似度与约束一致性"];

local -> weak [label="生成弱标签"];
local -> hard [label="计算语义差异"];
local -> mask [label="遮蔽与重构"];
local -> attn [label="提供语义目标"];
local -> match [label="抽取查询/候选子图"];
hard -> score [label="拉开混淆样本"];
attn -> score [label="语义目标得分"];
match -> score [label="局部可复用得分"];
weak -> score [style=dashed, label="语义权重"];
mask -> score [style=dashed, label="图上下文表征"];
}
'''


def render(name: str, dot: str) -> None:
    dot_path = OUT / f"{name}.dot"
    svg_path = OUT / f"{name}.svg"
    png_path = OUT / f"{name}.png"
    dot_path.write_text(dot, encoding="utf-8")
    for fmt, path in [("svg", svg_path), ("png", png_path)]:
        cmd = ["dot", f"-T{fmt}", "-Gdpi=220", "-o", str(path), str(dot_path)]
        result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", check=False)
        if result.returncode != 0:
            raise RuntimeError(result.stderr)
    (EXPORT / f"{name}_cn_patent.png").write_bytes(png_path.read_bytes())
    print(png_path)


render("fig1_system_framework", FIG1)
render("fig2_semantic_graph_training", FIG2)
