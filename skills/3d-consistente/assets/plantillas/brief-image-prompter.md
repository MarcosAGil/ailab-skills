# Brief para Image Prompter (AILAB)

Rellena y guarda como `prompts/<imagen>/brief.md`. Se envía con `scripts/pedir_prompt.sh`, adjuntando **las mismas imágenes y en el mismo orden** que irán al modelo.

```
Necesito un prompt para el modelo de imagen <nombre del modelo, p. ej. Nano Banana 2.1 o Seedream 5.5>, en inglés,
en modo edición con imágenes de referencia. Formato <proporción>, <resolución>.

QUÉ QUIERO
<una o dos frases: qué foto es, para qué se usará y qué debe verse>

IMÁGENES (en este orden, que es el de los archivos adjuntos)
Image 1: render de Blender de la vista. Manda SOLO en la disposición, la posición, el tamaño relativo, la silueta y el encuadre.
         No manda en materiales, texturas, color fino ni textos.
Image 2: foto real de <producto A>. Manda en su aspecto: <etiqueta, logo, material, color, tapa...>. Ignorar <muestras, polvo, fondo...>.
Image 3: <foto real de producto B / hoja de la persona / referencia de pose...>. Manda en <...>. Ignorar <...>.

CÓDIGO DE COLORES DEL RENDER
<COLOR> = <producto o elemento> (Image N)
<COLOR> = ...

ESCENA
<superficie, material, ambiente, hora del día>
LUZ: <dirección, calidad, temperatura>
CÁMARA: <cuerpo, objetivo, distancia focal, diafragma, altura y ángulo>

REALISMO
Fotografía real con materiales reales, reflejos y sombras correctos; no aspecto render ni plástico.

QUE NO CAMBIE NADA
Exactamente <recuentos de objetos>. No añadir, quitar, mover ni cambiar de tamaño nada. No texto, logos ni marcas de agua nuevos:
cualquier texto impreso viene solo de las fotos reales del producto. <Otras exclusiones concretas>.

PROPORCIONES (si hay mano o persona)
<medidas reales y equivalencias en palabras>
```

Pide un único prompt final en un bloque de código, en inglés, citando las imágenes por su número.
