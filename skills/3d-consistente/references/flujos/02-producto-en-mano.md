# Flujo · Producto en mano

**Estado: probado.** Problema: la IA inventa la proporción entre el producto y la mano, la cara o el cuerpo (el producto sale gigante o minúsculo).

## Cuándo usarlo
Un producto sostenido, aplicado o llevado por una persona: cosmética junto a la cara, un móvil, una botella, un bolso colgado. Casi siempre se combina con `01-escala-real.md`.

## Qué pedir
- Medidas del producto y una foto limpia de él.
- La persona: una foto suya (o su hoja de personaje de `personaje-consistente`) y que **tenga permiso** para usarse. Sin foto, la IA inventa una cara: se pregunta si se prefiere.
- El gesto en palabras («sostiene el frasco junto a la mandíbula con la palma hacia ella») o una foto de pose, de la que se toma solo la pose.
- Formato (retrato suele ser 4:5 o 3:4) y nº de imágenes.

## Qué hace Blender
1. Un maniquí de bloques con medidas reales medias (`scripts/blender/cuerpo.py`: `busto_con_mano`, `mano`, `sujetar`): cabeza, cuello, torso, brazo y mano, con el producto a escala dentro de la mano. Se ajustan las medidas a la persona si se conocen (altura, tamaño de mano).
2. La mano y el producto cuelgan de un punto que se lleva junto al cuerpo; el brazo se calcula con las longitudes reales del brazo.
3. Cámara de retrato (85 mm). Colores planos: piel, pelo, ropa, producto.
4. Mira el render antes de enseñarlo: una pose rígida (palma abierta de frente, dedos estirados) parece un saludo. Funciona mejor girar la palma unos 30° hacia el cuerpo, dedos juntos y algo curvados que abracen el lateral del producto, el producto asomando por encima de los dedos y la mano a la altura que pida el gesto.

El maniquí no tiene que parecerse a nadie: da **tamaño y posición**. La cara, el pelo y la piel los pone la IA con la foto de la persona.

## Qué hace la IA
Image 1 = previs con maniquí (posición, tamaño, encuadre y pose); Image 2 = persona (cara, pelo, ropa); Image 3 = producto (aspecto). En el prompt, un bloque de proporciones con medidas reales y equivalencias en palabras («the bottle is about half the length of the hand and two and a half fingers wide»). Se ignoran las muestras y manchas de la foto del producto.

## Comprobar
Superposición al 50 % con el previs: la mano, el producto y la cabeza ocupan el mismo sitio y guardan la proporción. La cara se parece a la de la persona. La etiqueta se respeta (si importa, `03-etiqueta-fiel.md`). Una imagen puede calcar el gesto y otra reinventarlo o perder parecido: **genera al menos dos** y elige.

## Límites
Probado con pocas imágenes; es una guía de proporción, no una garantía. No se genera a una persona real sin su permiso.
