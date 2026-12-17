"""Turn a PDF or image into watermarked page images for the site.
Usage (from the site folder):  python tools/make_pages.py path/to/cv.pdf cv
Needs Pillow, plus pdftoppm (Poppler) for PDFs.
"""
import pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageOps

src, name = pathlib.Path(sys.argv[1]), sys.argv[2]
out = pathlib.Path("docs"); out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    if src.suffix.lower() == ".pdf":
        subprocess.run(["pdftoppm", "-r", "130", "-png", str(src), f"{tmp}/p"], check=True)
        files = sorted(pathlib.Path(tmp).glob("p*.png"))
    else:
        files = [src]
    paths = []
    for i, f in enumerate(files, 1):
        img = ImageOps.exif_transpose(Image.open(f)).convert("RGBA")
        img.thumbnail((1400, 2000))
        size = max(img.width // 22, 14)
        layer = Image.new("RGBA", (img.width * 2, img.height * 2))
        draw, font = ImageDraw.Draw(layer), ImageFont.load_default(size=size)
        for y in range(0, layer.height, size * 7):
            for x in range(0, layer.width, size * 16):
                draw.text((x, y), "Portfolio view only", font=font, fill=(90, 90, 90, 55))
        layer = layer.rotate(30).crop((img.width // 2, img.height // 2, img.width // 2 + img.width, img.height // 2 + img.height))
        path = out / f"{name}-{i}.jpg"
        Image.alpha_composite(img, layer).convert("RGB").save(path, quality=85)
        paths.append(path.as_posix())
print("pages:", paths)
