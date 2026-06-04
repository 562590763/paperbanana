from pathlib import Path
from PIL import Image, ImageChops

src = Path(r"F:\MyDoc\paperbanana\outputs\tracecad_clean\run_20260525_174843_f89720\final_output.png")
out_pb = Path(r"F:\MyDoc\paperbanana\outputs\tracecad_clean\tracecad_architecture_color_compact.png")
out_paper = Path(r"F:\MyDoc\CADAgent-LangGraph\paper\figures\tracecad_architecture_autogen_placeholder.png")

img = Image.open(src).convert("RGB")

# Trim only uniform outer whitespace. Keep original color, arrow colors, and AI layout intact.
bg = Image.new("RGB", img.size, img.getpixel((0, 0)))
diff = ImageChops.difference(img, bg)
bbox = diff.getbbox()
if bbox:
    l, t, r, b = bbox
    pad = 8
    l = max(l - pad, 0)
    t = max(t - pad, 0)
    r = min(r + pad, img.width)
    b = min(b + pad, img.height)
    img = img.crop((l, t, r, b))

# Keep a paper-friendly width, but do not desaturate or recolor.
# This makes the final included image denser on the page while preserving the colorful guide.
w, h = img.size
target_w = 1365
new_h = round(h * target_w / w)
img = img.resize((target_w, new_h), Image.Resampling.LANCZOS)

out_pb.parent.mkdir(parents=True, exist_ok=True)
out_paper.parent.mkdir(parents=True, exist_ok=True)
img.save(out_pb)
img.save(out_paper)
print(out_pb)
print(out_paper)
print(img.size)
