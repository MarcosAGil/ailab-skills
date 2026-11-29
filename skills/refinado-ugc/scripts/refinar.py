#!/usr/bin/env python3
"""Parte local de refinado-ugc. No llama a AILAB ni gasta créditos.

  refinar.py preparar VIDEO [--trabajo CARPETA]
      Aplica la LUT a la imagen y extrae el audio.
  refinar.py comprobar CARPETA PISTA_A PISTA_B
      Distingue voz y ambiente de SAM Audio, los mide y avisa de problemas.
  refinar.py montar CARPETA VOZ_AISLADA [--salida VIDEO.mp4]
      Mezcla la voz aislada con el ambiente sobre la imagen corregida.

Necesita ffmpeg, ffprobe y numpy.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

LUT = Path(__file__).resolve().parent.parent / "assets" / "ugc-camara-real.cube"
SR = 44100


def ejecuta(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, **kw)
    if r.returncode:
        sys.exit(f"Fallo en {cmd[0]}:\n{r.stderr.decode(errors='ignore')[-1500:]}")
    return r


def ff(*args, cwd=None):
    ejecuta(["ffmpeg", "-y", "-loglevel", "error", *map(str, args)], cwd=cwd)


def sondea(ruta):
    r = ejecuta(["ffprobe", "-v", "error", "-show_streams", "-show_format",
                 "-of", "json", str(ruta)])
    return json.loads(r.stdout)


def duracion(ruta):
    return float(sondea(ruta)["format"]["duration"])


def sonoridad(ruta_o_args, filtro=None):
    """Sonoridad integrada en LUFS."""
    args = ["-i", str(ruta_o_args)] if filtro is None else list(ruta_o_args)
    grafo = "ebur128" if filtro is None else filtro + ",ebur128"
    r = ejecuta(["ffmpeg", "-hide_banner", "-nostats", *args,
                 "-filter_complex", grafo, "-f", "null", "-"])
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr.decode())[-1])


def libre(ruta):
    """Devuelve la ruta, o una con sufijo -2, -3... para no pisar nada."""
    n, cand = 2, ruta
    while cand.exists():
        cand = ruta.with_name(f"{ruta.stem}-{n}{ruta.suffix}")
        n += 1
    return cand


def preparar(video, trabajo=None):
    video = Path(video).expanduser().resolve()
    if not video.is_file():
        sys.exit(f"No existe el vídeo: {video}")
    info = sondea(video)
    vid = [s for s in info["streams"] if s["codec_type"] == "video"]
    aud = [s for s in info["streams"] if s["codec_type"] == "audio"]
    if not vid or not aud:
        sys.exit("El vídeo necesita imagen y audio")
    if vid[0].get("color_transfer") in ("smpte2084", "arib-std-b67") \
            or vid[0].get("color_primaries") == "bt2020":
        sys.exit("El vídeo es HDR o BT.2020 y la LUT es para SDR BT.709. "
                 "Convierte antes a SDR.")
    trabajo = Path(trabajo).expanduser().resolve() if trabajo \
        else video.parent / "refinado-ugc" / video.stem
    trabajo.mkdir(parents=True, exist_ok=True)
    estado = trabajo / "estado.json"
    huella = {"video": str(video), "bytes": video.stat().st_size}
    if estado.exists() and json.loads(estado.read_text()) != huella:
        sys.exit(f"{trabajo} es de otro vídeo. Usa --trabajo con otra carpeta.")
    imagen, audio = trabajo / "imagen-lut.mp4", trabajo / "audio-original.flac"
    # la LUT se copia a la carpeta de trabajo: así el filtro no sufre con rutas raras
    shutil.copy(LUT, trabajo / LUT.name)
    vf = ("scale=in_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,"
          f"format=gbrp,lut3d=file={LUT.name}:interp=tetrahedral,"
          "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p")
    ff("-i", video, "-an", "-vf", vf, "-c:v", "libx264", "-preset", "slow",
       "-crf", "16", "-color_primaries", "bt709", "-color_trc", "bt709",
       "-colorspace", "bt709", "-color_range", "tv", imagen, cwd=trabajo)
    ff("-i", video, "-vn", "-c:a", "flac", audio)
    estado.write_text(json.dumps(huella))
    print(f"CARPETA: {trabajo}\nIMAGEN: {imagen}\nAUDIO: {audio}\n"
          f"DURACION: {duracion(audio):.2f} s")


def lee(ruta, banda=False):
    import numpy as np
    af = ["-af", "highpass=f=300,lowpass=f=3400"] if banda else []
    r = ejecuta(["ffmpeg", "-loglevel", "error", "-i", str(ruta), *af,
                 "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(r.stdout, np.float32).astype(float)


def correlacion(a, b):
    import numpy as np
    n = min(len(a), len(b))
    den = np.linalg.norm(a[:n]) * np.linalg.norm(b[:n])
    return float(abs(np.dot(a[:n], b[:n])) / den) if den else 0.0


def comprobar(trabajo, pista_a, pista_b):
    import numpy as np
    trabajo = Path(trabajo).expanduser().resolve()
    original = trabajo / "audio-original.flac"
    o = lee(original)
    pistas = [Path(p).expanduser().resolve() for p in (pista_a, pista_b)]
    cor = [correlacion(o, lee(p)) for p in pistas]
    voz, amb = pistas if cor[0] >= cor[1] else pistas[::-1]
    avisos = []
    for p in (voz, amb):
        if abs(duracion(p) - duracion(original)) > 0.25:
            avisos.append(f"{p.name} no dura lo mismo que el audio original")

    # niveles por tramos de 20 ms, en la banda donde está el habla
    def niveles(ruta):
        x = lee(ruta, banda=True)
        k = int(SR * 0.02)
        x = x[:len(x) // k * k].reshape(-1, k)
        return np.sqrt((x ** 2).mean(axis=1) + 1e-12)

    v, a, og = niveles(voz), niveles(amb), niveles(original)
    n = min(len(v), len(a), len(og))
    v, a, og = v[:n], a[:n], og[:n]
    habla = v > v.max() * 10 ** (-30 / 20)
    db = lambda x: float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12))
    margen = db(v[habla]) - db(a[habla])
    perdida = db(v[habla]) - db(og[habla])
    subida = db(a[habla]) - db(a[~habla]) if (~habla).any() else 0.0
    if margen < 12:
        avisos.append("el resto suena fuerte mientras se habla: puede llevar voz dentro")
    elif subida > 10 and margen < 20:
        avisos.append("el resto sube cuando se habla: posible voz colada")
    if perdida < -8:
        avisos.append("la voz aislada ha perdido mucho nivel frente al original")
    shutil.copy(voz, trabajo / "voz.wav")
    shutil.copy(amb, trabajo / "ambiente.wav")
    print(f"VOZ: {trabajo / 'voz.wav'}  (era {voz.name})")
    print(f"AMBIENTE: {trabajo / 'ambiente.wav'}  (era {amb.name})")
    print(f"voz sobre el resto mientras se habla: {margen:.1f} dB")
    print(f"voz frente al original: {perdida:+.1f} dB")
    print(f"subida del resto al hablar: {subida:+.1f} dB")
    print("AVISOS: " + ("; ".join(avisos) if avisos else "ninguno"))


def desfase_ms(ref, otra):
    """Desfase entre envolventes: no depende de la fase de la señal."""
    import numpy as np

    def env(x):
        k = SR // 1000
        e = np.abs(x[:len(x) // k * k]).reshape(-1, k).mean(axis=1)
        return e - e.mean()

    a, b = env(lee(ref)), env(lee(otra))
    n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
    c = np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(a, n)), n)
    lag = int(np.argmax(c))
    return lag if lag < n // 2 else lag - n


def montar(trabajo, voz_aislada, salida=None, sufijo="refinado"):
    trabajo = Path(trabajo).expanduser().resolve()
    voz_aislada = Path(voz_aislada).expanduser().resolve()
    imagen, original = trabajo / "imagen-lut.mp4", trabajo / "audio-original.flac"
    voz, amb = trabajo / "voz.wav", trabajo / "ambiente.wav"
    for p in (imagen, original, voz, amb, voz_aislada):
        if not p.is_file():
            sys.exit(f"Falta {p}. Ejecuta antes 'preparar' y 'comprobar'.")
    video = Path(json.loads((trabajo / "estado.json").read_text())["video"])
    salida = Path(salida).expanduser().resolve() if salida \
        else video.with_name(f"{video.stem}-{sufijo}.mp4")
    salida = libre(salida)

    # el cambio de voz suele llegar unos milisegundos tarde: se compensa solo
    lag = desfase_ms(voz, voz_aislada)
    if 10 <= abs(lag) <= 80:
        ajuste = (f"atrim=start={lag / 1000},asetpts=PTS-STARTPTS" if lag > 0
                  else f"adelay={-lag}:all=1")
        alineada = trabajo / "voz-alineada.wav"
        ff("-i", voz_aislada, "-af", ajuste, "-c:a", "pcm_s16le", alineada)
        print(f"desfase de {lag} ms compensado")
        voz_aislada = alineada

    def acota(g, nombre):
        if abs(g) > 12:
            print(f"AVISO: {nombre} pedía {g:+.1f} dB y se limita a 12. Escúchalo.")
        return max(-12.0, min(12.0, g))

    # la voz aislada vuelve al nivel que tenía antes del aislador
    g_voz = acota(sonoridad(voz) - sonoridad(voz_aislada), "la voz")
    entradas = ["-i", str(voz_aislada), "-i", str(amb)]

    def mezcla(i, j):
        return (f"[{i}:a]volume={g_voz:.2f}dB[v];"
                f"[v][{j}:a]amix=inputs=2:duration=longest:normalize=0")

    # y la mezcla, al volumen del audio original
    g = acota(sonoridad(original) - sonoridad(entradas, mezcla(0, 1)),
              "la mezcla")
    d = float([s for s in sondea(imagen)["streams"]
               if s["codec_type"] == "video"][0]["duration"])
    grafo = (mezcla(1, 2)
             + f",volume={g:.2f}dB,alimiter=limit=0.89:level=false:latency=true,"
             f"apad,atrim=duration={d},aformat=channel_layouts=stereo[a]")
    ff("-i", imagen, "-i", voz_aislada, "-i", amb, "-filter_complex", grafo,
       "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
       "-b:a", "256k", "-movflags", "+faststart", salida)
    lag = desfase_ms(original, voz_aislada)
    print(f"FINAL: {salida}")
    print(f"duración {duracion(salida):.2f} s (imagen {d:.2f} s)")
    print(f"volumen {sonoridad(salida):.1f} LUFS (original {sonoridad(original):.1f})")
    print(f"desfase de la voz: {lag} ms"
          + ("  AVISO: revisa los labios" if abs(lag) > 40 else ""))


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="orden", required=True)
    s = sub.add_parser("preparar")
    s.add_argument("video")
    s.add_argument("--trabajo")
    s = sub.add_parser("comprobar")
    s.add_argument("carpeta")
    s.add_argument("pista_a")
    s.add_argument("pista_b")
    s = sub.add_parser("montar")
    s.add_argument("carpeta")
    s.add_argument("voz_aislada")
    s.add_argument("--salida")
    s.add_argument("--sufijo", default="refinado",
                   help="final del nombre del vídeo si no se da --salida")
    a = p.parse_args()
    if a.orden == "preparar":
        preparar(a.video, a.trabajo)
    elif a.orden == "comprobar":
        comprobar(a.carpeta, a.pista_a, a.pista_b)
    else:
        montar(a.carpeta, a.voz_aislada, a.salida, a.sufijo)


if __name__ == "__main__":
    main()
