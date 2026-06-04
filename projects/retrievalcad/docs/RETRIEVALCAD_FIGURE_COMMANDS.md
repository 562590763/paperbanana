# RetrievalCAD Figure Generation With PaperBanana

Run from `F:\MyDoc\PaperBanana`.

## Recommended Patent-Style Visual Figures

The current recommended figures are Chinese patent-style visual schematics. They avoid dense text boxes and use model sketches, semantic graph nodes, Transformer layers, query examples, attention weights, local subgraph matching, score bars, and result cards.

```powershell
.\.venv\Scripts\python.exe projects\retrievalcad\scripts\generate_visual_patent_figures.py
```

Outputs:

- `projects\retrievalcad\outputs\figures\paperbanana\exports\fig1_offline_training_index_cn_patent.png`
- `projects\retrievalcad\outputs\figures\paperbanana\exports\fig2_online_retrieval_rerank_cn_patent.png`

## PaperBanana Image-Model Candidates

```powershell
.\.venv\Scripts\paperbanana.exe generate `
  -i projects\retrievalcad\inputs\retrievalcad_inputs\fig1_system_framework_method.txt `
  -c "CAD检索系统总体框架图，展示STEP模型输入、制造语义图构建、编码器训练、索引召回、制造语义重排序和结果输出之间的关系。" `
  -o projects\retrievalcad\outputs\figures\paperbanana\fig1_system_framework_cn_patent.png `
  --vlm-provider openrouter `
  --vlm-model openai/gpt-4o `
  --image-provider openrouter_imagen `
  --image-model google/gemini-3-pro-image-preview `
  --aspect-ratio 16:9 `
  --iterations 2 `
  --save-prompts `
  --verbose
```

```powershell
.\.venv\Scripts\paperbanana.exe generate `
  -i projects\retrievalcad\inputs\retrievalcad_inputs\fig2_semantic_graph_training_method.txt `
  -c "制造语义图与训练目标示意图，展示制造特征节点、关系边、查询条件化注意力、困难负样本、多标签弱监督、局部制造子图匹配和图token掩码重构。" `
  -o projects\retrievalcad\outputs\figures\paperbanana\fig2_semantic_graph_training_cn_patent.png `
  --vlm-provider openrouter `
  --vlm-model openai/gpt-4o `
  --image-provider openrouter_imagen `
  --image-model google/gemini-3-pro-image-preview `
  --aspect-ratio 16:9 `
  --iterations 2 `
  --save-prompts `
  --verbose
```

The generated run directories, prompts, planning files, critic feedback, and final images are kept under `projects/retrievalcad/outputs/figures/paperbanana/`.
