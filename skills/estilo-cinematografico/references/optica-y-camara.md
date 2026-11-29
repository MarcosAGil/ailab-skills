# Óptica y cámara

La óptica se fija por su **resultado visible** y un campo de visión en grados. La cámara se describe como un cuerpo físico con peso, altura, distancia y un operador que reacciona.

## Campo de visión

| Campo (diagonal) | Equivale más o menos a (35 mm) | Carácter | Para qué |
|---:|---:|---|---|
| 107° | 16 mm | Angular rectilíneo muy amplio | Geografía, inmersión, acción muy cercana |
| 84° | 24 mm | Angular clásico | Cuerpo cercano con el entorno legible |
| 47° | 50 mm | Perspectiva normal | Acción natural, documental, diálogo en plano medio |
| 29° | 85 mm | Tele corto | Retrato medio, separar del fondo |
| 18° | 135 mm | Teleobjetivo | Primer plano emocional, compresión |
| 8° | 300 mm | Superteleobjetivo | Observación lejana, fondo aplanado |

- Se escribe el campo en grados **y** su bloque óptico. Los milímetros son opcionales; si se ponen, como apoyo y nunca solos. Si una generación no responde a los grados, se refuerza el bloque observable (ver `registro-de-fallos.md`, hipótesis H2).
- **Una óptica por plano.** En una toma continua, la óptica no cambia. Cambiar de óptica exige un corte.
- "Wide shot" no es una lente: es un tamaño de plano. El tamaño se consigue con la distancia y la óptica.

## Qué tamaño de plano da cada óptica

El alto de lo que cabe en cuadro es más o menos la distancia por un factor:

| Campo | Factor 16:9 | Factor 9:16 |
|---:|---:|---:|
| 84° | 0,88 | 1,57 |
| 47° | 0,43 | 0,76 |
| 29° | 0,25 | 0,45 |
| 18° | 0,16 | 0,28 |

Distancia en metros para cada tamaño de plano (alto del cuadro: plano general con entorno 3,5 m, cuerpo entero 2,0 m, de cintura 0,9 m, de pecho 0,6 m, primer plano 0,35 m):

| Campo | 16:9: general / entero / cintura / pecho / primer plano | 9:16: general / entero / cintura / pecho / primer plano |
|---:|---|---|
| 84° | 4,0 / 2,3 / 1,0 / 0,7 / no (deforma) | 2,2 / 1,3 / 0,6 / no / no |
| 47° | 8,1 / 4,7 / 2,1 / 1,4 / 0,8 | 4,6 / 2,6 / 1,2 / 0,8 / 0,5 |
| 29° | 14 / 7,9 / 3,6 / 2,4 / 1,4 | 7,8 / 4,4 / 2,0 / 1,3 / 0,8 |
| 18° | 22 / 12,9 / 5,8 / 3,9 / 2,3 | 12,5 / 7,2 / 3,3 / 2,2 / 1,3 |

**Cuánto se ve desde lejos** (revelaciones con dron o grúa): el alto del cuadro es la distancia en línea recta al sujeto por el factor, y el ancho es ese alto por 1,78 en 16:9 o por 0,56 en 9:16. Un dron a 20 m de altura y 18 m de distancia está a unos 27 m: con 84° en 16:9 cubre unos 24 m de alto y 42 m de ancho, así que se ve el muelle, no un puerto entero. Una persona de 1,7 m ocupa su alto dividido por el del cuadro (aquí, un 7 %).

Cada plano declara su tamaño (`full body`, `waist up`, `chest up`, `close-up`) y su distancia sale de esta tabla. Si el texto pide que algo se vea entero, el alto del cuadro tiene que contenerlo. Una óptica cerrada a poca distancia no da un plano general, y una abierta lejos no da un primer plano.

## Bloques ópticos

Se pegan en `[Camera]` adaptados a la escena.

**47°, normal**
```text
47° field of view: natural human-eye perspective from about 2.1 m away for a waist-up shot (4.7 m for full body). Stable face and body proportions, no edge distortion, background depth readable, no telephoto compression.
```

**84°, angular**
```text
84° field of view with the camera physically close, about 1 m from the subject for a waist-up shot with the room around it. The near body feels larger, the room stays visible to the frame edges, straight lines stay straight with no fisheye curve.
```

**107°, muy angular**
```text
107° rectilinear field of view from very close. Immediate foreground elements loom large, the space spreads to every edge, depth stays readable, lines stay straight with no circular distortion.
```

**29°, tele corto**
```text
29° field of view from about 2.4 m away for a chest-up portrait (3.6 m waist up). The close framing comes from lens reach, not proximity. Facial proportions stay natural and the background starts to compress and soften.
```

**18°, teleobjetivo**
```text
18° field of view from about 2.3 m away for a close-up (about 5.8 m waist up). The background compresses behind the subject, focus isolates the eyes, foreground and background dissolve into soft blur.
```

