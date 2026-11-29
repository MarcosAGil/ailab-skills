# Extender un vídeo

Una extensión crea un tramo nuevo pegado a un vídeo ya generado, hacia delante (qué pasa después) o hacia atrás (qué pasó antes). Lo que controla la unión es el **frame de frontera**.

## Antes de escribir

1. **Mira la frontera.** Hacia delante, el último frame; hacia atrás, el primero. Con terminal:
   - Último frame: `ffmpeg -sseof -0.1 -i video.mp4 -frames:v 1 ultimo.png`
   - Primer frame: `ffmpeg -i video.mp4 -frames:v 1 primero.png`
   - Sin terminal, se pide al usuario una captura o se usa `vervideo`.
2. **Apunta el estado de frontera:** pose y orientación de cada persona, dónde miran, qué tienen en las manos, posición y estado de cada objeto, fondo y relaciones espaciales, posición de cámara y encuadre, óptica aparente, luz y exposición, dirección del movimiento en curso, y qué suena.
3. **Si hay un prompt original, léelo:** sus anclajes de identidad, su óptica y su look se mantienen palabra por palabra.

## El vídeo fuente manda sobre el look

En una extensión, lo que muestra el vídeo fuente gana a los valores por defecto del look: si el original es cámara fija, la extensión es cámara fija aunque el look L3 diga "al hombro"; si tiene grano, sigue teniéndolo.

**Óptica sin prompt original:** se estima por el último frame, con la tabla de `optica-y-camara.md`: tamaño del sujeto en cuadro, distancia a cámara y cuánto se comprime el fondo. Orientación: una persona de cuerpo entero a unos 3 m que ocupa media altura del cuadro, con el fondo legible y sin compresión, es un 47°; si el fondo se ve muy comprimido y desenfocado, 29° o más cerrado; si el primer término se agranda y entra mucho entorno a los lados, 84°. Se apunta en `Supuestos` que la óptica es estimada.

En una extensión, `@Video1` no es una referencia con papel limitado: nunca se escribe `use only X from @Video1`. Manda en todo lo que se ve en la frontera.

## Parámetros

- El ratio lo hereda el vídeo fuente: no se escribe ni se ofrece.
- La duración es **solo la del tramo nuevo**, entera de 4 a 30 s.
- Los tramos del prompt empiezan en 0.00 y terminan en la duración del tramo nuevo.
- El volumen del tramo nuevo puede variar un poco respecto al original: se avisa en `Supuestos` si importa.

## Plantilla hacia delante

```text
[Generation Goal]
@Video1 is the source video to extend forward. Create a [N]-second forward extension: [what happens next, in one sentence]. Same look, optic and light as @Video1.

[Continuity]
The first frame of the extension directly continues from the last frame of @Video1: [each person's pose, orientation, gaze and hands], [each prop's position and state], [background and spatial relationships], [camera position, framing and optic], [light and exposure], [direction of the movement in progress], [the sound that is playing].

[Characters]
[Same identity lines as the original prompt, or the identity read from @Video1.]

[Camera]
[Same optic block and register as @Video1.]

[Stage 1 | 0.00-[a]s]
Continue from the last frame of @Video1: [the movement already in progress].
Primary event: ...
End state: ...

[Maintain Consistency]
Each person and object stays the same single continuous instance from @Video1: same identity, clothing, counts and positions until they change on screen. The optic, the light direction and the axis of action do not change. [Rest of the original rules.]
```

## Plantilla hacia atrás

La precuela termina **exactamente** en el primer frame del vídeo fuente. Escribir solo "conecta con el vídeo" no basta: los personajes o efectos de después aparecen antes de tiempo, o la imagen sigue cambiando tras llegar.

```text
[Generation Goal]
@Video1 is the source video to extend backward. Create a [N]-second backward extension: [what happens before, in one sentence].

[Continuity]
The last frame of the extension lands exactly on the first frame of @Video1: [each person's pose, orientation, gaze and hands], [each prop's position and state], [background], [camera position, framing and optic], [light], [direction of motion]. Once that state is reached, the image holds it.

[Stage 1 | 0.00-[a]s]
Initial state: [the earlier situation].
Primary event: ...

[Stage 2 | [a]-[N]s]
Continue from the previous stage: ...
Primary event: [the action that arrives at the first frame of @Video1].
End state: [exactly the first frame of @Video1].

[Maintain Consistency]
[Elements that only appear after @Video1 begins] do not appear at any point in this extension. [Identity, counts, optic, light, axis.]
```

## Con materiales nuevos

- Cada material nuevo tiene su papel; el vídeo fuente sigue mandando en la frontera y ningún material nuevo cambia su composición.
- Hacia atrás: se declara qué materiales aparecen en la precuela y cuáles solo cuando empieza el vídeo fuente.

## Comprobación de frontera

Antes de entregar, a los dos lados de la unión: pose y mirada, objetos y su estado, número de personas y piezas, encuadre, dirección del movimiento, luz, fondo, sonido y que no aparece nada del futuro.

Si la unión salta en la generación, deriva a `refinar-prompt` en Modo Reparar (síntoma "la extensión salta en la unión") o refuerza el estado de frontera.

## Extensiones en cadena

- **La extensión no repite lo que ya pasó.** Empieza en el estado de la frontera y sigue hacia delante; una acción que el vídeo fuente ya completó no se vuelve a escribir como evento.
- **Si el vídeo fuente es largo,** basta con sus últimos 3 o 4 segundos como `@Video1` (recortados con `ffmpeg`, avisando al usuario). La frontera es lo que manda, y un fuente largo arrastra más estado del que hace falta.
- **Cada extensión acumula deriva** (cara, luz, vestuario). A partir de la segunda o la tercera en cadena, es mejor un plano nuevo con corte, con las referencias originales del personaje, que otra extensión. Se dice en `Supuestos` (H14).
