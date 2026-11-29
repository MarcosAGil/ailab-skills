# Looks: ocho maneras de rodar

Un look es un conjunto de decisiones coherentes: óptica, cámara, luz, textura, color, piel y cadencia. Se elige **uno** por pieza. El bloque en inglés de cada look es la base de `[Visual Style]`; se adapta a la escena (no se pega a ciegas) y sus decisiones de óptica, cámara y luz se llevan a sus secciones.

**Cómo se elige sin indicación** (también en modo Rápido): L1 por defecto. Si la escena pide claramente otro look (una cocina con luz de ventana, L8; un producto, L5; un lookbook, L6), se usa ese y se apunta en `Supuestos`. Si encajan dos y ninguno manda, L1.

Sin indicación del usuario: **L1**. Si el brief dice "anuncio" de un producto: L5. Si dice "moda" o "lookbook": L6. Anuncio con producto **y** modelo (perfume, cosmética, joyería): L5 para los planos del producto y la parte de piel y tela de L6 dentro del mismo bloque; el bloque de `[Visual Style]` sigue siendo uno.

La óptica y la cámara de cada look son el **punto de partida**. Si la escena pide otra cosa (una revelación amplia del puerto en L1, un detalle macro en L6), manda la escena y el resto del look se mantiene: textura, color, piel y luz.

## Resumen

| Look | Cuándo | Óptica base | Cámara base | Luz base |
|---|---|---|---|---|
| L1 Narrativo de gran formato | Drama, diálogo, escena de película | 47° y 29° | Trípode o dolly lenta; al hombro suave si hay tensión | Suave y motivada, contraste medio |
| L2 Anamórfico | Épica, romance, noche, ciencia ficción (solo si se pide) | 47° | Dolly, grúa lenta | Puntos de luz en cuadro para los destellos |
| L3 Documental 16 mm | Realismo social, memoria, calle, archivo | 47° | Al hombro con peso | Disponible, poca corrección |
| L4 Noche urbana | Ciudad de noche, neón, coche, bar | 47° y 29° | Al hombro suave o desde vehículo | Solo prácticos: farolas, rótulos, escaparates |
| L5 Spot de producto | Cosmética, bebida, comida, tecnología | 29° y 18° (detalle) | Movimientos lentos y precisos | Fuente grande y suave, brillos dibujados |
| L6 Moda editorial | Lookbook, campaña, pasarela, retrato de marca | 29° y 84° | Fija o travelling lateral | Sol duro o una fuente dura, sombras limpias |
| L7 Acción y thriller | Persecución, pelea, tensión, golpe | 84° y 47° | Al hombro brusca o violenta, seguimiento | Contraste alto, una fuente dominante |
| L8 Intimista de ventana | Confesión, duelo, espera, momento íntimo | 29° y 18° | Fija o respiración muy leve | Una ventana, caída lenta a sombra |

## L1 · Narrativo de gran formato (por defecto)

```text
Naturalistic large-format drama look. Soft highlight roll-off, rich midtones, deep blacks that still hold detail, restrained saturation with natural skin warmth, fine organic grain visible only in the shadows. Shallow but not razor-thin depth of field: the eyes are sharp, the background stays readable as a place. Skin shows real pores, fine hair and natural asymmetry. Motion has the soft natural blur of film-rate capture: fast hand movements smear slightly, still details stay crisp.
```

- **Cámara:** sobre trípode o dolly con empujes lentos; al hombro suave (`soft shoulder-mounted handheld`) cuando la escena lo pide.
- **Luz:** una fuente principal motivada (ventana, lámpara), relleno que viene del propio espacio, el lado de sombra conserva detalle.
- **Riesgos:** look de televisión plano si la luz llega de frente; piel encerada si se piden adjetivos de belleza.

## L2 · Anamórfico (solo si se pide)

```text
Anamorphic large-format look. Oval out-of-focus highlights, gentle horizontal flare streaks that appear only when a bright light source inside the frame faces the lens, slight darkening and softness toward the frame edges, background that separates in soft horizontal layers. Straight lines stay mostly straight; faces keep natural proportions. Rich contrast, deep blacks, controlled saturation.
```

- **Cuándo:** el usuario lo pide o la pieza es abiertamente épica o romántica. Nunca como relleno.
- **Destellos:** solo de una fuente en cuadro que mira a cámara (faro, farola, vela, sol bajo). Sin fuente, sin destello.
- **Riesgos:** destellos en cada plano; caras deformadas a corta distancia (no se usa por debajo de 1 m de la cara); se pierde si todo está iluminado plano.
- **Ratio:** lo elige el usuario fuera del prompt. Si la interfaz ofrece uno panorámico, encaja con este look; no se escribe en el prompt.

## L3 · Documental 16 mm

```text
16 mm documentary film look. Visible fine-to-medium film grain across the whole frame, slightly softer resolution, gently lifted blacks, natural colour with a mild warm cast, highlights that bloom softly on bright windows. The image feels observed rather than staged. Skin is completely unretouched.
```

- **Cámara:** al hombro con peso real: respiración del operador, asentamiento tras cada paso, reencuadres con medio segundo de retraso. Sin zoom.
- **Luz:** la disponible: ventana, fluorescente, sol de tarde. Poca corrección; una ventana puede quemarse.
- **Riesgos:** el grano se convierte en ruido digital (se describe como grano de película, no como ruido); la vibración se vuelve temblor digital (se describe la causa física).

## L4 · Noche urbana con prácticos

```text
Urban night look lit only by practical sources. Deep blacks that are allowed to go fully dark, pools of light where the practicals reach, wet surfaces that reflect the signs and street lamps as long coloured streaks. Faces are exposed for the light that actually falls on them; whatever no source reaches stays dark. Clean, low-noise shadows with fine grain.
```

