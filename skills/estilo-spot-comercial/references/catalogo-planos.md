# Catálogo de planos y movimientos para anuncios

Cada ficha es un plano que se puede pedir por su nombre o por su número. El bloque en inglés va a `[Camera]` (o `Style/Camera`) y a los tramos. Lo que va entre llaves angulares `‹así›` es un hueco: se rellena entero antes de entregar.

**Estado** de cada ficha:

- `Visto`: ha salido bien en un proyecto real.
- `Con reservas`: ha salido, con un fallo conocido que hay que bloquear.
- `Sin probar`: escrito con oficio, todavía sin una generación que lo respalde. Se avisa al usuario.

Reglas de todo el catálogo:

- Un movimiento principal por tramo, con inicio, trayecto, velocidad, causa y final.
- Una óptica por toma. Cambiar de óptica es cortar. Cada bloque abre con una óptica orientativa: se cambia si la escena lo pide (tabla de `references/sintaxis-seedance.md`) y, si se combinan dos fichas, manda una sola.
- "Subir" (pedestal, la cámara entera) no es "inclinar" (tilt, solo el cabezal).
- La cámara se escribe como un cuerpo con peso y un operador, no como un efecto.

## Índice por intención

| Quiero... | Fichas |
|---|---|
| Parar el dedo en el primer segundo | 01, 03, 13 |
| Sensación de "le graban sin saberlo" | 04, 05, 14 |
| Acompañar a alguien que camina | 04, 05, 06, 07 |
| Enseñar un look entero | 08, 09, 11 |
| Enseñar un detalle de producto | 01, 10, 16 |
| Cercanía y emoción | 02, 15, 16 |
| Autoridad o presencia | 17, 12 |
| Un golpe editorial | 18, 19, 20 |
| Cerrar el anuncio | 21, 22, 23 |

## A. Abrir y enganchar

### 01 · Macro de detalle (macro detail, locked)
- **Transmite:** textura, calidad, intriga. **Cuándo:** gancho o inserto de producto.
- **Encuadre:** un solo detalle llena el cuadro; 18° desde lejos. **Mínimo:** 1,5 s. **Estado:** Sin probar.
- **Riesgo:** foco que respira o textura reinventada: dar el detalle como referencia.
```text
18 degree field of view, extreme close-up of ‹detail›, locked-off. The frame does not move at all. Very shallow focus resting on ‹exact edge or texture›. The only motion is ‹one physical event: a finger, fabric, a drop of light›.
```

### 02 · Empuje lento (slow dolly in)
- **Transmite:** atención creciente, algo va a pasar. **Cuándo:** antes de una decisión o una mirada.
- **Encuadre:** de pecho a primer plano. **Mínimo:** 3 s. **Estado:** Sin probar.
- **Riesgo:** sale como zoom: decirlo.
```text
29 degree field of view, a short telephoto. The camera moves physically forward ‹40› cm toward ‹subject› at a very slow, even pace as ‹trigger›, ending at ‹time› on a ‹framing›. A real dolly, never a zoom: the perspective changes with the distance and the lens stays the same.
```

### 03 · Barrido que revela (whip reveal)
- **Transmite:** energía, sorpresa. **Cuándo:** transición o gancho.
- **Mínimo:** 2 s, con el barrido en menos de 1 s. **Estado:** Con reservas.
- **Riesgo:** si además hay una acción compleja (coger, girar y colocar un objeto), el modelo funde o corta. Una acción simple, o dos planos con corte.
```text
47 degree field of view, natural perspective. Handheld. As ‹trigger›, the camera swings quickly ‹left/right› in one move with brief motion blur, overshoots a little and settles on ‹final subject and framing› by ‹time›. One continuous swing, no cut and no dissolve.
```

## B. Seguir a una persona

### 04 · Travelling lateral con teleobjetivo (lateral tracking, long lens)
- **Transmite:** observación, calle real, elegancia. **Cuándo:** presentar a un personaje en movimiento.
- **Encuadre:** cuerpo entero o de muslos arriba, desde muy lejos. **Mínimo:** 3 s. **Estado:** Visto.
- **Riesgo:** el sujeto mira a cámara, el plano se abre al final y el fondo gana nitidez: bloquear las tres cosas.
```text
12 degree field of view, the look of a 200 mm telephoto, observed from very far away. The camera travels sideways toward ‹screen side› at exactly ‹subject›'s speed, so ‹subject› keeps the same size and place in frame while the background slides steadily the other way. The framing never widens and the background stays soft for the whole take. ‹Subject› never notices the camera.
```

### 05 · Retroceso en mano (reverse tracking, handheld)
- **Transmite:** vídeo robado, presencia, ritmo. **Cuándo:** el personaje avanza hacia el espectador.
- **Encuadre:** cuerpo entero en diagonal. **Mínimo:** 4 s. **Estado:** Visto.
- **Riesgo:** el handheld sale estabilizado y la mirada cae en la lente: describir el temblor por su causa y llevar la mirada a un lado de la cámara.
```text
29 degree field of view, a short telephoto. The camera moves backward on a diagonal ahead of ‹subject› at exactly the same speed, so the size in frame never changes. Handheld by an untrained person walking backward: an uneven bob on each step, a side sway of a few centimetres, late reframes that overshoot a little and settle. No tripod, no gimbal. The eyes pass beside the lens and never meet it.
```

