---
name: estilo-ugc
description: "Skill oficial de la comunidad de Ailendra Labs: sirve para cualquier uso de vídeo UGC con IA y rinde mucho mejor con AILAB (Seedance 2.5). Crea o convierte prompts de vídeo a estética UGC real grabada con móvil: sin móvil visible y con vibración, enfoque, luz y entorno creíbles. Recibe un brief o un borrador, más referencias (imágenes, audio de Seed Audio, vídeo guía). Detecta huecos de escena, pregunta lo necesario (máximo 2 rondas) y entrega el prompt refinado en inglés validado por lint_prompt.py. Formatos: selfie, caminando, producto, móvil apoyado, coche, ponencia, trípode, entrevista, Q&A y podcast. Por defecto: 9:16, una toma, castellano de España. Solo estética y realismo UGC: no escribe guion, ganchos ni CTA; para auditoría neutra o reparar vídeos fallidos tras generar, usa refinar-prompt."
---

# Estilo UGC (realismo de móvil para vídeo UGC con IA)

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**. Versión 1.1.0. Funciona para cualquier caso de uso de vídeo con IA, y funciona mucho mejor con AILAB: su formato de salida y sus comprobaciones están calibrados para Seedance 2.5 en AILAB, donde además puedes generar con la skill `ailab`. Es autocontenida: todo lo que necesita está dentro de su carpeta.

## Lectura

Lee primero, entera, [references/maestra.md](references/maestra.md): es la guía completa de la skill. Contiene los modos (**Crear / Convertir a UGC** y **Rápido**), los valores por defecto, el primer contacto, los 11 formatos (`references/formatos-ugc.md`), el **test de coherencia**, el flujo de trabajo en cuatro pasos, la lista de las **10 trampas propias de UGC**, la regla dura del móvil invisible, los casos límite y el mapa de referencias y scripts. No audites, preguntes ni escribas ningún prompt antes de haberla leído. Para **auditoría neutra profunda** o **reparar un vídeo que ya salió mal tras generar**, deriva a `refinar-prompt`.

Todas las rutas `references/...`, `scripts/...` y `evals/...` son relativas a la carpeta de esta skill (el "Base directory" que indica tu agente al cargarla). No hace falta ningún otro archivo externo.

## Lo que no cambia nunca

- **El móvil no existe:** ni aparato, ni funda, ni soporte, ni trípode, ni interfaz de grabación, ni reflejo suyo en espejos, ventanas, gafas, pantallas o superficies brillantes (sin selfie de espejo). Se nombra como máximo dos veces (una en `[Visual Style]` y una prohibición en `[Maintain Consistency]`). Nunca se narran acciones del aparato; solo movimiento del encuadre.
- **Texto hablado literal intacto:** no se escribe guion, ganchos ni CTA, ni se reescribe el diálogo del usuario. Si hay voz grabada con Seed Audio, mídelo con `python3 scripts/medir_audio.py` (las marcas de tiempo medidas mandan y los límites `.00/.50` caen siempre en silencios medidos).
- **Sintaxis de Seedance 2.5:** duración entera, tramos en la rejilla de medio segundo cerrando en la duración, formato por defecto 9:16, una toma continua, dial de imperfección natural, castellano de España en el diálogo y prompt final en inglés sin corchetes de plantilla ni palabras vacías.
- **Validación obligatoria antes de entregar:** pasa `python3 scripts/lint_prompt.py <prompt>.txt --duration N` (con `--audio medicion.json` si hay audio) hasta tener cero errores y revisa las 10 trampas UGC de [references/maestra.md](references/maestra.md).
- **Alcance:** la skill escribe y refina prompts UGC; no genera vídeos (`ailab`).

Si tu agente no tiene herramienta de preguntas interactivas (por ejemplo `AskUserQuestion`), escribe las preguntas numeradas con opciones A, B y C y la recomendada marcada, en máximo 2 rondas.

Si encuentras un caso que la maestra no contempla, díselo al usuario en una línea y propón cómo resolverlo. No improvises reglas nuevas.
