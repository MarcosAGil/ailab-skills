#!/usr/bin/env python3
"""Proyecto de spot comercial: crear carpeta, numerar, aprobar y ver estado.

Uso:
  python3 spot.py nuevo <nombre> [--ruta CARPETA]     crea el proyecto (por defecto en ~/Desktop)
  python3 spot.py siguiente <proyecto> ["palabras"]   siguiente número global (y nombre formado)
  python3 spot.py video <proyecto> "palabras" [referencias...]
                                                      crea videos/generaciones/NNN-palabras/ con las
                                                      referencias copiadas y ordenadas
  python3 spot.py aprobar <proyecto> <archivo>        copia a finales/ con el mismo nombre
  python3 spot.py estado <proyecto>                   lista lo numerado, agrupado por número

Solo biblioteca estándar. No borra ni sobrescribe nada.
"""
import argparse, datetime, re, shutil, sys, unicodedata
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
CARPETAS = [
    "brief/referencias", "brief/logos", "brief/productos",
    "assets/personajes", "assets/audios",
    "imagenes/prompts", "imagenes/generaciones", "imagenes/finales",
    "videos/generaciones", "videos/finales",
]
# Dónde puede haber cosas numeradas (incluye las carpetas de proyectos de versiones anteriores).
NUMERADAS = ["assets", "imagenes", "videos", "prompts"]
PATRON = re.compile(r"^(\d{3})-")
VIDEO = {".mp4", ".mov", ".webm"}
AUDIO = {".mp3", ".wav", ".m4a", ".aac"}


def slug(texto):
    t = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def error(msg):
    print(f"Error: {msg}", file=sys.stderr)
    sys.exit(1)


def numerados(proyecto):
    """Archivos y carpetas NNN-... en todo el proyecto, sin contar lo que aporta el usuario en brief/."""
    for carpeta in NUMERADAS:
        d = proyecto / carpeta
        if not d.is_dir():
            continue
        for f in sorted(d.rglob("*")):
            m = PATRON.match(f.name)
            if m:
                rel = f.relative_to(proyecto)
                yield int(m.group(1)), rel.parent.as_posix(), f.name + ("/" if f.is_dir() else "")


def comprobar_proyecto(ruta):
    p = Path(ruta).expanduser().resolve()
    if not (p / "brief").is_dir() or not (p / "imagenes").is_dir() or not (p / "videos").is_dir():
        error(f"{p} no parece un proyecto de spot (faltan brief/, imagenes/ o videos/)")
    return p


def nuevo(a):
    nombre = slug(a.nombre)
    if not nombre:
        error("el nombre no puede quedar vacío")
    base = Path(a.ruta).expanduser().resolve() if a.ruta else Path.home() / "Desktop"
    if not base.is_dir():
        error(f"la carpeta {base} no existe")
    p = base / nombre
    if p.exists() and any(p.iterdir()):
        error(f"{p} ya existe y no está vacía; no se toca")
    for c in CARPETAS:
        (p / c).mkdir(parents=True, exist_ok=True)
    fecha = datetime.date.today().isoformat()
    for origen, destino in [("CLAUDE.md", "CLAUDE.md"), ("brief.md", "brief/brief.md")]:
        texto = (SKILL / "plantilla" / origen).read_text(encoding="utf-8")
        texto = texto.replace("{{NOMBRE}}", nombre).replace("{{FECHA}}", fecha).replace("{{SPOT}}", str(Path(__file__).resolve()))
        (p / destino).write_text(texto, encoding="utf-8")
    print(p)


def siguiente(a):
    p = comprobar_proyecto(a.proyecto)
    n = max((num for num, _, _ in numerados(p)), default=0) + 1
    if n > 999:
        error("se ha pasado de 999")
    if not a.palabras:
        print(f"{n:03d}")
        return
    s = slug(a.palabras)
    if not s:
        error("las palabras no pueden quedar vacías")
    partes = s.split("-")
    if len(partes) > 3:
        print(f"Aviso: {len(partes)} palabras; la regla es dos o tres", file=sys.stderr)
    print(f"{n:03d}-{s}")


