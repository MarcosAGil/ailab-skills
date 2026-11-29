# Espina: qué va en cada sección y cómo se escribe

Este archivo es el método. La sintaxis exacta está en `formato-salida.md`; aquí está qué decide cada sección y las reglas de escritura que distinguen un prompt de cine de una lista de adjetivos.

## El principio

El modelo es un motor de física y de imagen, no un lector de intenciones. Cada frase tiene que producir algo que se ve o se oye. La prueba de cada línea:

> ¿Podría un operador de cámara, un actor o un técnico de sonido **hacer** esto mañana en un rodaje real?

Si la respuesta es "depende de cómo lo interprete", la frase se reescribe con un objeto, una dirección, una medida o un resultado visible.

## Cada sección y su trabajo

### `[Generation Goal]`

Una o dos frases: duración, una toma o N planos, quién, dónde, qué pasa, y el look en pocas palabras. Si hay primer frame o pista exacta, se dice aquí. No es un resumen poético: es el contrato de qué se está rodando.

Bien: `Create a 12-second live-action scene in ONE continuous take: two adults argue in a small kitchen at night, she wins the argument without raising her voice. Naturalistic large-format drama.`

Mal: `An emotional, cinematic masterpiece about love and loss.`

### `[Critical]`

Hasta **cuatro** bloqueos, numerados, solo con los fallos que de verdad amenazan esta escena. Es la única sección que puede repetir una idea que aparece en otro sitio, porque el modelo pesa más lo que está al principio. Candidatos habituales:

- **SPOKEN WORDS:** número de líneas entre llaves y quién dice cada una, sin reescribirlas. `SPOKEN WORDS: exactly 4 braced lines. Mara says lines 1 and 3, Iker says lines 2 and 4. Nobody says anything else.`
- **Óptica:** `The 47° optic never changes. No zoom, no reframing by lens.`
- **Mirada o eje:** `Mara stays screen-left looking screen-right; Iker stays screen-right looking screen-left for the whole take.`
- **Objeto:** `Exactly one glass, always in Mara's right hand until 6.00s.`
- **Identidad:** `Mara keeps the small scar above her left eyebrow from @Image1 in every frame.`
- **Texto en pantalla:** `No on-screen text, no subtitles, no captions, no watermark.`

Nunca un bloque de diez negativas. Si hay más de cuatro riesgos, los demás van en su tramo.

### `[Characters]`

Una entrada por persona, en este orden: handle y alias, qué se toma de la referencia y qué no, anclajes que suelen desviarse (cicatriz, lunar, asimetría, color de ojos, canas), edad y complexión si no las fija la referencia, vestuario con material y estado (lana gastada en los codos, no "ropa casual"), mano dominante y voz si habla.

- Sin referencia, la identidad se describe en texto y se avisa de que variará.
- Con más de una persona, la altura de cada una en cm.
- Un animal, criatura u objeto poco común sin referencia se describe por partes (forma, tamaño, color, material, piezas); su nombre solo no basta.
- **Nunca nombres de famosos** ni "parecido a". Alias cortos (Mara, Iker) vinculados a su handle.
- La voz, con la fórmula de `dialogo-y-audio.md`.

### `[Props]`

Un objeto por línea: cantidad exacta, material, tamaño en cm, dueño, mano, estado inicial y texto impreso (por referencia, nunca inventado). Un objeto que cambia de mano declara cuándo y cómo.

### `[Scene]`

El mapa del lugar, no su descripción poética:

1. Lugar, hora y clima.
2. Dónde está la cámara y hacia dónde mira.
3. Capas: primer término, término medio y fondo, con hitos concretos (la nevera a la izquierda de cuadro, la ventana al fondo a la derecha).
4. Qué hay fuera de cuadro y en qué lado (la puerta por la que entrará alguien).
5. Las fuentes de luz como objetos del espacio (el flexo, la ventana, la farola).
6. Vida de fondo, con su densidad (dos coches en 12 s, no "tráfico").

Con referencia de lugar: `The kitchen references @Image2: use its layout, materials and window position. Do not use its daylight; this scene happens at night.`

El modelo tiende a completar el lugar por su cuenta (otra estancia al fondo, muebles que no estaban). Con referencia, el set se cierra: `The set contains only what @Image2 shows and what this prompt lists; no extra furniture, rooms or doors.`

### `[Visual Style]`

El bloque del look elegido (`looks.md`), adaptado a la escena. Habla de cómo se ve la imagen: textura, contraste, negros, color, piel, nitidez, cadencia del movimiento. No habla de luz (eso es `[Lighting]`) ni de cámara.

### `[Lighting]`

La luz como un director de fotografía la explicaría a su equipo: fuente, dirección, calidad, temperatura, dónde muere, lado de cámara, prioridad de exposición y bandas de color con su fuente. Ver `luz-y-atmosfera.md`.

### `[Camera]`

Óptica en grados con su bloque observable, altura, distancia en metros, lado del eje, registro de cámara y bloqueo contra la deriva. Ver `optica-y-camara.md`.

