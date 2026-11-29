<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

# estilo-cinematografico

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**. Funciona para cualquier caso de uso de vídeo con IA, y funciona mucho mejor con AILAB: su formato de salida y sus comprobaciones están calibrados para Seedance 2.5 en AILAB, donde además puedes generar con la skill `ailab`. Es autocontenida: todo lo que necesita está dentro de su carpeta.

Director de cine para prompts de vídeo con IA. Versión 1.2.0.

> **EN:** A film director for AI video prompts (default target: Seedance 2.5). Give it a brief, a draft or a reference video; it returns a prompt written like a shooting document: blocking, optics fixed in degrees, camera with physical weight, motivated light, air density, physics, acting through observable cues, word-by-word dialogue and diegetic sound, in one of eight film looks. It also extends generated videos and reverse-engineers a reference video's language. It does not write scripts. Instructions are in Spanish; it answers in the user's language.

## Qué hace

Convierte una idea, un borrador o un vídeo de referencia en un prompt de Seedance 2.5 con dirección de cine real. La idea central: **el modelo es un motor de física, no un tablero de inspiración**. "Cinematic", "épico" u "8K" no dirigen nada; el look de cine sale de decisiones concretas:

- **Dónde está todo:** mapa del lugar, primer frame ocupado, eje y miradas.
- **Óptica y cámara:** campo de visión en grados con su resultado visible y su candado contra la deriva, altura, distancia y cuatro registros de cámara con causa física.
- **Luz y aire:** fuente, dirección, calidad, temperatura y dónde muere; bandas de color con su fuente; aire como densidad, nunca niebla sin causa.
- **Física:** masa, contacto, deformación, rebote y sombra; cámara lenta solo con desencadenante.
- **Actuación:** objetivo y táctica convertidos en 2 a 4 señales visibles; quien escucha también actúa.
- **Diálogo y sonido:** cada línea una vez, con hablante, idioma y forma de decirla; contrato de palabras; presupuesto de palabras por segundo; sonido diegético; pistas exactas o guía de voz.

Ocho looks: narrativo de gran formato (por defecto), anamórfico, documental 16 mm, noche urbana, spot de producto, moda editorial, acción y thriller, e intimista de ventana.

Cinco modos activos: **Crear**, **Convertir** un borrador, **Rápido** ("decide tú"), **Extender** un vídeo y **Replicar** el lenguaje de un vídeo de referencia. Para diagnóstico neutro o reparar un fallo tras generar, deriva a `refinar-prompt`.

## Valores por defecto

Una toma continua (cortes duros solo si los pides), look narrativo de gran formato, 16:9 (9:16 con composición vertical si es para Reels o TikTok), sonido solo diegético, **sin música y sin texto en pantalla**, diálogo en castellano de España y piel verdadera.

## Lo que no hace

No escribe guion ni diálogos: si le pasas tu texto, lo respeta literal. No hace estética de móvil (`estilo-ugc`), de compacta CCD (`estilo-amateur-ccd`) ni de testigo espontáneo (`estilo-espontaneo-viral`). No audita en neutro (`refinar-prompt`), no crea personajes (`personaje-consistente`) ni espacios (`entorno-consistente`) y no genera (`ailab`).

## En el sistema de AILAB

Es la pieza de estética de cine, antes de la auditoría:

```text
idea o borrador ─▶ estilo-cinematografico ─▶ refinar-prompt (auditar o reparar) ─▶ ailab (Seedance 2.5)
                       ▲                                                               │
   personaje-consistente (LEEME.md, hojas, voz)                           vídeo generado ┘─▶ estilo-cinematografico (Extender)
```

Con un personaje de `personaje-consistente`, lee su `LEEME.md` y respeta su modo de referencias (hojas o clip) y su método de voz (pangrama como guía, o pista de Seed Audio como pista exacta).

## Qué necesita de ti

1. La idea, tu borrador o un vídeo de referencia.
2. Las referencias en orden de subida y qué aporta cada una.
3. El guion exacto si alguien habla, o el audio si ya lo tienes.
4. Dónde se va a ver, la duración y si quieres cortes.

## Instalación

**Claude Code**

```bash
mkdir -p ~/.claude/skills
cp -R estilo-cinematografico ~/.claude/skills/
```

Reinicia la sesión y pídele "hazme un prompt de cine para esta escena", o invócala con `/estilo-cinematografico`.

**Claude (aplicación web o de escritorio)**

Sube `estilo-cinematografico.zip` en la sección de Skills de los ajustes. El zip contiene la carpeta con `SKILL.md` en su raíz.

**Otros agentes**

`SKILL.md` y `references/` son Markdown normal. Si tu herramienta no soporta skills, pega `SKILL.md` y `references/maestra.md` como instrucciones y deja que lea el resto de `references/` cuando lo necesite.

## Requisitos

Ninguno obligatorio. Con **Python 3** (solo biblioteca estándar) ejecuta `scripts/comprobar_prompt.py`, que atrapa por sí solo errores mecánicos: tiempos fuera de la rejilla, handles mal escritos, diálogo entre comillas o que no cabe, fps o resolución dentro del prompt, palabras vacías, huecos de plantilla y rayas largas. Para medir un audio, `scripts/medir_audio.py` necesita `ffmpeg` (y, opcional, `whisper` para los tiempos por palabra). Sin herramientas, la skill pide los datos. Nunca los inventa.

## Cómo se usa

- "Hazme un prompt de cine: una pareja discute en la cocina de noche" con el diálogo y las referencias.
- "Pasa este prompt a estética de película" y pegas tu borrador.
- "Decide tú" para el modo rápido.
- "Extiende este vídeo 6 segundos: ella sale por la puerta".
- "Quiero algo con el lenguaje de este anuncio, pero con mi producto" para replicar.

## Comprobación

```bash
python3 scripts/comprobar_prompt.py prompt.txt --duration 12
python3 scripts/comprobar_prompt.py prompt.txt --duration 17 --audio medicion.json
```

Casos de prueba en `evals/casos.md`.

## Contenido

```text
estilo-cinematografico/
├── SKILL.md                     entrada: manda leer la maestra
├── README.md                    este archivo
├── package.json
├── assets/AILL.png
├── scripts/
│   ├── comprobar_prompt.py      comprobación mecánica del prompt
│   └── medir_audio.py           medición de un audio
├── evals/                       casos de prueba y resultados de las pruebas
└── references/
    ├── maestra.md               la skill entera: modos, flujo, reglas y entregable
    ├── espina.md                qué va en cada sección y cómo se escribe
    ├── formato-salida.md        sintaxis de Seedance 2.5 y plantillas
    ├── looks.md                 los ocho looks
    ├── optica-y-camara.md
    ├── luz-y-atmosfera.md
    ├── accion-y-fisica.md
    ├── actuacion.md
    ├── dialogo-y-audio.md
    ├── referencias-y-continuidad.md
    ├── producto-y-marca.md
    ├── extension.md
    ├── replicar-referencia.md
    ├── registro-de-fallos.md
    └── ejemplo-completo.md
```

## Autoría

Creada por Marcos Gil para la comunidad de Ailendra Labs, como parte del sistema de producción audiovisual de AILAB. Integra el método de las bases de conocimiento de prompting de vídeo de AILAB (guía de Seedance 2.5, CineLabs y ActingLabs).
