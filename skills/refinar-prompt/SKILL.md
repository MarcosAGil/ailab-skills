---
name: refinar-prompt
description: "Skill oficial de la comunidad de Ailendra Labs: sirve para cualquier uso de Seedance 2.5 y rinde mucho mejor con AILAB. Centraliza la auditoría crítica previa y la reparación post-generación de prompts de Seedance 2.5 (cualquier estética: cine, spot comercial, UGC, compacta CCD o espontáneo-viral). En Modo Auditar revisa el prompt con sus referencias (imágenes, vídeo, audio): ambigüedades, detalles que faltan, movimientos de cámara de riesgo, contradicciones, geometría imposible, deslices de borradores de IA y stages demasiado rápidos o lentos. En Modo Reparar corrige un fallo visto tras generar aplicando el cambio mínimo y respetando la estética original. Úsala cuando pasen un prompt para revisarlo, refinarlo, auditarlo o arreglar un vídeo que salió mal. No escribe guiones ni crea prompts desde cero (usa estilo-ugc, estilo-cinematografico, estilo-spot-comercial, estilo-amateur-ccd o estilo-espontaneo-viral) y no envía nada a AILAB."
---

# Refinar prompt (auditoría crítica y reparación)

> **Skill oficial de la comunidad de Ailendra Labs.** Versión 1.1.0. Funciona para cualquier caso de uso de vídeo con IA, y funciona mucho mejor con AILAB: su formato de salida y sus comprobaciones están calibrados para Seedance 2.5 en AILAB, donde además puedes generar con la skill `ailab`. Es autocontenida: todo lo que necesita está dentro de su carpeta.

## Lectura

Lee primero la maestra, entera: `references/maestra.md`. Las guías y herramientas que usa están dentro de su propia carpeta:

- `references/guia-seedance-2-5.md` (autoridad de formato)
- `references/deslices-borrador-ia.md` (deslices Q1 a Q15 de borradores de IA y referencias)
- `references/reparacion.md` (protocolo de cambio mínimo y síntomas post-generación)
- `references/ejemplos-seedance-2-5.md`, `references/actinglabs.md`, `references/camera-movement.md` y `references/cinelabs.md`
- `scripts/comprobar_prompt.py` (comprobación mecánica con `--style neutro|cine|spot|ugc|ccd|espontaneo`) y `scripts/medir_audio.py`

## Dos modos de trabajo

1. **Modo Auditar (antes de generar):** si hay terminal, ejecuta primero `python3 scripts/comprobar_prompt.py <archivo>.txt --style <estetica_detectada>` y sigue el flujo de tres fases de la maestra (auditoría con 9 ejes + `references/deslices-borrador-ia.md`, valoración y lanzamiento solo cuando el usuario dice que lo quiere lanzar).
2. **Modo Reparar (después de generar):** cuando el usuario trae un vídeo o generación que ha fallado, lee `references/reparacion.md`, diagnostica el síntoma y su causa en el prompt, aplica el cambio mínimo respetando la estética original, pasa `scripts/comprobar_prompt.py` y entrega el prompt completo con la línea `Cambio:`.

Se usa como segunda opinión neutra sobre cualquier prompt estructurado, también después de aplicar un estilo (`estilo-cinematografico`, `estilo-spot-comercial`, `estilo-ugc`, `estilo-amateur-ccd`, `estilo-espontaneo-viral`): respeta siempre la estética del prompt y nunca la convierte a otra.

Todas las rutas `references/...`, `scripts/...` y `pruebas/...` son relativas a la carpeta de esta skill (el "Base directory" que indica tu agente al cargarla). No hace falta ningún otro archivo.

Si tu agente no tiene herramienta de preguntas interactivas (por ejemplo `AskUserQuestion`), escribe las preguntas numeradas con opciones A, B y C y la recomendada marcada.

Si tienes instalada la skill `ailab`, úsala para comprobar el modo del modelo (`ailab info <modelo>`, solo lectura) y para generar. Si no, pregunta al usuario qué modo y qué modelo va a usar.

Si encuentras un caso que la maestra no contempla, díselo al usuario en una línea y propón cómo resolverlo. NO improvises reglas nuevas.
