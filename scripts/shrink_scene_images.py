"""Shrink scene pictures to ~150 KB WebP (1000x750). Usage: python scripts/shrink_scene_images.py <src_dir> <dest_dir>"""
import io, os, sys
from PIL import Image

LIMIT = 150 * 1024
src, dest = sys.argv[1], sys.argv[2]
os.makedirs(dest, exist_ok=True)
for name in sorted(os.listdir(src)):
    if not name.lower().endswith((".webp", ".png", ".jpg", ".jpeg")):
        continue
    im = Image.open(os.path.join(src, name)).convert("RGB")
    w, h = im.size
    th = round(w * 3 / 4)  # centre-crop to 4:3
    if h > th:
        top = (h - th) // 2; im = im.crop((0, top, w, top + th))
    elif h < th:
        nw = round(h * 4 / 3); left = (w - nw) // 2; im = im.crop((left, 0, left + nw, h))
    im = im.resize((1000, 750), Image.LANCZOS)
    for q in range(84, 40, -4):
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=q, method=6)
        if buf.tell() <= LIMIT:
            break
    open(os.path.join(dest, os.path.splitext(name)[0] + ".webp"), "wb").write(buf.getvalue())
    print(name, buf.tell() // 1024, "KB q", q)