- **Luz:** cada luz es un objeto del lugar: farola de sodio (ámbar), LED de escaparate (frío), rótulo (color del rótulo), faros. Bandas de color con su fuente (ver `luz-y-atmosfera.md`).
- **Coherencia:** el sujeto nunca está más iluminado que lo que le rodea. Sin contraluz sin fuente.
- **Riesgos:** "todo iluminado" como un plató; niebla sin causa; ruido; cielo azul eléctrico sin motivo.

## L5 · Spot de producto premium

```text
Product commercial look. Immaculate, controlled image: crisp edges, precise specular highlights shaped along the product's contours, smooth tonal gradients in the background with no banding, rich but accurate colour that matches the product reference exactly. Materials read physically: glass refracts, metal reflects its surroundings, liquids have weight and surface tension. Every surface is clean and intentional.
```

- **Cámara:** movimientos lentos y precisos de una cabeza motorizada o un slider: empuje de 30 cm, giro de 15°, sin vibración. Detalle macro en un plano o tramo propio.
- **Luz:** fuente grande y suave a un lado, recortes que dibujan el borde, fondo en degradado.
- **Riesgos:** etiqueta que se deforma o inventa letras; líquidos que se comportan como gel; reflejos del equipo (se describe qué refleja el producto). Ver `producto-y-marca.md`.
- **Piel en anuncio:** dial favorecedor (luz suave y uniforme, brillo controlado) **sin borrar** poros ni marcas de la referencia.

## L6 · Moda editorial

```text
Fashion editorial look. Bold, deliberate composition with generous negative space. Fabrics read in full detail: weave, weight, sheen and how they fold and move. Hard light carves clean, defined shadows, or an even high-key light flattens the background to a pure tone. Strong, intentional colour palette. Skin keeps its real texture under the polish.
```

- **Cámara:** fija con el sujeto que se mueve, o travelling lateral paralelo al paso. 29° para medio cuerpo; 84° con la cámara baja para piernas largas y entorno.
- **Luz:** sol duro o una fuente dura con sombras limpias; o luz alta y uniforme sobre fondo liso.
- **Viento:** con fuente (ventilador fuera de cuadro en un lado declarado, ráfaga de la calle) y dirección. La tela se mueve por física, no flota.
- **Riesgos:** piel de plástico; proporciones que se estiran con angular de cerca; tela que ondea sin causa.

## L7 · Acción y thriller

```text
Action thriller look. High contrast with a single dominant light source, restrained desaturated palette with one strong accent colour, dense blacks. Fast motion stays crisp with short, sharp blur trails; debris, sparks and water read as distinct particles. The camera feels physically present in the action.
```

- **Cámara:** al hombro brusca o violenta con causa (impactos, carrera del operador), o seguimiento desde vehículo. Un movimiento principal por tramo.
- **Física:** cada golpe con masa, contacto, deformación y consecuencia (ver `accion-y-fisica.md`). Cámara lenta solo con desencadenante.
- **Riesgos:** miembros o armas duplicados; cadenas de movimientos de cámara imposibles; golpes sin contacto; destellos y chispas sin causa.

## L8 · Intimista de ventana

```text
Intimate natural-light look. One large window is the only source: light wraps the near side of the face and falls off slowly into shadow on the far side. Quiet, neutral-to-warm colour, low contrast in the light, deep but soft shadows. Very shallow depth of field on the eyes. Skin shows every real detail. Stillness is part of the image.
```

- **Cámara:** fija o con una respiración apenas perceptible. Planos largos, sin prisa por cortar.
- **Óptica:** 29° o 18° desde lejos, para que la cercanía venga del alcance y no de meter la cámara en la cara.
- **Riesgos:** la luz cambia de lado en mitad del plano; el sujeto queda más iluminado que la ventana; sobreactuación (ver `actuacion.md`: menos señales, más largas).

## Traducir un estilo de autor

El usuario puede pedir "como tal director" o "como tal película". **Nunca se nombra en el prompt.** Se pregunta (o se decide en modo Rápido) qué rasgo quiere y se traduce a decisiones visibles. Traducciones orientativas, a confirmar con el usuario:

| Le piden | Rasgos que suele buscar | Se escribe como |
|---|---|---|
| Composición simétrica y frontal de colores pastel | Simetría, centrado, planos frontales, paneos de 90° | `Symmetrical frontal composition, subject centred, flat staging parallel to the lens, lateral tracking at a fixed distance, pastel palette` |
| Control frío y preciso | Cámara fija o motorizada exacta, luz baja, paleta desaturada verdosa | `Locked-off or precisely motorised camera, low-key light, desaturated green-yellow palette, nothing moves without purpose` |
| Escala monumental | Figura pequeña en espacio inmenso, paleta mínima, ritmo lento | `Tiny human figure against monumental architecture, minimal two-colour palette, slow deliberate camera, atmosphere with a visible source` |
| Neón y nostalgia | Desenfoque de movimiento con estela, color saturado, cámara en mano cercana | `Saturated neon colour, smeared motion trails on movement, close handheld camera, light from shop signs only` |
| Perspectiva de punto único | Simetría profunda, pasillos, cámara que avanza recta | `One-point perspective down the centre axis, symmetrical architecture, slow straight dolly forward` |

Si el rasgo que se busca no está claro, se pregunta: "¿qué te gusta de ese estilo: el color, la luz, cómo se mueve la cámara o cómo se compone?".

## Combinar looks

No se combinan. Si el usuario quiere "16 mm pero de noche", es L3 con la luz de L4 escrita dentro del bloque de L3, y se declara en `Supuestos`. El bloque de `[Visual Style]` es uno solo.
