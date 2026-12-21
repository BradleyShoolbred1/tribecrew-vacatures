#!/usr/bin/env python3
"""Maakt WebP-versies van de foto's in img/ en schrijft hun maten naar img/maten.json.

Nodig: Pillow (pip install pillow). Alleen draaien als je een foto toevoegt of vervangt;
daarna `python tools/bouw.py` zodat de pagina's de nieuwe maten gebruiken.
"""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "img"
MAX_BREED = 1900  # bredere foto's worden verkleind
OVERSLAAN = {"og.jpg"}  # deelafbeelding blijft jpg

maten = {}
for jpg in sorted(IMG.glob("*.jpg")):
    if jpg.name in OVERSLAAN:
        continue
    im = Image.open(jpg).convert("RGB")
    if im.width > MAX_BREED:
        im = im.resize((MAX_BREED, round(im.height * MAX_BREED / im.width)), Image.LANCZOS)
    webp = jpg.with_suffix(".webp")
    im.save(webp, "WEBP", quality=78, method=6)
    maten[webp.name] = [im.width, im.height]
    print(f"{jpg.name:20} {jpg.stat().st_size//1024:4} kB  ->  {webp.name:20} {webp.stat().st_size//1024:4} kB")

for png in sorted(IMG.glob("*.png")):
    with Image.open(png) as im:
        maten[png.name] = [im.width, im.height]

(IMG / "maten.json").write_text(json.dumps(maten, indent=1) + "\n", encoding="utf-8")
