#!/usr/bin/env python3
"""Pasa de píxeles de la foto real a milímetros del producto: da las cifras que necesita etiqueta() en Blender y las
distancias de la etiqueta a cada borde, para conservarlas exactamente.

Uso:
  python3 -I posicion_etiqueta.py --producto x0,y0,x1,y1 --alto-mm 90 --etiqueta x0,y0,x1,y1 [--eje-x 310]

- --producto: caja del producto entero en la foto (x0,y0 arriba-izquierda; x1,y1 abajo-derecha: y1 es la base).
- --alto-mm: alto REAL del producto (la referencia para pasar píxeles a mm).
- --etiqueta: caja de la etiqueta en la foto, mismo criterio.
- --eje-x: columna de píxeles del eje del producto (por defecto, el centro de su caja); la foto debe estar de frente.
Imprime ancho, alto y posición de la etiqueta y las distancias a la tapa, a la base y a los lados. Lee las cifras con
cuadricula_medicion.py. Es una conversión de la foto, no una medición nueva: comprueba después la colocación en Blender.
"""
import argparse

p = argparse.ArgumentParser()
p.add_argument("--producto", required=True); p.add_argument("--alto-mm", type=float, required=True)
p.add_argument("--etiqueta", required=True); p.add_argument("--eje-x", type=float)
a = p.parse_args()
P = [float(v) for v in a.producto.split(",")]; E = [float(v) for v in a.etiqueta.split(",")]
mm = a.alto_mm / (P[3] - P[1])
eje = a.eje_x if a.eje_x is not None else (P[0] + P[2]) / 2
w, h = (E[2] - E[0]) * mm, (E[3] - E[1]) * mm
cz = (P[3] - (E[1] + E[3]) / 2) * mm
cx = ((E[0] + E[2]) / 2 - eje) * mm
print(f"mm por píxel de la foto: {mm:.4f}")
print(f"etiqueta: ancho_mm={w:.1f}  alto_mm={h:.1f}  centro_z_mm={cz:.1f}  centro_x_mm={cx:.1f}")
print(f"distancia a la tapa (borde superior del producto): {(E[1] - P[1]) * mm:.1f} mm")
print(f"distancia a la base: {(P[3] - E[3]) * mm:.1f} mm")
print(f"margen izquierdo: {(E[0] - P[0]) * mm:.1f} mm · margen derecho: {(P[2] - E[2]) * mm:.1f} mm")
