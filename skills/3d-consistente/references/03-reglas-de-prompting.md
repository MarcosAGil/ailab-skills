# 03 · Reglas de prompting

El prompt es la mitad del resultado. Se escribe en **inglés**; al usuario se le habla en castellano. Estas reglas valen para cualquier producto, cualquier flujo y cualquier modelo.

## 1. Qué se manda y para qué

| Referencia | Función | Qué NO debe tomar de ella |
|---|---|---|
| **Image 1: render del previs** | Disposición, posición, tamaño relativo, silueta y encuadre. Manda en la composición | Materiales, textura, color fino, texto, acabado 3D |
| **Fotos reales del producto** (una por producto, limpias) | Identidad: forma exacta de los detalles, material, color, etiqueta, logo, texto | Muestras de color, polvo, manchas, fondo, recortes cortados |
| **Foto o hoja de la persona** (si hay) | Cara, pelo, piel, ropa | La pose, si el previs la fija |
| **Referencias de estilo o ambiente** (si hay) | Solo el tipo de luz y de entorno, descrito con palabras | Sus objetos y su composición |

Cada imagen se nombra por su número (`Image 1`, `Image 2`...) en el orden exacto en que se suben. La función de cada una se escribe con **qué gobierna y qué ignora**.

**Nunca** se manda como referencia:
- una imagen de IA con fallos de forma o de tamaño, aunque sea «solo para el look»: arrastra todo lo suyo;
- el máster o una vista anterior de la campaña como referencia de look: la IA repite su encuadre;
- imágenes que se contradigan entre sí.
El look (luz, superficie, ambiente) **se describe en palabras**. Si de verdad hace falta una imagen generada como referencia, solo una, aprobada, diciendo qué toma y qué ignora, y se comprueba el resultado.

## 2. Estructura del prompt

```
TASK         una frase: qué se hace con Image 1 (normalmente: convertir el previs en una fotografía real)
REFERENCES   una línea por imagen: qué es, qué gobierna, qué ignora
COLOR CODE   una línea por color del previs: «The MAGENTA tube is the product in Image 3»
SCENE        entorno, superficie, luz, momento del día, cámara y óptica descritas con palabras
REALISM      materiales reales, reflejos y sombras correctos, fotografía; no aspecto render
LOCKS        qué no se toca: no añadir, quitar, mover ni cambiar de tamaño; textos solo los reales; recuentos
```

Esqueletos listos en `assets/plantillas/prompts-base.md`.

**TASK.** Frases como «Edit Image 1 into a real photograph. The photo must lie exactly on top of Image 1: do not zoom out, do not crop, keep every object where it is». El previs fija la disposición y el tamaño; no hace falta darle un peso extra, sino explicar bien su función.

**REFERENCES.** «Image 1 is the layout and size reference: positions, sizes and silhouettes only. Ignore its flat colors, its shading and its 3D look. Image 2 is the real product photo: take the label, the logo, the cap and the material from it; ignore any color swatches, dust or marks around the product.»

**COLOR CODE.** Cada color del previs se traduce al objeto real que representa, con su referencia: así la IA sabe qué bloque es qué producto. Se omite si el previs tiene un solo objeto.

**SCENE.** Superficie y material concretos («honed travertine counter, warm daylight from the left»), no adjetivos vacíos. Cámara y óptica con vocabulario fotográfico: cuerpo y objetivo, distancia focal y diafragma («cinema camera, 85 mm lens at f/5.6, shallow depth of field»). En campañas, el mismo vocabulario de cámara en todas las fotos del set, con una óptica distinta por plano si el plano lo pide.

**REALISM.** Pide realismo potente: «photorealistic product photography, real materials, true reflections, fine surface detail, not a 3D render, not plastic». Evita nombrar lo que no quieres sin necesidad (nombrar «CGI» a veces lo invoca): describe lo que sí hay.

**LOCKS.** Cuentas y posiciones: «Exactly three products, one tube, one bottle, one jar. Do not add, remove, move or resize anything. No new text, logos or watermarks: any printed text comes only from the real product photos.» Los «no» van dentro del prompt, nunca en un bloque de prompt negativo aparte.