def video(a):
    p = comprobar_proyecto(a.proyecto)
    palabras = slug(a.palabras)
    if not palabras:
        error("las palabras no pueden quedar vacías")
    refs = []
    for r in a.referencias:
        f = Path(r).expanduser()
        if not f.is_absolute() and (p / f).is_file():
            f = p / f
        if not f.is_file():
            error(f"no existe la referencia {r}; no se ha creado nada")
        refs.append(f.resolve())
    n = max((num for num, _, _ in numerados(p)), default=0) + 1
    if n > 999:
        error("se ha pasado de 999")
    nombre = f"{n:03d}-{palabras}"
    destino = p / "videos" / "generaciones" / nombre
    destino.mkdir(parents=True, exist_ok=False)
    cuenta = {}
    for i, f in enumerate(refs, 1):
        ext = f.suffix.lower()
        tipo = "Video" if ext in VIDEO else "Audio" if ext in AUDIO else "Image"
        cuenta[tipo] = cuenta.get(tipo, 0) + 1
        # El prefijo de número no se arrastra: dentro de la carpeta manda el orden de subida.
        base = slug(PATRON.sub("", f.stem)) or "referencia"
        copia = f"{i:02d}_{tipo}{cuenta[tipo]}_{base}{ext}"
        shutil.copy2(f, destino / copia)
        print(f"@{tipo}{cuenta[tipo]}  {copia}")
    print(destino.relative_to(p))


def aprobar(a):
    p = comprobar_proyecto(a.proyecto)
    f = Path(a.archivo).expanduser()
    if not f.is_absolute():
        f = (p / f) if (p / f).exists() else f.resolve()
    f = f.resolve()
    if not f.is_file():
        error(f"no existe {f}")
    try:
        rel = f.relative_to(p).as_posix()
    except ValueError:
        error("el archivo no está dentro del proyecto")
    if rel.startswith(("imagenes/generaciones/", "imagenes/intermedias/")):
        carpeta = "imagenes/finales"
    elif rel.startswith(("videos/generaciones/", "videos/intermedios/")):
        if f.suffix.lower() not in VIDEO:
            error("de una carpeta de vídeo solo se aprueba el vídeo, no sus referencias ni su prompt")
        carpeta = "videos/finales"
    else:
        error("solo se aprueba desde imagenes/generaciones/ o videos/generaciones/")
    destino = p / carpeta / f.name
    if destino.exists():
        error(f"ya existe {destino.relative_to(p)}; no se sobrescribe")
    destino.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(f, destino)
    print(destino.relative_to(p))


def estado(a):
    p = comprobar_proyecto(a.proyecto)
    grupos = {}
    for num, carpeta, nombre in numerados(p):
        grupos.setdefault(num, []).append(f"{carpeta}/{nombre}")
    if not grupos:
        print("Nada numerado todavía. Siguiente: 001")
        return
    for num in sorted(grupos):
        print(f"{num:03d}")
        for r in grupos[num]:
            print(f"  {r}")
    print(f"Siguiente: {max(grupos) + 1:03d}")


def main():
    ap = argparse.ArgumentParser(description="Proyecto de spot comercial")
    sub = ap.add_subparsers(dest="orden", required=True)
    s = sub.add_parser("nuevo"); s.add_argument("nombre"); s.add_argument("--ruta"); s.set_defaults(f=nuevo)
    s = sub.add_parser("siguiente"); s.add_argument("proyecto"); s.add_argument("palabras", nargs="?"); s.set_defaults(f=siguiente)
    s = sub.add_parser("video"); s.add_argument("proyecto"); s.add_argument("palabras"); s.add_argument("referencias", nargs="*"); s.set_defaults(f=video)
    s = sub.add_parser("aprobar"); s.add_argument("proyecto"); s.add_argument("archivo"); s.set_defaults(f=aprobar)
    s = sub.add_parser("estado"); s.add_argument("proyecto"); s.set_defaults(f=estado)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
