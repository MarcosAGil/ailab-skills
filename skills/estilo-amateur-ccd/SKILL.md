---
name: estilo-amateur-ccd
description: "Skill oficial de la comunidad de Ailendra Labs: sirve para cualquier uso de Seedance 2.5 y rinde mucho mejor con AILAB. Crea o refina un prompt de vídeo a la estética amateur de compacta digital CCD de los 2000: operador humano con reflejos limitados, handheld que bota y llega tarde, movimientos anclados a palabras, autofoco y exposición contados, piel con poros, grano, luz de cámara constante, micro integrado y dirección total de cada persona (mirada, manos, gestos, oyentes activos). Salida en formato Seedance 2.5 validada con scripts/comprobar_prompt.py. Úsala para \"estética 2000\", \"cámara amateur u orgánica\" o \"que parezca grabado con una cámara vieja\". Para auditoría neutra o reparar un vídeo fallido tras generar, usa refinar-prompt. No sirve para edición conservadora, Genjutsu o motion graphics."
---

# Estilo amateur CCD de los 2000

> **Skill oficial de la comunidad de Ailendra Labs.** Versión 1.1.0. Funciona para cualquier caso de uso de vídeo con IA, y funciona mucho mejor con AILAB: su formato de salida y sus comprobaciones están calibrados para Seedance 2.5 en AILAB, donde además puedes generar con la skill `ailab`. Es autocontenida: todo lo que necesita está dentro de su carpeta.

## Lectura

Lee la maestra, entera, incluidos los anexos de frases y ejemplos: `references/maestra.md`.

Las guías que necesita están en `references/`: `guia-seedance-2-5.md` (autoridad de formato), `ejemplos-seedance-2-5.md`, `actinglabs.md`, `camera-movement.md` y `cinelabs.md`. Léelas solo si hace falta profundizar.

Aplica su procedimiento (Pasos 0 a 12), las **10 trampas propias de estética CCD**, la plantilla de salida y el comprobador mecánico `python3 scripts/comprobar_prompt.py <archivo>.txt --style ccd --duration N`. Entrega solo lo que define "Output esperado".

El núcleo del estilo (compacta de los 2000, operador humano, mapa de cámara, eventos de lente, dirección de personas, micro integrado, corte seco) no se toca. Para auditoría neutra profunda o reparar un vídeo fallido tras generar, deriva a `refinar-prompt`.

Todas las rutas `references/...` y `scripts/...` son relativas a la carpeta de esta skill (el "Base directory" que indica tu agente al cargarla). No hace falta ningún otro archivo.

Si tu agente no tiene herramienta de preguntas interactivas (por ejemplo `AskUserQuestion`), escribe las preguntas numeradas con opciones A, B y C y la recomendada marcada.

Si tienes instalada la skill `ailab`, úsala para comprobar el modo del modelo (`ailab info <modelo>`, solo lectura) y para generar. Si no, pregunta al usuario qué modo y qué modelo va a usar.

Si encuentras un caso que la maestra no contempla, díselo al usuario en una línea y propón cómo resolverlo. NO improvises reglas nuevas.
