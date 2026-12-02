---
name: reverse-any-video
description: "Skill oficial de la comunidad de Ailendra Labs, parte del sistema de producción audiovisual de AILAB. Reconstruye un vídeo como proyecto HyperFrames editable (motion graphics, busto parlante, imagen real o metraje generado con IA): lo mide, rehace cada capa y compara el render con el original fotograma a fotograma. Lo que no se puede dibujar con código (personas, animación pintada, imágenes, voz) se genera con AILAB, siempre enseñando antes el coste. Úsala cuando pidan hacer reverse, recrear, replicar, rehacer o copiar un vídeo. No escribe guiones, no analiza vídeos sin reconstruirlos (para eso está vervideo) y no publica."
license: Apache-2.0
---

# Reverse de un vídeo

> **Skill oficial de la comunidad de Ailendra Labs**, parte del **sistema de producción audiovisual de AILAB**. Versión 0.1.0, en pruebas.
> Adaptación de `reverse-any-video` de HyperFrames (© HeyGen, licencia Apache 2.0), modificada por Ailendra Labs. Ver `NOTICE.md`.

El resultado es un proyecto HyperFrames cuyo render coincide con el original y sigue siendo editable. Se trabaja con el contrato de la skill `hyperframes`, ffmpeg, python y tus propios ojos.

Responde en castellano de España.

## Antes de nada

Lee `references/start.md`: requisitos, derechos y lo que se le cuenta a la persona. Solo se hace reverse de vídeos que la persona tiene derecho a usar.

| Cuándo | Lee |
|---|---|
| Siempre, al empezar | `references/start.md` |
| Siempre, al dibujar capas | `references/match.md` (en inglés) |
| Hay algo que generar | `references/ailab.md` |
| Sale una persona | `references/people.md` |
| Animación pintada o 3D | `references/animated.md` |

## El original manda en el lienzo

1. `npx hyperframes measure probe <video>`: la composición raíz tiene ese tamaño exacto, `data-fps` es su cadencia (NTSC se queda en fracción: `30000/1001`) y la duración son los fotogramas de imagen entre fps, no la longitud del audio.
2. Crea el proyecto en una carpeta vacía: `npx hyperframes init <proyecto> --video <video> --keep-original --skip-transcribe --skip-skills`. El lienzo por defecto de `init` casi nunca vale.
3. `npx hyperframes measure cuts <video>`: todos los cortes con su fotograma, incluidos jump cuts y punch-ins. Cada plano empieza en su tiempo. Escribe los tiempos como fotograma ÷ fps redondeado hacia abajo (fotograma 83 a 30 fps es `2.766666`; `2.767` llega un fotograma tarde).
4. El sonido es el del original (si hay derechos sobre él): un solo `<audio src="<video>">` para toda la pieza y todos los clips silenciados.
5. Lee fotogramas consecutivos en cada cambio (corte, entrada, salida, transición): `npx hyperframes measure frames <video> --range a,b --roi x,y,w,h`.

## Cada capa

- **Componente** (texto, subtítulos, stickers, tarjetas, interfaces, gráficos, mapas): se reconstruye en HTML.
- **Sub-elemento** dentro del encuadre (foto, clip, portada, logo, icono): se recorta del original en su propia caja. El logo, donde se vea más grande, o pide el archivo oficial. Nunca se dibuja a mano.
- **Persona en pantalla:** `references/people.md`.
- **Película animada o pintada:** `references/animated.md`.
- Nunca se reproduce el fotograma completo del original como si fuera reconstrucción.

## Generar solo lo necesario

Primero el código y los recortes; AILAB solo para lo que no se pueda así. Antes del primer gasto, enseña el plan completo con el coste que devuelve `prepare` y espera un sí. Detalle en `references/ailab.md`. Sin la skill `ailab` o sin créditos, entrega las capas de código y marca lo pendiente.

## Comprobar al final

1. Mientras construyes, sin renderizar: `npx hyperframes diff <video> . --at t,t,…`.
2. Con todos los planos: `npx hyperframes check` y arregla sus errores. Conserva lo que el original hace (sus colores, su texto pequeño) aunque `check` lo marque. Después renderiza en local, `npx hyperframes render --fps <data-fps> -o <salida>`, y `npx hyperframes diff <video> <salida>`.
3. Arregla lo que veas de lo que señala, renderiza y compara una vez más. Para ahí.

Trabaja solo: un agente con toda la pieza en la cabeza rinde mejor que varios subagentes viéndola por separado.

## Entrega

Escribe `REVERSE.md` en el proyecto: qué está reconstruido, recortado y generado (con modelo de AILAB e id de tarea), qué es aproximado (una fuente sustituida), los números del último `diff` y lo que queda pendiente. Sin precios ni saldos. Un comando escrito ahí es una nota: al retomar, se vuelve a preparar y no se envía tal cual.

Enseña la comparación (`diff` con `--sbs`, original | tuyo) y abre `npx hyperframes preview` para que pueda seguir editando.

## Lo que no se hace

- No se usa la generación de HeyGen (`media-use generate`), ni `hyperframes reverse`, `billing`, `cloud` o `events`.
- No se ejecuta `hyperframes update` ni `hyperframes skills`: pueden sustituir esta skill por la original.
- No se gastan créditos sin coste enseñado y un sí.
- No se clona la cara ni la voz de una persona real sin su permiso.
