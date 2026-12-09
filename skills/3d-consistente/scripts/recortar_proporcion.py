#!/usr/bin/env python3
"""Recorta una imagen al centro hasta una proporción (por ejemplo 4:5) sin deformarla. Sirve cuando el modelo no admite la
proporción del render (Seedream no tiene 4:5: se pide 3:4 y se recorta aquí).

Uso:
  python3 -I recortar_proporcion.py <entrada> <salida> --proporcion 4:5 [--desplazamiento 0]

--desplazamiento mueve el recorte en píxeles (positivo: hacia abajo o a la derecha) si el centro no es lo que quieres.
Después, comprueba con superponer.py que el recorte encaja con el previs.
"""
import argparse
from PIL import Image

p = argparse.ArgumentParser()
p.add_argument("entrada"); p.add_argument("salida")
p.add_argument("--proporcion", required=True, help="ancho:alto, por ejemplo 4:5")
p.add_argument("--desplazamiento", type=int, default=0)
a = p.parse_args()
w_, h_ = (float(v) for v in a.proporcion.split(":")); objetivo = w_ / h_
im = Image.open(a.entrada); W, H = im.size
if W / H > objetivo:        # demasiado ancha: recorta a los lados
    nw = round(H * objetivo); x = max(0, min(W - nw, (W - nw) // 2 + a.desplazamiento)); box = (x, 0, x + nw, H)
else:                       # demasiado alta: recorta arriba y abajo
    nh = round(W / objetivo); y = max(0, min(H - nh, (H - nh) // 2 + a.desplazamiento)); box = (0, y, W, y + nh)
im.crop(box).save(a.salida)
print(f"{W}x{H} -> {box[2] - box[0]}x{box[3] - box[1]} en {a.salida}")
