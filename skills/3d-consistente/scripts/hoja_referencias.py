#!/usr/bin/env python3
"""Junta varias fotos de producto en UNA hoja (una sola referencia para el modelo). Útil cuando hay más productos que
referencias admite el modelo, o cuando muchas imágenes confunden.

Uso:
  python3 -I hoja_referencias.py <salida.jpg> <foto1> <foto2> [...] [--columnas 3] [--celda 800] [--etiquetas]

Cada foto va en una celda cuadrada, sin deformarse, sobre fondo neutro. Con --etiquetas escribe el número de cada una (útil
para decir en el prompt «el producto de la celda 2»). Es una hoja de referencia: no lleva logo ni texto de marca.
"""
import argparse, math
from PIL import Image, ImageDraw, ImageFont

p = argparse.ArgumentParser()
p.add_argument("salida"); p.add_argument("fotos", nargs="+")
p.add_argument("--columnas", type=int, default=0); p.add_argument("--celda", type=int, default=800)
p.add_argument("--etiquetas", action="store_true")
a = p.parse_args()
n = len(a.fotos); cols = a.columnas or min(n, 3); filas = math.ceil(n / cols); c = a.celda
hoja = Image.new("RGB", (cols * c, filas * c), (236, 236, 236)); d = ImageDraw.Draw(hoja)
try: f = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", max(18, c // 20))
except Exception: f = ImageFont.load_default()
for i, ruta in enumerate(a.fotos):
    im = Image.open(ruta).convert("RGB"); im.thumbnail((c - 40, c - 40), Image.LANCZOS)
    x, y = (i % cols) * c, (i // cols) * c
    hoja.paste(im, (x + (c - im.width) // 2, y + (c - im.height) // 2))
    if a.etiquetas: d.text((x + 14, y + 10), str(i + 1), font=f, fill=(60, 60, 60))
hoja.save(a.salida, quality=92)
print(f"Hoja de {n} fotos en {a.salida}")
