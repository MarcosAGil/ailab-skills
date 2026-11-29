#!/usr/bin/env python3
"""Captura un ajuste de color de CapCut como LUT 3D.

Solo hace falta si cambia la receta de color.

  lut_capcut.py carta CARTA.mp4
  lut_capcut.py extraer SIN-AJUSTES.mp4 CON-AJUSTES.mp4 SALIDA.cube

Necesita ffmpeg y numpy.
"""
import subprocess
import sys

import numpy as np

ANCHO, ALTO, FPS = 1080, 1920, 30
N = 33                      # puntos por canal de la LUT
LADO = 16                   # lado de cada muestra, en píxeles
COLS, FILAS = 66, 114
X0, Y0 = 16, 48
POR_PAG = COLS * FILAS
PAGS_COLOR = int(np.ceil(N ** 3 / POR_PAG))
SEG = 2                     # segundos por página
NIVELES = [(v, v, v) for v in (0, 32, 64, 96, 128, 160, 192, 224, 255)] + [
    (224, 172, 140), (160, 110, 85), (60, 120, 200)]
PAGS = PAGS_COLOR + 2       # dos páginas extra: fondo negro y fondo blanco


def rejilla():
    """Colores de la LUT en el orden .cube (el rojo cambia más rápido)."""
    v = np.round(np.linspace(0, 255, N)).astype(np.uint8)
    b, g, r = np.meshgrid(v, v, v, indexing="ij")
    return np.stack([r, g, b], axis=-1).reshape(-1, 3)


def cajas_locales():
    for i in range(len(NIVELES)):
        yield 200 + (i % 3) * 260, 300 + (i // 3) * 340, 160


def paginas():
    colores = rejilla()
    for p in range(PAGS_COLOR):
        img = np.full((ALTO, ANCHO, 3), 128, np.uint8)
        for k, c in enumerate(colores[p * POR_PAG:(p + 1) * POR_PAG]):
            y, x = Y0 + (k // COLS) * LADO, X0 + (k % COLS) * LADO
            img[y:y + LADO, x:x + LADO] = c
        yield img
    for fondo in (0, 255):
        img = np.full((ALTO, ANCHO, 3), fondo, np.uint8)
        for c, (x, y, s) in zip(NIVELES, cajas_locales()):
            img[y:y + s, x:x + s] = c
        yield img


def carta(salida):
    cmd = ["ffmpeg", "-n", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ANCHO}x{ALTO}",
           "-r", str(FPS), "-i", "-",
           "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
           "-c:v", "libx264", "-preset", "slow", "-crf", "8",
           "-color_primaries", "bt709", "-color_trc", "bt709",
           "-colorspace", "bt709", "-color_range", "tv",
           "-movflags", "+faststart", salida]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for img in paginas():
        for _ in range(SEG * FPS):
            p.stdin.write(img.tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit("ffmpeg ha fallado al crear la carta (¿ya existe el archivo?)")
    print(f"Carta creada: {salida} ({PAGS * SEG} s)")


def fotograma(video, t):
    """Mediana de 5 fotogramas a partir del segundo t, en RGB."""
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-ss", str(t), "-i", video,
         "-frames:v", "5",
         "-vf", f"scale={ANCHO}:{ALTO}:in_color_matrix=bt709:"
                "flags=accurate_rnd+full_chroma_int,format=rgb24",
         "-f", "rawvideo", "-"], check=True, capture_output=True).stdout
    if not raw:
        sys.exit(f"{video}: no hay imagen en el segundo {t}. ¿Está recortado?")
    return np.median(
        np.frombuffer(raw, np.uint8).reshape(-1, ALTO, ANCHO, 3), axis=0)


def muestras(video):
    imgs = [fotograma(video, p * SEG + SEG / 2) for p in range(PAGS)]
    color = []
    for k in range(N ** 3):
        p, j = divmod(k, POR_PAG)
        y, x = Y0 + (j // COLS) * LADO + 4, X0 + (j % COLS) * LADO + 4
        color.append(imgs[p][y:y + 8, x:x + 8].reshape(-1, 3).mean(axis=0))
    local = [np.array([img[y + 40:y + s - 40, x + 40:x + s - 40]
                       .reshape(-1, 3).mean(axis=0)
                       for x, y, s in cajas_locales()])
             for img in imgs[PAGS_COLOR:]]
    return np.array(color), local


def extraer(sin, con, salida):
    a, la = muestras(sin)
    b, lb = muestras(con)
    ideal = rejilla().astype(float)
    desvio = np.abs(a - ideal).mean()
    print(f"Cambio que mete CapCut solo por exportar: {desvio:.2f} de 255")
    if desvio > 8:
        print("AVISO: es mucho. Revisa que 'sin ajustes' no lleve nada aplicado "
              "y que la exportación sea SDR.")
    efecto = np.abs(b - a).mean()
    print(f"Efecto medio de los ajustes: {efecto:.2f} de 255")
    if efecto < 1:
        sys.exit("Los dos vídeos son casi iguales: ¿están intercambiados o sin ajustes?")
    # mismo color sobre fondo negro y blanco: si sale distinto, el ajuste no es global
    d = np.abs((lb[0] - la[0]) - (lb[1] - la[1]))
    print(f"Dependencia del entorno: media {d.mean():.2f}, máximo {d.max():.2f} de 255")
    cubo = np.clip(ideal + (b - a), 0, 255) / 255
    with open(salida, "x") as f:
        f.write(f'TITLE "UGC camara real"\nLUT_3D_SIZE {N}\n')
        np.savetxt(f, cubo, fmt="%.6f")
    print(f"LUT guardada: {salida}")


if __name__ == "__main__":
    ordenes = {"carta": (carta, 1), "extraer": (extraer, 3)}
    if len(sys.argv) < 2 or sys.argv[1] not in ordenes \
            or len(sys.argv) - 2 != ordenes[sys.argv[1]][1]:
        print(__doc__)
        sys.exit(0 if "--help" in sys.argv else 2)
    ordenes[sys.argv[1]][0](*sys.argv[2:])
