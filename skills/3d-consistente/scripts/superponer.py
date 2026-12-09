#!/usr/bin/env python3
"""Superpone dos imágenes (normalmente el previs de Blender y la imagen generada) para ver si encajan.

Uso:
  python3 -I superponer.py <previs.png> <generada.png> <salida.jpg> [--alfa 0.5] [--sin-hoja]

Si los contornos de productos, etiquetas y logos coinciden, se ven limpios; si hay dobles contornos, algo se ha movido,
cambiado de tamaño o de forma. Guarda <salida>: la superposición, y una hoja previs | superposición | generada
(<salida>_hoja.jpg) con el logo de Ailendra Labs. Es una comprobación visual, no mide nada.
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont

p = argparse.ArgumentParser()
p.add_argument("previs"); p.add_argument("generada"); p.add_argument("salida")
p.add_argument("--alfa", type=float, default=0.5, help="opacidad de la generada sobre el previs (por defecto 0,5)")
p.add_argument("--sin-hoja", action="store_true")
a = p.parse_args()

A = Image.open(a.previs).convert("RGB"); B = Image.open(a.generada).convert("RGB")
if abs(A.width / A.height - B.width / B.height) > 0.01:
    print(f"AVISO: proporciones distintas ({A.width}x{A.height} frente a {B.width}x{B.height}). Se estira la generada: "
          "si el modelo no devolvió la proporción pedida, la comparación no es fiable.")
B = B.resize(A.size, Image.LANCZOS)
S = Image.blend(A, B, a.alfa); S.save(a.salida, quality=92)

if not a.sin_hoja:
    def fuente(t):
        for f in ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "C:/Windows/Fonts/arial.ttf"):
            try: return ImageFont.truetype(f, t)
            except Exception: pass
        return ImageFont.load_default()
    w = 640; h = int(w * A.height / A.width)
    hoja = Image.new("RGB", (3 * w + 4 * 12, h + 90), (245, 243, 239)); d = ImageDraw.Draw(hoja)
    for i, (im, t) in enumerate(((A, "Previs de Blender"), (S, f"Superposición {int(a.alfa * 100)} %"), (B, "Imagen generada"))):
        x = 12 + i * (w + 12); hoja.paste(im.resize((w, h), Image.LANCZOS), (x, 70)); d.text((x, 38), t, font=fuente(20), fill=(30, 30, 30))
    logo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "marca", "ailendra-labs-logo-negro.png")
    if os.path.exists(logo):
        lg = Image.open(logo).convert("RGBA"); lg = lg.resize((int(lg.width * 40 / lg.height), 40), Image.LANCZOS)
        hoja.paste(lg, (hoja.width - lg.width - 16, 12), lg)
    hoja.save(os.path.splitext(a.salida)[0] + "_hoja.jpg", quality=90)
print("Guardado en", a.salida)
