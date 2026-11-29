# Referencias y continuidad

## Cada referencia: papel, qué se toma y qué no

Toda referencia tiene una línea con su handle, su papel, lo que se toma y lo que **no** se toma. Ningún adjunto queda sin nombrar; si uno no debe intervenir, se dice que se ignore.

```text
Mara corresponds to @Image1. Use only her face, hair, skin texture and build. Do not use the grey background, the panel layout or the flat studio light.
The kitchen references @Image2. Use its layout, cabinets, tiles and window position. Do not use its daylight: this scene happens at night. Do not use @Image2 as a first frame.
```

- **Una referencia de lugar define el mundo, no el encuadre.** Se toma la distribución y los materiales; el encuadre lo decide `[Camera]`. Si no se dice, el modelo copia el ángulo de la foto.
- **Una referencia no es el momento.** La luz, la hora, el clima y la gente de la foto no se heredan salvo que se diga.
- **Diferencia de estado:** si la escena cambia algo respecto a la referencia (la mesa está recogida, es de noche, lleva el pelo mojado), se escribe como diferencia explícita.
- **Alcance por tramo:** si una referencia solo actúa en un tramo (el producto aparece en el tercero), se dice en ese tramo y en `[Maintain Consistency]` que no aparece antes.
- **Varias vistas, una instancia:** `@Image3 and @Image4 show the same single jacket from the front and back; exactly one jacket exists.`
- **Primer frame:** `@Image3 is the exact first frame. Begin directly from this visual state.` Se describe como un instante de acción. El ratio lo fija esa imagen.
- **Vídeo de referencia de movimiento:** solo lo señalado (movimiento de cámara, ritmo, coreografía). `Use only @Video1's camera movement and pacing. Do not use its people, clothes, location or light.`
- No se confía en texto escrito dentro de una imagen para decir qué es.
- Nunca se inventan referencias ni se cambian sus números.

## Personajes de `personaje-consistente`

Antes de escribir, **se lee el `LEEME.md` del personaje**. Manda sobre lo que diga este archivo para ese personaje.

| | Modo A: hojas | Modo B: clip |
|---|---|---|
| Se adjunta | Hoja 3x3 de cara, hoja de 3 paneles del outfit, hojas de escala de objetos, y la voz según el método | El clip de ese outfit y las hojas de escala |
| En el prompt | La 3x3 da la cara y el pelo; la de 3 paneles, el cuerpo y la ropa; ninguna su fondo ni su composición en paneles | El clip es la única fuente del personaje: cara, ropa, forma de moverse y voz |
| Nunca | Mezclar con el clip | Añadir la 3x3 (dos fuentes de cara que no coinciden) |

- **Solo la hoja de 3 paneles (sin 3x3):** la cara sale del panel de primer plano; el cuerpo y la ropa, de los de frente y espalda. Se avisa en `Supuestos` de que la identidad facial es más débil que con la 3x3, y en primeros planos se refuerzan por texto 2 o 3 rasgos de la cara.
- **Hoja 3x3:** `The nine views in @Image1 show one single man; exactly one Luis exists.`
- **Hoja con un panel sin cabeza:** `He is never shown without a head.` Va siempre, aunque la cara salga de otro panel.
- **Personaje sin referencia junto a uno con hojas:** `The bartender has no reference. He never takes Luis's face, beard, hair or clothes from @Image1 or @Image2.` Y un vestuario que no se confunda con el del personaje con hojas.
- **Conteo y fondo:** si `[Critical]` dice `exactly one woman`, el fondo no lleva gente; si la lleva, `one woman in the foreground; a few distant passers-by in the background`.
- Lo que se desvía (rasgos que el `LEEME.md` marca) se refuerza **por texto** en `[Characters]` y, si es crítico, en `[Critical]`.
- Si la escena pide un outfit sin hoja, se recomienda crearla antes con `personaje-consistente`.

### Voz del personaje

- **Método 1 (pangrama en vídeo):** el vídeo negro del pangrama, o el clip en modo B, es una **guía libre** de voz (ver `dialogo-y-audio.md`). El diálogo se escribe entre llaves.
- **Método 2 (Seed Audio en vídeo):** exige el modo A. El orden es:
  1. Esta skill escribe el prompt completo con su diálogo, efectos y ambiente.
  2. `personaje-consistente` genera con ese prompt la pista de escena (voz clonada y capa sonora), la monta en un vídeo negro de segundos enteros y entrega el mapa de tiempos.
  3. Esta skill **reescribe el prompt para la pista exacta**: contrato de pista exacta, duración igual a la de la pista, cada tramo terminando en un silencio medido (con `scripts/medir_audio.py` o el mapa de tiempos) y las líneas entre llaves como asignación, no como actuación nueva. Se comprueba con `--audio`.

## Localizaciones encadenadas

Cuando la misma localización aparece en varias piezas:

- Se fija **una imagen por localización** (vista maestra) y se usa siempre esa. Si hace falta el mismo espacio desde varios ángulos idénticos, `entorno-consistente`.
- **Léxico de continuidad:** los objetos del lugar se nombran siempre con las mismas palabras en todas las piezas (`the green enamel kettle`, nunca a veces "la tetera" y a veces "el hervidor").
- La luz del lugar se declara por hora y se mantiene entre piezas de la misma secuencia.

## Continuidad entre cortes (`[Shot N]`)

En cada corte se declara qué se mantiene y qué cambia:

- **Se mantiene:** identidad, ropa y su estado (manchas, mangas remangadas), posición de objetos, lado del eje y dirección de las miradas, hora y dirección de la luz, nivel de líquidos, heridas.
- **Cambia:** óptica (si se decide), distancia, punto de vista, tamaño de plano.
- La acción continúa en tiempo real a través del corte salvo que se declare una elipsis.
- Cada plano empieza con un ancla de identidad: quién está y un rasgo que no puede desviarse.

## Continuidad entre piezas

Una escena larga dividida en varios prompts: el estado final de uno es el estado inicial del siguiente, escrito igual en los dos. Si el siguiente prompt es una extensión del vídeo generado, ver `extension.md`.
