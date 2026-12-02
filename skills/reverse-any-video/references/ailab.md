# Generar con AILAB

Se genera con la skill `ailab` (o `ailab-v2`). Sus reglas mandan: comandos, autorización, recuperación de tareas y precios. Aquí solo está qué pedir. Los modelos cambian: antes de usar uno, `info <modelo>`; si no está, busca su equivalente en `models` y dilo.

## Qué usar para cada hueco

| Hueco | Opciones |
|---|---|
| Persona o personaje que copia el movimiento del plano | `higgsfield-genjutsu-light` (guía de hasta 15 s, modo `character_swap`), `genjutsu` (hasta 30 s), `kling-3-0-motion-control` (3 a 30 s, fondo del vídeo o de la imagen) |
| Plano animado o pintado, o con transformaciones | `seedance-2-5` en modo `ref` o `edit` con la placa y el plano como referencias |
| Limpiar una placa (quitar texto y caras sobrantes) | `nano-banana-2-1` o `seedream-5-5` en edición. Para marcas pequeñas, `cv2.inpaint` en local y gratis |
| Crear una imagen que falta | Image Prompter de AILAB y el modelo de imagen que elija la persona |
| Labios que no cuadran con la voz | `lipsync-veed-v2` (vídeo + audio) |
| Voz nueva en lugar de la original | `eleven-tts` o `eleven-voice-changer` |
| Efecto o música que no se puede usar del original | `eleven-sound-fx`, `eleven-music` o `suno` |
| Voz sucia o con ruido | `eleven-audio-isolation` |
| Subir resolución de un plano generado | Un upscaler de vídeo del catálogo |

Quitar el fondo de un vídeo se hace en local: `npx hyperframes remove-background <plano> -o <recorte>.webm`.

Ninguna de estas rutas está validada todavía dentro de esta skill. Prueba primero con un solo plano, el más difícil, y enséñalo antes de lanzar los demás.

## Antes de gastar

1. Haz la lista de generaciones: plano, modelo, segundos y para qué.
2. `prepare` de cada una y enseña la suma, con el modelo y los archivos que se suben. Avisa de que son modelos caros cuando lo sean.
3. Con el sí, `submit` de lo aprobado. Un cambio de modelo, de número de planos o por encima del tope que haya puesto la persona se vuelve a preguntar.
4. Una tarea lenta o sin respuesta se recupera con `status <id>`. No se vuelve a generar para arreglar una descarga.
5. Un plano que falla se repite como mucho una vez, enseñando antes el coste; después se pregunta qué hacer.

Ordena las salidas dentro del proyecto, en `assets/generados/`, con el número de plano en el nombre.
