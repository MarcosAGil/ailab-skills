#!/usr/bin/env python3
"""Pone encima de la imagen generada los productos de Blender (render con fondo transparente), para que la etiqueta, el
logo y la forma sean EXACTAMENTE los del producto, y la IA ponga solo el entorno, la luz y las sombras.

Uso:
  python3 -I componer_producto.py <generada.png> <productos_alfa.png> <salida.png> [--suavizado 1]

- generada.png: imagen de la IA (hecha a partir del mismo render, así que el encuadre es el mismo).
- productos_alfa.png: render de Blender solo con los productos, fondo transparente (film_transparent, mesa invisible a la cámara).
Se estira el render al tamaño de la imagen generada. Si las proporciones no coinciden (más de un 1 %), avisa: no encajará.
Revisa a mano los bordes: si la IA dibujó el objeto algo más grande, queda un filo fino alrededor.
"""
import argparse
from PIL import Image, ImageFilter

p = argparse.ArgumentParser()
p.add_argument("generada"); p.add_argument("productos"); p.add_argument("salida")
p.add_argument("--suavizado", type=float, default=0.0, help="desenfoque en px del borde del producto (0 = ninguno)")
a = p.parse_args()
G = Image.open(a.generada).convert("RGBA"); P = Image.open(a.productos).convert("RGBA")
if abs(G.width / G.height - P.width / P.height) > 0.01:
    print(f"AVISO: proporciones distintas ({G.width}x{G.height} frente a {P.width}x{P.height}). Pide la proporción del render al modelo.")
P = P.resize(G.size, Image.LANCZOS)
if a.suavizado > 0:
    al = P.getchannel("A").filter(ImageFilter.GaussianBlur(a.suavizado)); P.putalpha(al)
Image.alpha_composite(G, P).convert("RGB").save(a.salida)
print("Guardado en", a.salida)