### Tramos `[Stage N]` o `[Shot N]`

Un evento principal por tramo. Cada uno con estado de partida, evento con mecanismo, actuación de todos los cuerpos visibles, cámara, sonido y estado final. Ver `accion-y-fisica.md` y `actuacion.md`.

### `[Maintain Consistency]`

Las reglas de toda la pieza, una vez: toma continua o cortes declarados, identidades y cantidades, la óptica que no cambia, solo las líneas entre llaves se dicen, la luz solo cambia como se describe, sin texto en pantalla, el estado final se mantiene hasta el último frame.

### `[Audio]`

El espacio acústico (cocina pequeña con azulejo, calle ancha con eco de fachadas), el ambiente continuo, las fuentes diegéticas y la política de música. Los efectos puntuales van en su tramo, no aquí.

## Reglas de escritura

1. **Lo visible, no la etiqueta.** "Aprieta la mandíbula, deja de parpadear, mira la puerta" en lugar de "está furioso".
2. **Medidas.** Distancias en metros o cm, pesos en kg, velocidades en km/h, giros en grados, tiempos en segundos.
3. **Direcciones etiquetadas.** screen-left y screen-right para el cuadro; "su mano derecha" para el cuerpo. Nunca "a la izquierda" sin decir de quién.
4. **Un dato en un solo sitio.** Si el vestuario está en `[Characters]`, los tramos no lo repiten. La excepción es un bloqueo frágil reforzado en el tramo donde surge el riesgo.
5. **Positivo primero, después el "no X".** `She keeps both hands on the table, never touching her face.`
6. **Una instrucción definitiva por cosa.** Ni "o", ni "quizá", ni alternativas.
7. **Nada de palabras vacías.** "Cinematic", "épico", "stunning", "masterpiece", "8K", "ultra realistic" no producen nada. "Cinematic" como mucho una vez y nunca como sustituto de una decisión.
8. **Nada de nombres de equipo, marcas, películas o directores.** "Luz suave de un panel grande a la izquierda", no la marca del panel. "Contraste alto con negros densos", no "como en tal película".
9. **El tiempo es un presupuesto, no un reloj.** Los tramos reparten tiempo; dentro de ellos, el ritmo se describe por causa (cuando ella suelta el vaso, él...).
10. **Densidad sana.** Un prompt de 12 s bien dirigido suele quedar entre 800 y 1.500 palabras. Por encima de unas 2.000, lo más probable es que se repitan datos o haya frases que no producen nada: se recorta. Es un criterio de oficio, no un límite medido (hipótesis H9 en `registro-de-fallos.md`). Lo que sí es un límite: más de 30.000 caracteres no lo acepta el modelo (15.000 en Lite).

## La prueba de falsación del encuadre

Antes de entregar, para cada tramo: si alguien lee solo `[Camera]` y la línea `Camera:` del tramo, ¿puede dibujar el encuadre del primer y del último frame? Si no puede (porque falta la distancia, la altura o qué ocupa el cuadro), falta información de cámara.

## Densidad por duración

| Duración | Tramos | Eventos principales | Diálogo máximo |
|---|---|---|---|
| 4-6 s | 1-2 | 1 | 1 línea corta (hasta 12 palabras) |
| 7-10 s | 2-3 | 2 | hasta 25 palabras |
| 11-15 s | 3-4 | 3 | hasta 40 palabras |
| 16-20 s | 4-5 | 4 | hasta 55 palabras |
| 21-30 s | 5-7 | 5-6 | hasta 80 palabras |

Se cuentan **eventos principales, no subacciones**: una cadena física continua con una sola causa (el taxi corta, la bici derrapa, la rueda levanta agua, esquiva) es un evento, y va en un tramo. Dos casos que no suman un evento más:

- **Una frase dicha mientras la cámara se mueve** es actuación, no un evento. El evento es el movimiento (o la acción física) y la frase va en `Performance:` y en la línea de diálogo del mismo tramo.
- **Un movimiento de cámara compuesto en una sola trayectoria** (el dron sube y se aleja a la vez, la grúa baja mientras avanza) es un movimiento. Dos movimientos encadenados (primero gira, luego sube) son dos y van en tramos distintos.

Si el brief trae más eventos de los que caben:

1. Agrupa las subacciones de una misma cadena en un tramo.
2. Si aún no cabe y el usuario no fijó la duración, súbela dentro de 4 a 30 s.
3. Si la duración está fijada, en modo normal se propone recortar o dividir; en modo Rápido se mantiene todo lo pedido con el mínimo de tramos y se avisa en `Supuestos` de que va justo.

Son techos, no objetivos, y el diálogo además nunca pasa de 2,5 palabras por segundo de la duración total (en 4 s, 10 palabras; en 7 s, 17). Con reacciones o pausas, menos. Una escena con una sola acción bien filmada en 8 s es mejor que tres acciones apretadas, siempre que esa acción llene el tiempo: si termina antes, se encadena otra en la misma dirección o una pausa con vida (`accion-y-fisica.md`, la acción llena su tramo).
