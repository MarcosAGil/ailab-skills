---
name: estilo-spot-comercial
description: "Skill oficial de la comunidad de Ailendra Labs, parte del sistema de producción audiovisual de AILAB. Método de prompting para spots comerciales con IA: convierte la idea de un anuncio en prompts de imagen y de vídeo profesionales (Seedance 2.5, también Wan o Kling) eligiendo cámara con un catálogo de planos y movimientos explicado sin tecnicismos, con dirección visual (estilo, luz, color), arco del anuncio, consistencia de producto y personaje, auditoría antes de entregar y revisión de lo generado. Opcionalmente, y solo si el usuario quiere, monta la carpeta del proyecto con nombres y finales. Úsala cuando pidan un spot, anuncio, comercial, campaña o vídeo publicitario de una marca o producto, sus prompts, qué cámara o movimiento usar, planificar su arco o sus planos, mantener la consistencia entre planos o corregir un plano que ha fallado. No monta ni edita el vídeo, no publica ni gestiona campañas y no gasta créditos sin el visto bueno del usuario."
---

# Estilo spot comercial (método de prompting para anuncios)

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**. Versión 1.0.0: **100 % autocontenida**. Funciona con cualquier modelo de vídeo, y funciona mucho mejor con AILAB: los prompts están calibrados para Seedance 2.5 y se generan con la skill `ailab`.

## Lectura

Lee primero, entera, [references/maestra.md](references/maestra.md): contiene los valores por defecto, la pregunta inicial opcional de proyecto, la tabla de referencias (`catalogo-planos.md`, `direccion-visual.md`, `arco-del-anuncio.md`, `rodaje-y-modelos.md`, `acompanamiento.md`, `proyecto.md`) y el flujo completo en 8 pasos. Antes de redactar o corregir cualquier prompt de vídeo o imagen, lee también [references/metodo-prompting.md](references/metodo-prompting.md), [references/sintaxis-seedance.md](references/sintaxis-seedance.md) y [references/producto-y-materiales.md](references/producto-y-materiales.md).

Todas las rutas `references/...` y `scripts/...` son relativas a la carpeta de esta skill (el "Base directory" que indica tu agente al cargarla). No hace falta ningún otro archivo externo; `ailab`, `refinar-prompt` y `personaje-consistente` son complementos opcionales.

## Lo que no cambia nunca

- **La carpeta de proyecto es opcional:** no se crea sin que el usuario lo pida o lo acepte. No se borra ni se sobrescribe nada fuera de lo acordado.
- **No se inventan datos de marca:** lo que falta queda marcado como `(pendiente)` y se pregunta. Tampoco se escriben nombres de directores, películas ni marcas ajenas dentro de los prompts.
- **Sintaxis de Seedance 2.5:** duración entera de 4 a 30 s, tramos en la rejilla de medio segundo cerrando en la duración, handles `@Image1`, `@Video1` y `@Audio1`, `{ }` para diálogo literal, `< >` para efectos y `( )` para música. Sin fps, resolución ni ratio dentro del prompt.
- **Consistencia de serie:** con el primer prompt aprobado quedan fijos `[Visual Style]`, `[Lighting]`, las líneas de producto de `[Props]` y la entrada de `[Characters]` para copiarlos literales en el resto del spot, conservando el mismo orden de referencias (producto, personaje, primer frame).
- **Validación obligatoria antes de entregar:** pasa `python3 scripts/comprobar_prompt.py <archivo-del-prompt>.txt --style spot --duration N` (más pasada de contradicciones; con `--audio` / `scripts/medir_audio.py` si hay voz). Para auditoría crítica neutra profunda o reparar generaciones fallidas complejas, deriva a `refinar-prompt`.
- **Gasto de créditos:** la skill escribe prompts; no genera sin el visto bueno explícito del usuario ni sin mostrar antes modelo, duración, salidas y coste (`ailab`).

Si tu agente no tiene herramienta de preguntas interactivas (por ejemplo `AskUserQuestion`), escribe las preguntas numeradas con opciones A, B y C y la recomendada marcada.
