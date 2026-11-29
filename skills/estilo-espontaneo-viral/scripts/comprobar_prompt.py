#!/usr/bin/env python3
"""Comprobación mecánica universal de prompts de Seedance 2.5 con perfiles por estética.

Uso:
    python3 comprobar_prompt.py prompt.txt [--style neutro] [--duration 12] [--audio medicion.json] [--lite]

Perfiles (--style):
    neutro     (por defecto) Reglas universales de formato, rejilla, handles, diálogo y tamaño.
    cine       Añade comprobaciones de óptica, dirección de luz, atmósfera, equipo y marcas.
    spot       Igual que cine, orientado a anuncios comerciales y producto.
    ugc        Añade comprobaciones de móvil invisible y acciones del aparato.
    ccd        Añade comprobaciones de compacta CCD (sin zoom, sin móvil como cámara, uso de cut).
    espontaneo Añade comprobaciones de testigo espontáneo (sin cut en ningún sentido, sin trípode).

Devuelve código 1 si hay errores. Solo biblioteca estándar.
"""
import argparse, json, math, re, sys

HEADS = (
    "Generation Goal", "Critical", "Continuity", "Reference Mapping",
    "Characters", "Props", "Scene", "Audio Reference",
    "Visual Style", "Lighting", "Camera", "Maintain Consistency", "Audio",
)
TIMED = re.compile(r"^\[(Stage|Shot) (\d+)\s*\|\s*([0-9]+(?:\.[0-9]+)?)\s*-\s*([0-9]+(?:\.[0-9]+)?)\s*s\]\s*$", re.M)
HEAD = re.compile(r"^\[(%s)\]\s*$" % "|".join(re.escape(h) for h in HEADS))
LIMITS = {"Image": 30, "Video": 10, "Audio": 10}
ROLE = re.compile(
    r"corresponds to|defines|references|first frame|last frame|keyframe|black video|sole authority|"
    r"source video|use only|use ONLY|loose|exact (?:final )?(?:audio )?track|soundtrack|ignore",
    re.I,
)
EMPTY_ERR = (
    "masterpiece", "8k", "4k", "award-winning", "award winning", "best quality", "trending on",
    "ultra realistic", "ultra-realistic", "hyperrealistic", "hyper-realistic", "hyper realistic",
)
EMPTY_WARN = ("beautiful", "stunning", "gorgeous", "breathtaking", "epic", "perfect", "premium", "luxurious", "high-end")
PLATFORMS = ("seedance", "higgsfield", "ailab", "kling", "sora", "veo 3", "midjourney", "runway", "hailuo")
GEAR = (
    "softbox", "kino flo", "skypanel", "aputure", "fresnel", "hmi", "led panel", "ring light", "ringlight",
    "octabox", "beauty dish", "c-stand", "light stand", "boom mic", "camera rig", "gimbal operator",
)
BRANDS = (
    "arri", "alexa", "red komodo", "red v-raptor", "cooke", "zeiss", "panavision", "kodak", "vision3",
    "portra", "fujifilm", "eterna", "sony venice", "blackmagic",
)
NEG_CTX = re.compile(r"\b(no|never|not|without|don't|do not)\b[^.\n;]{0,40}$", re.I)


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, msg, line=None):
        self.items.append((level, msg, line))

    def show(self):
        n_err = sum(1 for i in self.items if i[0] == "ERROR")
        n_warn = sum(1 for i in self.items if i[0] == "AVISO")
        for lvl, msg, line in self.items:
            loc = f" (línea {line})" if line else ""
            print(f"[{lvl}] {msg}{loc}")
        print(f"\n{n_err} errores, {n_warn} avisos")
        return 1 if n_err else 0


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def on_grid(t):
    return abs(t * 2 - round(t * 2)) < 1e-6


def outside_braces(text):
    return re.sub(r"\{[^{}]*\}", lambda m: " " * len(m.group(0)), text)


def is_negated(low, start, window=45):
    return bool(NEG_CTX.search(low[max(0, start - window):start]))


