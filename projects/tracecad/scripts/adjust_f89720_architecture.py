from pathlib import Path
from PIL import Image, ImageEnhance

src = Path(r"F:\MyDoc\paperbanana\outputs\tracecad_clean\run_20260525_174843_f89720\final_output.png")
out_pb = Path(r"F:\MyDoc\paperbanana\outputs\tracecad_clean\tracecad_architecture_adjusted_from_f89720.png")
out_paper = Path(r"F:\MyDoc\CADAgent-LangGraph\paper\figures\tracecad_architecture_autogen_placeholder.png")

img = Image.open(src).convert("RGB")
# Remove the obvious AI pastel-band feeling while preserving text, arrows, and node fills.
img = ImageEnhance.Color(img).enhance(0.18)
img = ImageEnhance.Contrast(img).enhance(1.06)
img = ImageEnhance.Brightness(img).enhance(1.04)

# Crop only the outer empty margins, not internal layout. This keeps the liked composition intact.
w, h = img.size
crop = (8, 8, w - 8, h - 8)
img = img.crop(crop)

# Keep paper-friendly 16:9 dimensions after margin crop.
img = img.resize((1365, 768), Image.Resampling.LANCZOS)

out_pb.parent.mkdir(parents=True, exist_ok=True)
out_paper.parent.mkdir(parents=True, exist_ok=True)
img.save(out_pb)
img.save(out_paper)
print(out_pb)
print(out_paper)
