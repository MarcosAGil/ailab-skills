# Producto y marca

Para anuncios de e-commerce: cosmética, moda, comida y bebida, tecnología. El producto es el protagonista y **no puede cambiar**: forma, color, etiqueta, tapón, proporciones.

## El producto como referencia

```text
The serum bottle corresponds to @Image2. Exactly one bottle. Use its exact shape, glass colour, dropper cap, label layout and proportions; it is 12 cm tall. Do not use the white background or the studio reflections of @Image2. The label stays as in @Image2 and is never redrawn, rewritten or replaced.
```

- **Tamaño en cm** siempre. Sin tamaño, el producto crece o encoge entre tramos.
- **Tamaño en el cuadro.** La tabla de tamaños de plano de `optica-y-camara.md` está pensada para personas; con un producto se calcula al revés. En el plano protagonista, el producto ocupa entre un cuarto y dos quintos del alto del cuadro; en el detalle, más de la mitad. Alto del cuadro = alto del producto dividido entre esa fracción; distancia = alto del cuadro dividido entre el factor de la óptica. Un tarro de 6 cm a un tercio del alto pide un cuadro de unos 18 cm: con 29° en 9:16 (factor 0,45), a unos 40 cm; con 18° en 9:16 (0,28), a unos 65 cm. Un tarro de 6 cm a 1,3 m con 29° en vertical ocupa un 10 % del alto: queda perdido.
- **Una sola instancia**, aunque haya varias fotos (frontal, trasera): `@Image2 and @Image3 show the same single bottle.`
- **Texto de la etiqueta:** solo por referencia, nunca escrito en el prompt para que lo "dibuje". Si el texto debe leerse exacto al carácter, se avisa: puede hacer falta corregirlo en posproducción o con el plano final de packshot montado.
- **Color:** `matches @Image2 exactly`. Sin nombres de color de marca.
- **Material:** cómo reacciona a la luz. Se escribe lo que se ve, no el nombre del acabado:

| Material | Lo que hace con la luz |
|---|---|
| Vidrio | Refracta lo que hay detrás, muestra el líquido y deja un reflejo nítido de la fuente |
| Vidrio con líquido o gotas | Dibuja puntos de luz que se mueven cuando el líquido se mueve |
| Metal pulido | Refleja como un espejo lo que tiene delante: ese reflejo existe en la escena |
| Metal cepillado | Un brillo alargado en la dirección del cepillado |
| Plástico mate | Absorbe; sombra suave y sin reflejos |
| Plástico brillante | Un reflejo pequeño y duro de la fuente |
| Piel, cera, jabón, fruta | Dejan pasar un poco de luz bajo la superficie y se ven cálidos en los bordes a contraluz |
| Terciopelo | Se traga la luz de frente y brilla en los bordes donde la tela gira |
| Seda y satén | Brillos que corren por la tela cuando se mueve |
| Pelo | Un brillo alargado que sigue la dirección de la melena |

## Estructura típica de un spot (8 a 15 s)

| Tramo | Función | Óptica |
|---|---|---|
| 1 | Entrada: el producto en su mundo, ya con vida (manos, vapor, agua) | 47° o 29° |
| 2 | El gesto: alguien lo usa (abre, aplica, sirve, se lo pone) | 29° |
| 3 | El detalle: textura, gota, fibra, burbuja; en un plano o tramo propio | 18° o macro |
| 4 | Final: el producto quieto, bien iluminado, con espacio libre para el texto de posproducción | 29° |

En una toma continua, el detalle es un empuje lento hacia el producto; si hace falta un macro de verdad, son planos con corte duro.

## Cosmética

- **Texturas con viscosidad:** `The cream holds a soft peak when the spatula lifts, then slowly relaxes.` `A single drop of serum forms at the dropper tip, stretches about 1 cm and falls.`
- **Piel:** dial favorecedor (luz suave y uniforme, brillo controlado) **conservando poros y marcas**. Nunca piel de plástico, nunca "flawless".
- **Cuentagotas:** el gotero va enroscado. Para dosificar, una mano sujeta el frasco y la otra desenrosca y saca la pipeta; la gota cae en la yema de un dedo, en el dorso de la mano o en la piel, nunca desde un frasco cerrado. `She holds the bottle in her left hand, unscrews the dropper with her right, lifts the pipette 8 cm out and squeezes the bulb once over her fingertip.`
- Aplicación con mano concreta y zona concreta, en el lado de la cara que ve la cámara (`she presses two drops onto her left cheekbone with her right ring finger`).

## Moda

- Tela por peso y caída: `heavy wool coat that swings a fraction behind her steps`, `silk slip dress that slides and clings`.
- **Ajuste:** dónde marca y dónde cae (`fitted at the shoulders, loose from the waist`).
- **Movimiento con causa:** caminar, girar, viento con fuente y dirección. Un giro de 180° tarda entre 1,5 y 2 s.
- Detalles de prenda (botones, cremallera, costuras) solo en planos donde se resuelven (`accion-y-fisica.md`, filtro de resolución).
- Look L6 o L1. Ver `looks.md`.

## Comida y bebida

- **Vapor:** solo si la comida está caliente y con su comportamiento (`thin steam rises from the broth and drifts screen-left`).
- **Salsa y líquidos:** viscosidad, velocidad y cómo se acumulan (`the olive oil falls in a thin thread and pools at the edge of the plate`).
- **Corte y mordisco:** la miga se comprime y vuelve, la corteza cruje con sonido, el queso estira.
- **Bebidas frías:** condensación en el vaso, burbujas que suben con ritmo constante, hielo que suena al chocar.
- Colores reales, sin saturar la comida hasta parecer plástico.
- Look L5, o L8 para una mesa de casa.

## Tecnología

- Pantallas: el contenido de la pantalla va por referencia o se describe como luz y color, nunca como texto inventado (`the screen shows a soft blue interface glow`).
- Reflejos: lo que refleja el dispositivo existe en la escena.

## Marca

- **Nunca se inventan logos, eslóganes ni reclamos** ("el mejor", "100 % natural"). Ni dentro del prompt ni como texto en pantalla.
- Los textos del anuncio (claim, precio, llamada a la acción) van en posproducción. El último tramo deja espacio libre para ellos: `the product sits in the right third, leaving the left two thirds as clean, empty background`.
- Sin texto en pantalla generado.
- Si el anuncio tiene locución, el texto lo trae el usuario y va como diálogo o voz en off entre llaves, con su hablante declarado (`A woman's voice-over, warm and close, says in Castilian Spanish: {...}`).

## Riesgos y defensas

| Riesgo | Defensa |
|---|---|
| La etiqueta se reescribe o se deforma | Etiqueta solo por referencia; `never redrawn`; plano de etiqueta corto y frontal |
| El producto cambia de tamaño | Tamaño en cm y un objeto de escala en cuadro (una mano) |
| Aparecen dos productos | `Exactly one`; varias vistas declaradas como una sola instancia |
| El líquido se comporta como gel | Viscosidad descrita con velocidad y forma |
| Reflejos de equipo en el vidrio | Se describe qué refleja: la ventana, la cocina |
| La mano deforma el producto | Contacto y agarre descritos: dedos, presión, sin apretar |