def main():
    ap = argparse.ArgumentParser(description="Comprobación mecánica universal de prompts (Seedance 2.5).")
    ap.add_argument("prompt", help="archivo .txt con el prompt (solo el contenido del bloque de código)")
    ap.add_argument(
        "--style",
        choices=("neutro", "cine", "spot", "ugc", "ccd", "espontaneo"),
        default="espontaneo",
        help="perfil de reglas específicas de estética (por defecto: neutro)",
    )
    ap.add_argument("--duration", type=float, help="duración configurada en segundos enteros (4 a 30)")
    ap.add_argument("--audio", help="medición JSON de scripts/medir_audio.py (pista exacta)")
    ap.add_argument("--lite", action="store_true", help="aplica el tope de 15.000 caracteres de Seedance 2.5 Lite")
    a = ap.parse_args()
    text = open(a.prompt, encoding="utf-8").read()
    bare = outside_braces(text)
    low = bare.lower()
    rep = Report()
    audio = json.load(open(a.audio, encoding="utf-8")) if a.audio else None

    # 1. Caracteres prohibidos
    for m in re.finditer(chr(0x2014), text):
        rep.add("ERROR", "Hay una raya larga (U+2014). Usa dos puntos, comas o paréntesis.", line_of(text, m.start()))
    for m in re.finditer(chr(0x2013), text):
        rep.add("AVISO", "Hay una raya media (U+2013). En los tramos usa el guion normal: 0.00-3.50s.", line_of(text, m.start()))

    # 2. Encabezados y huecos de plantilla
    seen_heads = []
    for i, line in enumerate(text.split("\n"), 1):
        s = line.strip()
        if HEAD.match(s) or TIMED.match(s):
            seen_heads.append(s)
            continue
        if re.match(r"^\[(Stage|Shot)\s*\d+\s*(\]|\|)", s):
            rep.add("ERROR", f"Cabecera de tramo mal escrita: {s}. Formato: [Stage 1 | 0.00-4.00s], con guion normal y tiempos en la rejilla.", i)
            continue
        if s.startswith("[") and s.endswith("]") and "] " not in s and len(s) < 60:
            rep.add("ERROR", f"Encabezado desconocido o hueco de plantilla: {s}", i)
            continue
        for m in re.finditer(r"\[[^\]]*\]", re.sub(r"\{[^{}]*\}", "", line)):
            rep.add("ERROR", f"Hueco de plantilla sin rellenar: {m.group(0)}", i)
        for m in re.finditer(r"<[A-Z][A-Za-z ]{0,25}>|\{\{[^}]*\}\}|\bTODO\b|\bTBD\b|\bXXX\b", line):
            if not m.group(0).startswith("<") or m.group(0)[1:-1].isupper():
                rep.add("ERROR", f"Marcador sin rellenar: {m.group(0)}", i)
    if not seen_heads:
        rep.add("AVISO", "No hay encabezados entre corchetes. El perfil usa [Generation Goal], [Stage N | a-bs]...")
    counts = {}
    for h in seen_heads:
        if HEAD.match(h):
            counts[h] = counts.get(h, 0) + 1
    for h, c in counts.items():
        if c > 1:
            rep.add("ERROR", f"El encabezado {h} aparece {c} veces. Cada sección va una sola vez.")

    # 3. Duración y tramos
    dur = a.duration
    if dur is None:
        m = re.search(r"(\d+(?:\.\d+)?)[- ]second", text)
        dur = float(m.group(1)) if m else None
    if dur is not None:
        if dur != int(dur):
            rep.add("ERROR", f"La duración {dur} no es un número entero de segundos.")
        elif not 4 <= dur <= 30:
            rep.add("ERROR", f"La duración {int(dur)} s está fuera del rango de Seedance 2.5 (4 a 30 s).")
    timed = [(m.group(1), int(m.group(2)), float(m.group(3)), float(m.group(4)), m.start(), m.end()) for m in TIMED.finditer(text)]
    kinds = {k for k, *_ in timed}
    if len(kinds) > 1:
        rep.add("ERROR", "Se mezclan [Stage N] y [Shot N]. Una toma continua usa Stage; una secuencia con cortes usa Shot.")
    prev = None
    expected = 1
    for kind, n, s, e, _, _ in timed:
        if n != expected:
            rep.add("ERROR", f"{kind} {n}: la numeración no es consecutiva (se esperaba {expected}).")
        expected = n + 1
        for t, name in ((s, "inicio"), (e, "fin")):
            if not on_grid(t):
                rep.add("ERROR", f"{kind} {n}: el {name} {t} no cae en la rejilla .00/.50.")
        if e - s < 1.0 - 1e-6:
            rep.add("ERROR", f"{kind} {n}: dura {e - s:.2f} s. El mínimo es 1,00 s.")
        if prev is None and s != 0:
            rep.add("ERROR", f"El primer tramo debe empezar en 0.00 (empieza en {s}).")
        if prev is not None and abs(s - prev) > 1e-6:
            rep.add("ERROR", f"{kind} {n}: no es consecutivo (el anterior acaba en {prev} y este empieza en {s}).")
        prev = e
    if timed and dur is not None and abs(timed[-1][3] - dur) > 1e-6:
        rep.add("ERROR", f"El último tramo acaba en {timed[-1][3]} y la duración es {dur:g} s.")
    if timed and dur is None:
        rep.add("AVISO", "No sé la duración: pásala con --duration o escribe «A N-second ...» en [Generation Goal].")
    body = {}
    for idx, (kind, n, s, e, _, end) in enumerate(timed):
        stop = timed[idx + 1][4] if idx + 1 < len(timed) else None
        if stop is None:
            nxt = re.search(r"^\[(?:%s)\]\s*$" % "|".join(re.escape(h) for h in HEADS), text[end:], re.M)
            stop = end + nxt.start() if nxt else len(text)
        body[(kind, n)] = (s, e, text[end:stop])
    if kinds == {"Shot"} and len(timed) > 1 and not re.search(r"hard cut|smash cut|match cut|cut to", low):
        rep.add("AVISO", "Hay varios [Shot] pero no se declara el tipo de corte (Hard cut...).")
    if kinds == {"Stage"} and re.search(r"\bhard cut\b", low) and not re.search(r"no (?:hard )?cuts?|without (?:a )?cut", low):
        if a.style not in ("ccd",):  # en ccd "Hard cut exactly with the end" es el out-point validado
            rep.add("AVISO", "Hay un corte dentro de una toma continua por stages. Si hay cortes, usa [Shot N].")

    # 4. Marcas de tiempo dentro del texto
    inline = []
    for m in re.finditer(r"(?<![\w.|])(\d{1,2}\.\d{1,2})\s*(?:-\s*(\d{1,2}\.\d{1,2})\s*)?(?:s\b|seconds?\b)", bare):
        if TIMED.match(text[text.rfind("\n", 0, m.start()) + 1:text.find("\n", m.end()) if text.find("\n", m.end()) >= 0 else len(text)].strip()):
            continue
        inline.append(m)
        for g in (m.group(1), m.group(2)):
            if g and not on_grid(float(g)):
                rep.add("ERROR", f"La marca de tiempo {g} no cae en la rejilla .00/.50.", line_of(text, m.start()))
    for m in re.finditer(r"\bat (\d+(?:\.\d+)?) seconds?\b", bare, re.I):
        inline.append(m)
    if len(inline) > 3:
        rep.add("AVISO", f"Hay {len(inline)} marcas de tiempo dentro del texto. Resérvalas para 1 a 3 momentos críticos; el resto lo llevan los tramos.")

    # 5. Referencias y handles
    for m in re.finditer(r"@(image|video|audio)\s*(\d+)", text):
        rep.add("ERROR", f"Handle en minúscula: {m.group(0)}. Escribe @Image1, @Video1, @Audio1.", line_of(text, m.start()))
    for m in re.finditer(r"@(Image|Video|Audio)\s+(\d+)", text):
        rep.add("ERROR", f"Handle con espacio: {m.group(0)}. Escribe @{m.group(1)}{m.group(2)}.", line_of(text, m.start()))
    for m in re.finditer(r"@(?!(?:Image|Video|Audio)\d)(img|pic|vid|aud|element|ref)\w*", text, re.I):
        rep.add("ERROR", f"Handle no canónico: {m.group(0)}. En AILAB son @ImageN, @VideoN y @AudioN.", line_of(text, m.start()))
    handles = {}
    for m in re.finditer(r"@(Image|Video|Audio)(\d+)\b", text):
        handles.setdefault(m.group(1), set()).add(int(m.group(2)))
    total = 0
    for kind, nums in handles.items():
        total += len(nums)
        if max(nums) > LIMITS[kind]:
            rep.add("ERROR", f"@{kind}{max(nums)}: Seedance 2.5 admite hasta {LIMITS[kind]} {kind.lower()}s.")
        missing = sorted(set(range(1, max(nums) + 1)) - nums)
        if missing:
            rep.add("AVISO", f"Faltan @{kind}{', @'.join(kind + str(x) for x in missing)} en el prompt: todo adjunto aparece con su rol (y la numeración va por orden de subida).")
        for n in sorted(nums):
            tag = f"@{kind}{n}"
            lines = [ln for ln in text.split("\n") if re.search(re.escape(tag) + r"\b", ln)]
            if not any(ROLE.search(ln) for ln in lines):
                rep.add("AVISO", f"{tag} aparece sin una línea de rol (qué aporta y qué no se hereda).")
    if total > 50:
        rep.add("ERROR", f"Hay {total} referencias. El máximo de Seedance 2.5 es 50 materiales.")

    # 6. Diálogo y palabras
    for m in re.finditer(r"\b(says|said|asks|replies|whispers|shouts|murmurs|answers|calls out|mutters|sings)\b[^.\n{]{0,40}?[:,]?\s*[\"“«]", bare, re.I):
        rep.add("ERROR", f"Diálogo entre comillas: «{m.group(0)[:50]}». El diálogo va entre llaves {{ }}.", line_of(text, m.start()))
    frags = [(m.group(1), m.start()) for m in re.finditer(r"\{([^{}]+)\}", text)]
    if frags and not re.search(r"dialogue language", low):
        rep.add("AVISO", "Hay diálogo pero no aparece «Dialogue language:» con idioma y variedad.")
    reps = {}
    for f, _ in frags:
        k = re.sub(r"\W+", " ", f.lower()).strip()
        reps[k] = reps.get(k, 0) + 1
    for k, c in reps.items():
        if c > 1:
            rep.add("AVISO", f"La frase «{k[:40]}» va {c} veces entre llaves. Cada línea se escribe una sola vez, en su tramo, o el modelo puede decirla dos veces.")
    exact = re.search(r"sole authority|exact (?:final )?(?:audio )?track|exact final soundtrack|timing master", low)
    words = sum(len(re.findall(r"[\w'’]+", f)) for f, _ in frags)
    if frags and dur and not exact:
        rate = words / dur
        if rate > 3.0:
            rep.add("ERROR", f"Hay {words} palabras de diálogo en {dur:g} s ({rate:.1f} por segundo). No cabe: el habla natural va a 2,5-3 por segundo. Divide o recorta con el usuario.")
        elif rate > 2.6:
            rep.add("AVISO", f"{words} palabras en {dur:g} s ({rate:.1f} por segundo): queda poco margen para reacciones y silencios.")
        for (kind, n), (s, e, txt) in body.items():
            w = sum(len(re.findall(r"[\w'’]+", f)) for f in re.findall(r"\{([^{}]+)\}", txt))
            if w and w / (e - s) > 3.2:
                rep.add("AVISO", f"{kind} {n}: {w} palabras en {e - s:g} s. Ese tramo va comprimido.")

    m = re.search(r"exactly (\d+|one|two|three|four|five|six|seven|eight) braced lines?", low)
    if m:
        nums = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8}
        n_decl = int(m.group(1)) if m.group(1).isdigit() else nums[m.group(1)]
        if n_decl != len(frags):
            rep.add("ERROR", f"El contrato dice {n_decl} líneas entre llaves y hay {len(frags)}. Cuadra el contrato SPOKEN WORDS con el diálogo.", line_of(text, m.start()))
    elif len(frags) >= 3 and a.style in ("cine", "spot", "neutro"):
        rep.add("AVISO", f"Hay {len(frags)} líneas de diálogo sin contrato de palabras (SPOKEN WORDS: exactly N braced lines... en [Critical]).")
    crit = re.search(r"^\[Critical\]\s*$(.*?)(?=^\[)", text, re.M | re.S)
    if crit:
        items = [ln for ln in crit.group(1).split("\n") if re.match(r"\s*\d+[.)]\s", ln)]
        if len(items) > 4:
            rep.add("AVISO", f"[Critical] tiene {len(items)} bloqueos. Máximo 4: los demás van en el tramo donde surge el riesgo.")

    # 7. Palabras vacías, parámetros técnicos y plataformas
    for word in EMPTY_ERR:
        for m in re.finditer(r"(?<![\w-])%s(?![\w-])" % re.escape(word), low):
            rep.add("ERROR", f"Palabra vacía: «{word}». Describe el resultado visible.", line_of(text, m.start()))
    for word in EMPTY_WARN:
        for m in re.finditer(r"\b%s\b" % word, low):
            if not is_negated(low, m.start(), 25):
                rep.add("AVISO", f"Adjetivo de prestigio: «{word}». Cámbialo por algo que se vea.", line_of(text, m.start()))
    c = len(re.findall(r"\bcinematic\b", low))
    if c > 2:
        rep.add("AVISO", f"«cinematic» aparece {c} veces. La palabra no dirige nada: el look lo dan óptica, luz, textura y cadencia.")
    for m in re.finditer(r"(?<![\d.:])\b(\d{1,2}):(\d{1,2})\b(?![\d:])", bare):
        if a.style in ("cine", "spot", "neutro"):
            rep.add("ERROR", f"Ratio dentro del prompt: {m.group(0)}. El ratio va fuera del bloque.", line_of(text, m.start()))
        else:
            rep.add("AVISO", f"Ratio dentro del prompt: {m.group(0)}. En Seedance 2.5 conviene dejar el ratio fuera del bloque.", line_of(text, m.start()))
    for m in re.finditer(r"\b\d{3,4}p\b|\b\d{2,3}\s?fps\b|frames per second|\bfps\b", low):
        rep.add("ERROR", f"Resolución o fps dentro del prompt: «{m.group(0)}». Se configuran fuera; describe la cadencia por su resultado.", line_of(text, m.start()))
    for word in PLATFORMS:
        for m in re.finditer(r"\b%s\b" % re.escape(word), low):
            rep.add("ERROR", f"Nombre de plataforma o modelo dentro del prompt: «{word}».", line_of(text, m.start()))
    for m in re.finditer(r"\b(maybe|perhaps|possibly|might|could be|or so)\b", low):
        rep.add("AVISO", f"Ambigüedad: «{m.group(0)}». Una instrucción definitiva por cosa.", line_of(text, m.start()))

    # 8. Negativas, texto, música y referencias a otros prompts
    for m in re.finditer(r"^\s*(negative prompt|negatives?|avoid)\s*:", low, re.M):
        rep.add("ERROR", "Bloque de negativas. Las prohibiciones van junto a lo que protegen, en su tramo.", line_of(text, m.start()))
    for m in re.finditer(r"[^.\n]+", low):
        if len(re.findall(r"\bno\b", m.group(0))) > 10:
            rep.add("AVISO", "Una frase con más de 10 «no». Deja solo los fallos probables de esta escena.", line_of(text, m.start()))
    if not re.search(r"subtitle|caption|on-screen text|on screen text|no text", low):
        rep.add("AVISO", "No hay bloqueo de texto en pantalla (No subtitles, no captions, no on-screen text).")
    music_rx = r"\([^()]*\b(music|piano|score|song|strings|drums?|guitar|synth|melody|instrumental|beat|bass|choir|orchestra)\b[^()]*\)"
    if not re.search(music_rx, text, re.I) and not re.search(r"\bno music\b|\bno score\b|music[^.\n]{0,40}\bnone\b", low):
        rep.add("AVISO", "No se dice nada de la música. Si no hay, escribe «No music» en [Maintain Consistency].")
    for m in re.finditer(r"\b(as above|same as before|as before|previous (?:prompt|clip|video|generation)|in the last (?:clip|video)|scene \d+)\b", low):
        rep.add("AVISO", f"«{m.group(0)}»: el modelo no ve otros prompts. Escribe el dato entero aquí.", line_of(text, m.start()))

    # 9. Movimientos opuestos, sin llegada, silencios sin trabajo y orden de @handles
    if timed:
        first_timed = min(x[4] for x in timed)
        for m in re.finditer(r"@(Image|Video|Audio)(\d+)\b", text):
            tag = m.group(0)
            if text.find(tag) == m.start() and m.start() > first_timed:
                rep.add("AVISO", f"{tag} aparece por primera vez dentro de un tramo. Preséntalo con su papel en las secciones de arriba ([Characters], [Props], [Scene]...) antes de usarlo.", line_of(text, m.start()))
    CAM = r"\b(camera|dolly|crane|drone|pedestal|zoom|lens|gimbal|the frame)\b"
    OPP = (
        (r"push(?:es)?[- ]in|dolly(?:ies)? in|moves? closer|zooms? in", r"pull(?:s)? (?:back|out)|dolly(?:ies)? out|backs? away|zooms? out", "se acerca y se aleja"),
        (r"cranes? up|rises|ascends|lifts? up", r"cranes? down|descends|lowers|drops down", "sube y baja"),
    )
    for (kind, n), (s, e, txt) in body.items():
        tb = outside_braces(txt).lower()
        sents = [x for x in re.split(r"(?<=[.;])\s+", tb) if re.search(CAM, x)]

        def hit(rx):
            for x in sents:
                for mm in re.finditer(rx, x):
                    if not re.search(r"\b(no|never|not|without)\b[^.]{0,20}$", x[:mm.start()]):
                        return True
            return False

        for a_rx, b_rx, name in OPP:
            if hit(a_rx) and hit(b_rx):
                rep.add("AVISO", f"{kind} {n}: la cámara {name} en el mismo tramo. Dos movimientos opuestos van en tramos distintos.")
        w = sum(len(re.findall(r"[\w'’]+", f)) for f in re.findall(r"\{([^{}]+)\}", txt))
        if w and not exact:
            spare = (e - s) - (w / 2.5 + 1.0)
            if spare > 2.0 and not re.search(r"lips (?:stay|remain|rest)|mouth (?:stays|remains)|closed and still|silence|pause", tb):
                rep.add("AVISO", f"{kind} {n}: {w} palabras en {e - s:g} s dejan unos {spare:.1f} s sin decir qué pasa con las bocas. Da trabajo al silencio y estado de boca a cada cara, o acorta el tramo.")
    for m in re.finditer(r"\b(drifts? (?:through|across|into)|floats? (?:across|through)|gradually becomes|slowly becomes|morphs? into|transforms? into|dissolves? into)\b", low):
        if not is_negated(low, m.start(), 40):
            rep.add("AVISO", f"«{m.group(0)}»: un movimiento o un cambio sin llegada. Di dónde acaba y cuándo.", line_of(text, m.start()))

    # 10. Reglas específicas por perfil (--style)
    if a.style in ("cine", "spot"):
        for m in re.finditer(r"180[- ]degree shutter|1/48|shutter angle|f/\d|t/\d|\biso \d+", low):
            rep.add("AVISO", f"Dato técnico de cámara: «{m.group(0)}». Describe el resultado visible (desenfoque de movimiento, profundidad de campo).", line_of(text, m.start()))
        for word in GEAR:
            for m in re.finditer(r"\b%s\b" % re.escape(word), low):
                rep.add("AVISO", f"Equipo de rodaje nombrado: «{word}». Describe la luz por dirección, calidad y temperatura; el equipo puede aparecer en cuadro.", line_of(text, m.start()))
        for word in BRANDS:
            for m in re.finditer(r"\b%s\b" % re.escape(word), low):
                rep.add("AVISO", f"Marca de cámara, óptica o película: «{word}». Describe el resultado (grano, caída de foco, color), no la marca.", line_of(text, m.start()))
        for m in re.finditer(r"\b(looks like|lookalike|look-alike|resembles|celebrity|famous (?:actor|actress|singer|person))\b", low):
            rep.add("AVISO", f"«{m.group(0)}»: nunca se describe a alguien por un famoso. Rasgos concretos o una referencia con handle.", line_of(text, m.start()))
        for m in re.finditer(r"\b(?:is|looks|seems|feels|becomes|gets|appears)\s+(?:very\s+|deeply\s+|visibly\s+)?(nervous|sad|angry|shocked|happy|scared|afraid|emotional|furious|heartbroken|anxious|excited|upset|devastated|confident)\b", low):
            rep.add("AVISO", f"Etiqueta de emoción: «{m.group(0)}». Escribe 2 a 4 señales visibles (ojos, boca, manos, respiración).", line_of(text, m.start()))
        for m in re.finditer(r"\b(camera shake|shaky|shake|jitter|jittery|wobble)\b", low):
            if not is_negated(low, m.start(), 25):
                rep.add("AVISO", f"«{m.group(0)}»: el modelo lo convierte en temblor digital. Describe la causa física (respiración, pasos, impactos).", line_of(text, m.start()))
        if re.search(r"\b\d{2,3}\s?mm\b", low) and not re.search(r"\d{1,3}\s?(?:°|degree)", text, re.I):
            rep.add("AVISO", "Óptica solo en milímetros. Escribe el campo de visión en grados y su resultado visible.")
        if re.search(r"slow[- ]motion|speed ramp|slow-mo|slowmo|suspended time", low):
            if not re.search(r"real[- ]time|normal speed|returns? to", low):
                rep.add("AVISO", "Hay cámara lenta pero no se dice cuándo vuelve a tiempo real.")
            if not re.search(r"exact instant|the instant|at the moment of|on impact|on contact", low):
                rep.add("AVISO", "La cámara lenta no está atada a un disparador físico (the exact instant ...).")
        if not re.search(r"\d{1,3}\s?(?:°|degree)", text, re.I) and not re.search(r"telephoto|wide-angle|wide angle|normal perspective|long lens|short-telephoto", low):
            rep.add("AVISO", "No se fija la óptica (campo de visión o carácter: angular, normal, tele).")
        if not re.search(r"camera-left|camera-right|screen-left|screen-right|from behind|from above|from high|from below|from the left|from the right|backlit|side light|overhead|low-angle sun|from the window|frontal", low):
            rep.add("AVISO", "La luz no tiene dirección (camera-left, from behind, from the window...).")
        for m in re.finditer(r"\b(fog|mist|haze|god rays|volumetric|light shafts|smoke)\b", low):
            if not is_negated(low, m.start(), 30):
                rep.add("AVISO", f"«{m.group(0)}»: el aire se describe como densidad; un vapor visible necesita una fuente en cuadro.", line_of(text, m.start()))

    if a.style == "ccd":
        for m in re.finditer(r"\b(zooms? in|zooms? out|digital zoom|optical zoom|crash zoom|punch[- ]in)\b", low):
            if not is_negated(low, m.start(), 35):
                rep.add("ERROR", f"[CCD] Zoom prohibido en estética CCD: «{m.group(0)}». Acercarse es físico andando.", line_of(text, m.start()))
        for m in re.finditer(r"\b(phone footage|smartphone camera|iphone camera|recorded on (?:a )?(?:phone|smartphone|iphone)|shot on (?:a )?(?:phone|smartphone|iphone))\b", low):
            if not is_negated(low, m.start(), 35):
                rep.add("ERROR", f"[CCD] Aparato equivocado: «{m.group(0)}». En CCD la cámara es una compacta digital de los 2000, nunca un móvil.", line_of(text, m.start()))
        for m in re.finditer(r"\bcuts?\b", low):
            ctx = low[max(0, m.start() - 12):min(len(low), m.end() + 12)]
            if not re.search(r"hard cut|cut off|out-point|only cut is", ctx):
                rep.add("AVISO", f"[CCD] Uso arriesgado de «cut» («{ctx.strip()}»). Fuera de Hard cut final o cut off, evita la palabra cut.", line_of(text, m.start()))

    if a.style == "espontaneo":
        for m in re.finditer(r"\bcuts?\b", low):
            rep.add("ERROR", f"[Espontáneo] La palabra «{m.group(0)}» está prohibida en cualquier sentido (incluso no cuts). Usa «Same continuous take.» o final abrupto.", line_of(text, m.start()))
        for m in re.finditer(r"\b(tripod|locked[- ]off|gimbal[- ]stabilised|gimbal smoothness)\b", low):
            if not is_negated(low, m.start(), 35):
                rep.add("ERROR", f"[Espontáneo] Soporte prohibido: «{m.group(0)}». La cámara siempre va en mano.", line_of(text, m.start()))

    if a.style == "ugc":
        for m in re.finditer(r"\b(lifts?|raises?|lowers?|holds?|points?|tilts?|rotates?|turns?)\s+(?:the\s+|his\s+|her\s+)?(phone|smartphone|cellphone|iphone)\b|\bopens?\s+the\s+zoom\b", low):
            if not is_negated(low, m.start(), 30):
                rep.add("ERROR", f"[UGC] Acción del aparato narrada: «{m.group(0)}». Describe el movimiento del encuadre (the frame rises), no del móvil.", line_of(text, m.start()))
        phone_hits = len(re.findall(r"\b(phone|smartphone|cellphone|iphone)\b", low))
        if phone_hits > 2:
            rep.add("AVISO", f"[UGC] Se nombra el teléfono {phone_hits} veces. Máximo 2 (una en Visual Style y una prohibición en Maintain Consistency) para no dibujarlo en cuadro.")

    # 11. Pista exacta medida
    if audio:
        ad = audio.get("duration")
        if ad and dur and abs(math.ceil(ad - 0.02) - dur) > 0:
            rep.add("ERROR", f"El audio mide {ad:.2f} s y la duración es {dur:g} s. Con pista exacta la duración la marca el audio (segundos enteros).")
        sil = audio.get("silences", [])
        for (kind, n), (s, e, _) in body.items():
            if dur and abs(e - dur) < 1e-6:
                continue
            if sil and not any(x["start"] - 0.15 <= e <= x["end"] + 0.15 for x in sil):
                rep.add("AVISO", f"{kind} {n} termina en {e} s y ahí el audio no tiene una pausa. Mueve el límite a un silencio medido.")

    # 12. Tamaño
    n_chars = len(text)
    n_words = len(re.findall(r"\w+", text))
    if n_chars > 30000:
        rep.add("ERROR", f"El prompt tiene {n_chars} caracteres. El tope de Seedance 2.5 es 30.000.")
    elif n_chars > 15000:
        rep.add("ERROR" if a.lite else "AVISO", f"El prompt tiene {n_chars} caracteres: pasa del tope de 15.000 de la versión Lite.")
    if n_words > 2000:
        rep.add("AVISO", f"El prompt tiene {n_words} palabras. Por encima de unas 2.000 suele haber datos repetidos o frases que no producen nada: recorta lo que no cambia un píxel o un sonido.")
    print(f"Perfil: {a.style} | Tamaño: {n_chars} caracteres, {n_words} palabras, {words} palabras de diálogo, {len(timed)} tramos.")
    sys.exit(rep.show())


if __name__ == "__main__":
    main()