## 3. Reglas finas

- **Etiquetas y texto:** la etiqueta se toma siempre del arte o de la foto real, que va como imagen propia con su función escrita; el render solo dice dónde va y de qué tamaño. En plano cercano la IA la copia si la ve grande y nítida; en plano general la escribe mal (ver `references/flujos/03-etiqueta-fiel.md`, que incluye la composición como último recurso). El texto de un objeto se transcribe letra a letra en el prompt solo si es corto y fiable.
- **Vidrio, transparente, metal o líquido:** el previs de color plano no transmite la transparencia ni el reflejo. En el prompt se describe el material con palabras («clear glass with the liquid visible through it, true reflections of the surroundings») y la foto real del producto manda en cómo se ve; se revisa con más cuidado lo que se ve a través del objeto y los reflejos.
- **Productos pequeños en plano general:** la IA los deforma: se le dice «the products keep their exact shape and size from Image 1».
- **Mano y gestos:** izquierda y derecha, siempre «de la persona» o «de la pantalla», nunca ambiguo. La proporción se describe además en palabras («half the length of the hand, about two and a half fingers wide»).
- **Vistas extremas** (cenital, contrapicado muy fuerte): son las más flojas. Mándale solo el previs y las fotos de producto, describe el material con palabras y di «it stays a flat lay seen from above» o lo que toque.
- **Formato:** la proporción pedida al modelo es la del render. Si el modelo no la admite (Seedream no tiene 4:5), pide la más cercana y recorta al centro.
- **Cuántas referencias:** pocas y claras. Más de tres o cuatro suele confundir a algunos modelos; junta las fotos de varios productos en una sola hoja con `scripts/hoja_referencias.py`.
- **Color y luz:** si el usuario quiere luz concreta, se describe dirección y calidad («soft daylight from the left, shadows falling to the right, gentle contrast»), y el flujo de dirección de luz la fija con Blender.

## 4. Cómo preguntar al usuario

Pregunta solo lo que cambia el resultado y lo que la IA no puede adivinar. Siempre con opciones y una recomendación, de una en una o en grupos cortos, y con lenguaje de usuario, no de Blender. Lista por caso en `assets/plantillas/preguntas-de-encargo.md`. Si el usuario ya lo dijo, no se vuelve a preguntar. Si falta un dato y no bloquea (una medida), se estima, se marca como provisional y se sigue.

Si falta algo que la IA no puede inventar (la foto real del producto, el arte de una etiqueta, el permiso de una persona), se pide y se explica por qué.

## 5. Image Prompter de AILAB

Es el asistente de AILAB que convierte un brief en un prompt para el modelo de imagen. Rellena `assets/plantillas/brief-image-prompter.md` con el caso y ejecuta `scripts/pedir_prompt.sh preparar ...` (no cobra): adjunta las **mismas imágenes y en el mismo orden** que irán al modelo y muestra la estimación (pocos créditos). Con el sí del usuario, `scripts/pedir_prompt.sh enviar <carpeta>`. Después **revisa el prompt con la lista de abajo**; es texto, lo corriges tú y lo guardas como `prompt.txt`. Si el usuario no quiere gastar o el asistente no responde, usa `assets/plantillas/prompts-base.md`.

## 6. Lista de comprobación del prompt (antes de gastar)

- [ ] En inglés, con la estructura de arriba.
- [ ] Cada imagen nombrada por su número y coincide con el orden real de los archivos.
- [ ] Image 1 se presenta como referencia de disposición, tamaño y silueta, no de detalle ni de look.
- [ ] Los detalles (etiqueta, logo, material, color) apuntan a las fotos reales.
- [ ] Ninguna referencia es una imagen de IA con fallos ni un máster de campaña usado como look.
- [ ] Código de colores traducido, si hay varios elementos.
- [ ] Escena, luz y cámara con palabras concretas; realismo pedido en positivo.
- [ ] Recuentos, «no añadir ni mover» y «sin texto nuevo».
- [ ] Nada que contradiga al render (un objeto que no está, otro ángulo, otra proporción).
- [ ] Proporción del modelo igual a la del render.
