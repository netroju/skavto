#!/usr/bin/env python3
"""Собирает fully self-contained index.html: фото встраиваются как webp data-URI."""
import base64, io, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).parent
PH = ROOT / "assets"

def data_uri(path, w=1400, q=72):
    im = Image.open(path).convert("RGB")
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=q, method=5)
    return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()

imgs = {}
for key, (fname, w, q) in {
    "hero": ("p2.jpg", 1400, 74),
    "h1": ("p41.jpg", 900, 70),
    "h2": ("p12.jpg", 900, 70),
    "h3": ("p1.jpg", 900, 70),
    "c1": ("p15.jpg", 700, 66),
    "c2": ("p3.jpg", 700, 66),
    "c3": ("p32.jpg", 700, 66),
    "c4": ("p36.jpg", 700, 66),
    "map": ("map.png", 900, 74),
}.items():
    imgs[key] = data_uri(PH / "photos" / fname if fname != "map.png" else PH / "map.png", w, q)

gallery = [f"p{i}.jpg" for i in [40, 38, 30, 13, 12, 16, 17, 14, 26, 5, 6, 31, 34, 29, 11, 37]]
gal_html = "\n".join(
    f'      <figure class="gal-item"><img loading="lazy" src="{data_uri(PH/"photos"/g, 760, 64)}" alt="Работа сервисного комплекса СК-авто"></figure>'
    for g in gallery
)

html = (ROOT / "template.html").read_text(encoding="utf-8")
html = html.replace("{{HERO}}", imgs["hero"]).replace("{{MAP}}", imgs["map"])
for k in ["h1", "h2", "h3", "c1", "c2", "c3", "c4"]:
    html = html.replace("{{" + k.upper() + "}}", imgs[k])
html = html.replace("{{GALLERY}}", gal_html)
out = ROOT / "index.html"
out.write_text(html, encoding="utf-8")
print("ok", round(out.stat().st_size / 1024), "KB")