**8°, superteleobjetivo**
```text
8° field of view from very far away. Only the subject is sharp, the background becomes a compressed colour wash, large out-of-focus shapes partly cover the lower frame. It feels like distant observation.
```

## Bloqueo contra la deriva

La deriva óptica (el modelo pasa de tele a angular en mitad del plano) es uno de los fallos más comunes. Cada bloque lleva su candado:

- **Larga:** `The camera stays physically distant. A wider view comes from repositioning with the same long-lens character, never from switching to a wide lens. Compression and separation stay constant.`
- **Angular:** `The camera stays physically close. The room stays visible around the subject and the wide expansion stays constant; it never drifts into compressed portrait coverage.`
- **Normal:** `The perspective stays natural and grounded, with no wide-angle distortion and no telephoto compression.`

**Si la cámara se aleja a propósito** (un dron que sube, un dolly que retrocede, una grúa), el candado fija el **campo de visión**, no la distancia: `The 84° field of view stays constant while the drone rises; the wider view comes only from height, never from the lens.` Un candado de "stays physically close" con una subida de 40 m es una contradicción.

**Un solo soporte por toma continua.** Si la cámara empieza en mano o en gimbal y termina volando, el relevo se escribe (el operador suelta el dron desde las manos y sube) o se corta. Un operador que camina en un tramo y un dron que sube en el siguiente, sin relevo, es un salto de punto de vista. Además, la velocidad del soporte manda: una subida de más de unos 5 m/s tiende a resolverse con un salto (`registro-de-fallos.md`, H10); si hace falta más altura, se alarga el tramo.

Las distancias de los bloques son orientativas: se ajustan al encuadre que se quiere (un 84° a 1,5 m da un plano medio con mucho entorno).

Para que un tele aguante, se combinan al menos cuatro resultados: cámara lejos, fondo comprimido, sujeto como único elemento nítido, fondo en masa de color, primer término desenfocado que tapa una parte del cuadro, aire entre cámara y sujeto. Para un angular, al menos tres: cámara cerca, primer término grande, entorno hasta los bordes, profundidad legible, líneas rectas.

## Posición de la cámara

Cada plano declara:

1. **Altura:** a la altura de los ojos (1,60 m), del pecho, de la cintura, baja a 40 cm del suelo, cenital.
2. **Distancia** al sujeto en metros.
3. **Ángulo vertical:** recto, picado de 15°, contrapicado de 20°.
4. **Lado del eje** y qué ocupa cada parte del cuadro (`Mara holds the screen-left third, the doorway stays visible screen-right`).
5. **Lado respecto a la luz:** la cámara en el lado de sombra da volumen; en el lado de la luz, aplana.
6. **Horizonte:** a qué altura del cuadro cae (en el cuarto inferior da cielo y aire; en el superior, suelo y peso) y si está recto. Un horizonte inclinado se escribe con sus grados y su causa (`the frame is tilted about 10 degrees as the operator leans out of the car`); sin causa, recto.

## Composición

Cada plano decide qué ocupa el cuadro, no solo qué hay en la escena:

- **Aire en la dirección de la mirada o de la marcha:** el espacio libre va hacia donde mira o va el sujeto (`she sits in the screen-left third, looking screen-right into the open two thirds`). Dejarlo a su espalda solo si se busca incomodidad, y se dice.
- **Marco dentro del cuadro:** una puerta, una ventana o un pasillo que encierra al sujeto, con su posición (`seen through the kitchen doorway, the dark door frame covers the left and right sixths of the frame`).
- **Masa en primer término:** una forma oscura y desenfocada en una esquina (el hombro de otra persona, una planta, el borde de una columna) da profundidad. Se dice qué es, dónde y cuánto tapa.
- **Por encima del hombro:** en diálogo, la cámara va detrás de quien escucha. Se escribe de quién es el hombro, cuál (`over Iker's left shoulder`), cuánto del cuadro ocupa (un sexto, desenfocado) y a qué distancia está la cara de quien habla. El contraplano usa el otro hombro del otro personaje, en el mismo lado del eje.
- **Plano subjetivo:** la cámara son los ojos de alguien. Se dice de quién, a su altura de ojos, y que sus manos pueden entrar en cuadro desde abajo; el personaje no aparece. Se corta para volver a verle.
- **Simetría:** solo cuando el look la pide; el sujeto en el eje central y lo que lo rodea repartido a los dos lados.


## Registros de cámara

Cuatro intensidades. Se elige una por pieza o por tramo y se describe por su causa física.

