# TraceCAD figure generation with PaperBanana

1. Activate the environment:
   .\.venv\Scripts\Activate.ps1

2. Put one API key in `.env`:
   - OpenAI route: set `OPENAI_API_KEY=...`
   - OpenRouter route: set `OPENROUTER_API_KEY=...`

3. Generate figures from CLI, for example:

```powershell
.\.venv\Scripts\paperbanana.exe generate -i tracecad_inputs\tracecad_architecture.txt -c "Overview of TraceCAD: trace-centered local repair for executable CAD agents." -o outputs\tracecad\tracecad_architecture.png --vlm-provider openai --vlm-model gpt-5.2 --image-provider openai_imagen --image-model gpt-image-1.5 --aspect-ratio 16:9 --optimize

.\.venv\Scripts\paperbanana.exe generate -i tracecad_inputs\tracecad_skill_lifecycle.txt -c "Repair skill induction and reuse lifecycle in TraceCAD." -o outputs\tracecad\tracecad_skill_lifecycle.png --vlm-provider openai --vlm-model gpt-5.2 --image-provider openai_imagen --image-model gpt-image-1.5 --aspect-ratio 16:9 --optimize

.\.venv\Scripts\paperbanana.exe generate -i tracecad_inputs\tracecad_qualitative_repair.txt -c "A trace-guided local repair trajectory preserves unrelated CAD features." -o outputs\tracecad\tracecad_qualitative_repair.png --vlm-provider openai --vlm-model gpt-5.2 --image-provider openai_imagen --image-model gpt-image-1.5 --aspect-ratio 16:9 --optimize

.\.venv\Scripts\paperbanana.exe generate -i tracecad_inputs\tracecad_gallery_placeholder.txt -c "Placeholder gallery of diverse TraceCAD-generated models." -o outputs\tracecad\tracecad_gallery_placeholder.png --vlm-provider openai --vlm-model gpt-5.2 --image-provider openai_imagen --image-model gpt-image-1.5 --aspect-ratio 16:9 --optimize
```

For OpenRouter, replace the provider flags with: `--vlm-provider openrouter --vlm-model google/gemini-2.5-flash --image-provider openrouter_imagen --image-model google/gemini-3-pro-image-preview`.

4. Or launch the local UI:

```powershell
.\.venv\Scripts\paperbanana.exe studio --host 127.0.0.1 --port 7860 --output-dir outputs\tracecad
```

