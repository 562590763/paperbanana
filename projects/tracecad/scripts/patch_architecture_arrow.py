from pathlib import Path
from PIL import Image, ImageDraw

paths = [
    Path(r"F:\MyDoc\paperbanana\outputs\tracecad_clean\tracecad_architecture_adjusted_from_f89720.png"),
    Path(r"F:\MyDoc\CADAgent-LangGraph\paper\figures\tracecad_architecture_autogen_placeholder.png"),
]
for path in paths:
    img = Image.open(path).convert("RGB")
    d = ImageDraw.Draw(img)
    # Cover the misleading Diagnosis -> Promotion vertical connector.
    # The desaturated background is close to off-white; use local-size masks to avoid touching node labels.
    d.rectangle((1027, 383, 1048, 486), fill=(247, 249, 249))
    d.rectangle((1027, 492, 1048, 594), fill=(247, 249, 247))
    # Restore the thin separator around the band boundary that the mask may cross.
    d.line((0, 487, img.width, 487), fill=(173, 179, 183), width=1)
    d.line((0, 520, img.width, 520), fill=(173, 179, 183), width=1)

    # Draw the corrected main repair handoff: Diagnosis -> Repair Region.
    color = (96, 108, 120)
    width = 4
    pts = [(1000, 383), (1000, 515), (260, 515), (260, 595)]
    for a, b in zip(pts, pts[1:]):
        d.line((a, b), fill=color, width=width)
    # Arrowhead into Repair Region.
    d.polygon([(260, 595), (251, 579), (269, 579)], fill=color)

    img.save(path)
    print(path)