| Registro | Se escribe | Cuándo |
|---|---|---|
| Fija | `Locked-off on a tripod. The frame does not move at all.` | Diálogo contenido, spot, simetría |
| Al hombro suave | `Soft shoulder-mounted handheld: the operator's breathing gives a slow drift of a few centimetres, reframes arrive half a second late, no jitter.` | Drama, intimidad con tensión |
| Al hombro brusca | `Rough handheld: the operator steps and plants, the frame jolts on each step and settles, quick reframes overshoot slightly and correct.` | Discusión, persecución corta, caos |
| Violenta | `Violent handheld reacting to impacts: the frame jerks with each hit, loses the subject for a fraction of a second and finds it again.` | Pelea, explosión, golpe |

- Nunca "random shake", "jitter" ni "camera shake" a secas: el modelo lo convierte en temblor digital.
- Estabilizador o gimbal: `Gimbal-stabilised: the camera glides with the operator's walk; a faint vertical bob on each step remains.`

## Movimientos

**Cinco preguntas** antes de escribir un movimiento: qué se mueve (la cámara entera, solo el cabezal, el foco), por qué (sigue a alguien, revela algo, se acerca a una emoción), desde dónde hasta dónde, a qué velocidad y cómo termina.

**Fórmula:** `[soporte] + [movimiento] + [dirección] + [distancia o grados] + [velocidad] + [causa] + [final]`.

Ejemplo: `The dolly pushes in 60 cm toward Mara at walking-slow speed as she stops answering, ending on a chest-up framing.`

Reglas:

1. **Un movimiento principal por tramo**, con causa, inicio y final.
2. Movimientos de riesgo, solo si hacen falta y con trayectoria física completa: **órbita** (centro, radio en metros, grados recorridos, sentido), **dolly zoom** (se separa en dos frases: la cámara retrocede X m mientras el encuadre se mantiene igual de cerrado), **FPV** (el dron es un objeto con velocidad y altura), **cadenas** (cada fase con su tramo y su causa).
3. El zoom óptico es un movimiento propio; se evita salvo que el look lo pida (documental de los setenta) y nunca se combina con un dolly en el mismo tramo.
4. El foco: `Focus pulls from the glass in the foreground to Mara's eyes as she looks up`. Una transferencia de foco por tramo.
5. **Revelar con paralaje:** un desplazamiento lateral que pasa junto a algo en primer término (una columna, una estantería) y destapa la escena. Da profundidad sin cambiar de óptica; se dice qué tapa al principio y qué se ve al final.
6. **Delante o detrás de quien camina:** la cámara que retrocede delante de alguien ve su cara y lo que deja atrás; la que le sigue ve su espalda y lo que tiene delante. Se elige y se dice la distancia que mantiene.
7. **Subir no es inclinar:** una grúa o un pedestal suben la cámara entera (`the camera rises 1 m on a pedestal`); una panorámica vertical solo gira el cabezal (`the camera tilts up 20 degrees`). Son movimientos distintos y no se confunden.
8. **Cada movimiento tiene llegada.** "Drifts through", "floats across" o "gradually becomes" no dicen dónde acaba, y el modelo puede volver atrás al llegar. Se escribe el punto final y cuándo se llega (`ending at 4.00s on a chest-up framing`).
9. **Dos movimientos opuestos** (acercarse y alejarse, subir y bajar) nunca en el mismo tramo.

## Eje, cobertura y continuidad

- **Regla del eje:** en un diálogo, la cámara se queda a un lado de la línea que une a los dos personajes. Quien mira a screen-right sigue mirando a screen-right en todos los planos.
- **Cobertura con cortes:** primero el plano maestro (dónde está todo), después los planos cerrados. Al cambiar de punto de vista, se **reescribe la luz desde ese punto de vista** (la ventana que estaba detrás de ella ahora está a la izquierda de cuadro).
- Un plano y su contraplano usan la misma óptica salvo que se decida lo contrario.
- Cruzar el eje solo con un movimiento visible que lo cruce, nunca en un corte.

## Composición vertical (9:16)

Cuando el destino es Reels, TikTok o Stories:

1. Se compone para el móvil, no se recorta un 16:9: el sujeto ocupa el centro vertical y el tercio superior es para los ojos.
2. Planos más cerrados: el plano medio de 16:9 equivale a un plano medio corto en vertical.
3. Profundidad en lugar de anchura: el espacio se lee hacia el fondo, con capas de primer término y fondo.
4. Dos personajes: uno en primer término y otro detrás, en vez de lado a lado.
5. Los movimientos laterales largos funcionan peor; los empujes hacia delante y las panorámicas verticales funcionan mejor.
6. Se dejan libres los 15 % superior e inferior del cuadro si después va texto o interfaz.

## Primer frame

El frame 0.00 ya tiene a todos en su sitio y en movimiento. Se describe como un instante de acción, no como una pose de retrato. Sin plano vacío de situación ni entrada a cuadro, salvo que la entrada sea el evento.