### 06 · Seguimiento por detrás (follow shot)
- **Transmite:** vamos con alguien, destino. **Cuándo:** enseñar la espalda de una prenda o el lugar.
- **Encuadre:** de rodillas arriba, a 3 m. **Mínimo:** 3 s. **Estado:** Sin probar.
- **Riesgo:** el personaje se gira para enseñar la cara: decir que no lo hace.
```text
47 degree field of view, natural perspective. The camera follows ‹subject› from behind at ‹3› m, shoulder height, matching the walking speed. Soft handheld breathing. We see the back and what lies ahead; ‹subject› never turns around.
```

### 07 · En contra (counter-direction tracking)
- **Transmite:** velocidad y dinamismo sin que el sujeto corra. **Cuándo:** subir energía.
- **Mínimo:** 2 s. **Estado:** Sin probar.
- **Riesgo:** el sujeto se sale de cuadro: dejar aire en la entrada.
```text
47 degree field of view, natural perspective. ‹Subject› walks toward screen-right while the camera travels toward screen-left on a parallel path, so ‹subject› crosses the frame once, entering on the left third and leaving on the right third at ‹time›. The background rushes past.
```

## C. Revelar el look o el producto

### 08 · Ascenso de abajo arriba (pedestal up, constant distance)
- **Transmite:** revelación, expectativa, "quién es". **Cuándo:** presentar un look de pies a cabeza.
- **Encuadre:** empieza en los zapatos y acaba en la cara. **Mínimo:** 4 s. **Estado:** Visto.
- **Riesgo:** con distancia fija nunca se ve el cuerpo entero a la vez: decir qué cabe al final. El modelo puede inclinar en vez de subir.
```text
29 degree field of view, a short telephoto. Framed from ‹lower garment› to the soles at the start. The camera keeps exactly the same distance and lens and the whole camera body rises straight up while staying level, never tilting, so more of the body is revealed from the ground upward, ending framed from the top of the head to ‹where› by ‹time›. Focus rides on whatever the camera is showing.
```

### 09 · Descenso que abre (pedestal down with drift back)
- **Transmite:** del rostro al conjunto. **Cuándo:** continuar un primer plano.
- **Mínimo:** 4 s. **Estado:** Con reservas.
- **Riesgo:** tres cosas a la vez (lateral, bajar, alejarse) se ejecutan a medias: usar dos como máximo y fijar la imagen final con una referencia.
```text
18 degree field of view, a long telephoto from far. From a chest-up framing the camera slowly sinks while it drifts farther back, so the framing travels down past ‹garments› to the shoes by ‹time›. The view widens only because the camera moves away, never through the lens.
```

### 10 · Paralaje que destapa (parallax reveal)
- **Transmite:** descubrimiento, profundidad. **Cuándo:** entrada de producto o de personaje.
- **Mínimo:** 2,5 s. **Estado:** Sin probar.
```text
47 degree field of view, natural perspective. The camera slides ‹60› cm sideways past ‹foreground object›, which covers the ‹left/right› half of the frame at the start and leaves it completely by ‹time›, uncovering ‹subject or product› sharp behind it.
```

### 11 · Retroceso que contextualiza (dolly out)
- **Transmite:** escala, lugar, aislamiento. **Cuándo:** pasar del detalle al mundo.
- **Mínimo:** 3 s. **Estado:** Sin probar.
```text
47 degree field of view, natural perspective. The camera pulls physically back from ‹starting framing› to ‹ending framing› at a calm even speed, arriving by ‹time›, revealing ‹what appears at the edges›. Same lens throughout.
```

### 12 · Arco corto (short arc)
- **Transmite:** volumen, protagonismo. **Cuándo:** producto o personaje quieto.
- **Mínimo:** 3 s. **Estado:** Sin probar.
- **Riesgo:** una órbita amplia deforma la identidad e inventa el fondo: máximo 90°.
```text
The camera arcs ‹45› degrees ‹clockwise/counterclockwise› around ‹subject› at a radius of ‹2› m, level, at ‹height›, ending on ‹final view› by ‹time›. Subject centred and the same size throughout.
```

## D. Cosas que cruzan

### 13 · Vehículo que tapa y destapa (passing vehicle wipe)
- **Transmite:** calle viva, golpe de ritmo, "sigue ahí". **Cuándo:** mitad de un plano seguido.
- **Mínimo:** 4 s; el cruce, alrededor de 1 s. **Estado:** Visto.
- **Riesgo:** corte escondido tras el cruce o coche nítido con matrícula y emblema: pedir desenfocado, sin marcas y la misma persona después.
```text
18 degree field of view, a long telephoto from far. A car close to the lens, heavily blurred, with no plate and no emblem, sweeps across from ‹side› to ‹side› and hides ‹subject› for about half a second. ‹Subject› is revealed again, same clothes, further along at the same pace. No cut behind the car.
```

