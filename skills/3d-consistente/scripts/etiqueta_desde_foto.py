#!/usr/bin/env python3
"""Saca una etiqueta, logo o gráfica de la foto real de un producto y la deja enderezada (de frente, sin perspectiva).

Uso:
  python3 -I etiqueta_desde_foto.py <foto> <salida.png> --esquinas "x,y x,y x,y x,y" --tamano-mm ANCHO ALTO [--px-por-mm 12]

- Esquinas en píxeles de la foto, en este orden: arriba-izquierda, arriba-derecha, abajo-derecha, abajo-izquierda
  (léelas con cuadricula_medicion.py).
- --tamano-mm: tamaño REAL de la etiqueta; con él, la imagen sale a --px-por-mm píxeles por milímetro (nítida y a escala).
Si existe el arte original de la etiqueta, úsalo en lugar de esto: es más nítido y no depende de la foto.
"""
import argparse
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("foto"); p.add_argument("salida")
p.add_argument("--esquinas", required=True)
p.add_argument("--tamano-mm", nargs=2, type=float, required=True, metavar=("ANCHO", "ALTO"))
p.add_argument("--px-por-mm", type=float, default=12.0)
a = p.parse_args()
pts = [tuple(float(v) for v in c.split(",")) for c in a.esquinas.split()]
if len(pts) != 4: raise SystemExit("Hacen falta 4 esquinas: arriba-izq, arriba-der, abajo-der, abajo-izq")
tl, tr, br, bl = pts
W, H = int(a.tamano_mm[0] * a.px_por_mm), int(a.tamano_mm[1] * a.px_por_mm)
im = Image.open(a.foto).convert("RGB")
im.transform((W, H), Image.QUAD, (*tl, *bl, *br, *tr), resample=Image.BICUBIC).save(a.salida)
print(f"Etiqueta enderezada {W}x{H} px ({a.tamano_mm[0]} x {a.tamano_mm[1]} mm) en {a.salida}")
