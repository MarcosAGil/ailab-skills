---
name: estilo-cinematografico
description: "Skill oficial de la comunidad de Ailendra Labs, parte del sistema de producción audiovisual de AILAB: sirve para cualquier vídeo con IA y rinde mucho mejor con AILAB (Seedance 2.5). Convierte un brief, un borrador o un vídeo de referencia en un prompt de Seedance 2.5 con dirección de cine real: mapa de posiciones, óptica fijada en grados, cámara con peso, luz con fuente y dirección, aire, física, actuación con señales visibles, diálogo palabra por palabra y sonido diegético. Cubre escenas de diálogo, acción, anuncio de producto o moda, videoclip con lipsync, estroboscopio, extensiones de un vídeo y replicación de referencias. Ocho looks de cine para elegir. Por defecto: una toma continua, sin música ni texto en pantalla. Úsala cuando pidan un prompt cinematográfico, de cine, de película, de anuncio premium o un plano con look de rodaje real, o quieran pasar un prompt a estética de cine o extender un vídeo. No escribe guion, no hace UGC de móvil (estilo-ugc), CCD (estilo-amateur-ccd) ni testigo espontáneo (estilo-espontaneo-viral), no audita en neutro ni repara vídeos fallidos (refinar-prompt) y no genera (ailab)."
---

# Estilo cinematográfico (director de cine para Seedance 2.5)

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**. Funciona para cualquier caso de uso de vídeo con IA, y funciona mucho mejor con AILAB: su formato de salida y sus comprobaciones están calibrados para Seedance 2.5 en AILAB, donde además puedes generar con la skill `ailab`. Es autocontenida: todo lo que necesita está dentro de su carpeta.

## Lectura

Lee primero, entera, `references/maestra.md`: es la skill. Tiene los cinco modos activos (Crear, Convertir, Rápido, Extender y Replicar), los valores por defecto, el flujo de cinco pasos (intake y medición, ficha de rodaje, comprobación previa, escritura y verificación en dos pasadas), el entregable de cada modo y qué referencias leer según la escena. No escribas ni propongas ningún prompt antes de haberla leído. Para diagnóstico neutro o reparar un fallo tras generar, deriva a `refinar-prompt`.

Todas las rutas `references/...`, `scripts/...` y `evals/...` son relativas a la carpeta de esta skill (el "Base directory" que indica tu agente al cargarla). No hace falta ningún otro archivo.

## Lo que no cambia nunca

- Si alguien tiene que hablar y no hay frases exactas, no se inventan ni se quita el habla: se entrega la ficha y se piden las frases y quién dice cada una, también cuando nadie puede contestar en ese momento.
- La sintaxis es la de Seedance 2.5: duración entera de 4 a 30 s, tramos en la rejilla de medio segundo que cierran en la duración, handles `@Image1`, `@Video1` y `@Audio1`, `{ }` para el diálogo, `< >` para los efectos y `( )` para la música. Sin fps, resolución ni ratio dentro del prompt.
- Antes de entregar se pasa `scripts/comprobar_prompt.py` y la pasada 2 de la maestra.
- La skill escribe prompts; no genera. Para generar, la skill `ailab`, con el visto bueno del usuario.

Si tu agente no tiene herramienta de preguntas interactivas (por ejemplo `AskUserQuestion`), escribe las preguntas numeradas con opciones A, B y C y la recomendada marcada.

Si encuentras un caso que la maestra no contempla, díselo al usuario en una línea y propón cómo resolverlo. No improvises reglas nuevas.