### 14 · Obstáculos de primer término (foreground interruptions)
- **Transmite:** teleobjetivo lejano, naturalidad. **Cuándo:** sobre un 04 o un 05.
- **Mínimo:** 3 s. **Estado:** Visto.
```text
18 degree field of view, a long telephoto from far. Early in the move a blurred ‹lamp post› whips across the lens; later a passer-by close to the camera, very blurred, crosses and covers ‹subject› for a split instant. Both are soft and brief.
```

## E. Cercanía

### 15 · Primer plano en mano (handheld close-up)
- **Transmite:** intimidad, verdad. **Cuándo:** voz, llamada, pensamiento.
- **Encuadre:** media cara o detalle de rostro y manos. **Mínimo:** 3 s. **Estado:** Visto.
- **Riesgo:** si mueve los labios, el modelo inventa voz: decidir el audio por escrito.
```text
Long lens, very shallow focus on ‹lips and nose›. The framing stays this close. Handheld: a slow uneven drift of the operator's hands, a breathing bob and a small side sway, one late reframe that overshoots and settles, one brief soft focus that returns. No push in.
```

### 16 · Transferencia de foco (rack focus)
- **Transmite:** relación entre dos cosas. **Cuándo:** del producto a la cara o al revés.
- **Mínimo:** 2 s. **Estado:** Sin probar.
```text
29 degree field of view, a short telephoto. Locked frame. Focus starts on ‹foreground› and transfers to ‹background› as ‹trigger›, taking about half a second, one transfer only.
```

## F. Gesto editorial

### 17 · Contrapicado de presencia (low angle hero)
- **Transmite:** autoridad, aspiración. **Mínimo:** 2 s. **Estado:** Sin probar.
```text
Camera ‹40› cm from the ground, tilted up about ‹20› degrees toward ‹subject›, who fills the upper two thirds. Vertical lines converge gently.
```

### 18 · Cenital (top-down)
- **Transmite:** orden, gráfica, pausa. **Cuándo:** bodegón o paso por un suelo con dibujo. **Mínimo:** 2 s. **Estado:** Sin probar.
```text
47 degree field of view, natural perspective. Camera directly overhead at ‹3› m, lens pointing straight down, ‹subject› centred. The camera does not rotate.
```

### 19 · Holandés con causa (motivated dutch angle)
- **Transmite:** tensión, ruptura. **Cuándo:** una vez por anuncio como mucho. **Mínimo:** 2 s. **Estado:** Con reservas.
- **Riesgo:** los modelos de imagen suelen ignorarlo: comprobar el primer frame.
```text
The frame is tilted about ‹8› degrees because ‹the operator leans out to see past something›. The tilt stays the same for the whole shot.
```

### 20 · Subjetivo (POV)
- **Transmite:** estar dentro. **Mínimo:** 2 s. **Estado:** Sin probar.
```text
84 degree field of view, a wide angle from close. The camera is ‹character›'s eyes at ‹1.60› m. Only ‹hands› may enter from the bottom edge. ‹Character› is never seen.
```

## G. Cerrar

### 21 · Se aleja, cámara quieta (locked wide walk-away)
- **Transmite:** final, calma, estela. **Mínimo:** 2 s. **Estado:** Sin probar.
```text
47 degree field of view, natural perspective. Locked-off wide. The frame does not move. ‹Subject› walks away into the depth of the frame at a steady pace, still clearly readable at the last frame, with clean space ‹above/below› for the closing text.
```

### 22 · Packshot quieto (locked packshot)
- **Transmite:** esto es lo que se vende. **Mínimo:** 2 s. **Estado:** Sin probar.
```text
47 degree field of view, natural perspective. Locked-off. ‹Product› centred, fully visible, resting on ‹surface›, with clean space above for the text added in editing. Only the light moves very slightly. The product keeps its exact shape and label.
```

### 23 · Empuje final a la marca (push to brand)
- **Transmite:** firma. **Mínimo:** 2,5 s. **Estado:** Sin probar.
- **Riesgo:** el logotipo se redibuja: usar primer frame y movimiento corto.
```text
29 degree field of view, a short telephoto. A very slow physical push of ‹15› cm toward the emblem on ‹product›, ending still by ‹time›. The emblem keeps its exact shape and is never redrawn.
```

## Registros de mano

Se elige uno por anuncio y se mantiene. Nunca "camera shake" ni "jitter" a secas.

| Registro | Se escribe | Cuándo |
|---|---|---|
| Fija | `Locked-off on a tripod. The frame does not move at all.` | Packshot, retrato, simetría |
| Mano suave | `Soft handheld: the operator's breathing gives a slow drift of a few centimetres, reframes arrive half a second late.` | Moda, intimidad |
| Mano amateur | `Handheld by an untrained person: uneven bob on each step, side sway, slightly tilting horizon, late reframes that overshoot and settle.` | Vídeo robado, calle |
| Estabilizador | `Gimbal-stabilised glide with a faint vertical bob on each step.` | Lujo, recorridos limpios |
