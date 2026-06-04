# TraceCAD Paper Figure Workspace

This folder contains the TraceCAD paper-specific assets used with PaperBanana and Nano Banana.

- `inputs/tracecad_inputs/`: prompts for architecture, gallery, qualitative repair, and skill lifecycle figures.
- `configs/`: OpenAI/OpenRouter config snippets.
- `outputs/`: generated PaperBanana/Nano Banana outputs and candidate runs.
- `scripts/`: one-off post-processing scripts created during figure exploration.
- `docs/TRACECAD_FIGURE_COMMANDS.md`: original command notes.

Run PaperBanana from `F:\MyDoc\paperbanana`, using paths under this project folder, for example:

```powershell
.\.venv\Scripts\paperbanana.exe generate `
  -i projects\tracecad\inputs\tracecad_inputs\tracecad_architecture_hub_loop.txt `
  -c "TraceCAD architecture as a central diagnosis hub with side evidence and reusable repair memory." `
  -o projects\tracecad\outputs\tracecad_architecture_hub_loop.png `
  --vlm-provider openrouter `
  --vlm-model openai/gpt-5.2 `
  --image-provider openrouter_imagen `
  --image-model google/gemini-3-pro-image-preview `
  --aspect-ratio 16:9
```
