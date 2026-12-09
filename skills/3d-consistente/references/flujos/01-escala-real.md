# Flujo · Escala real

**Estado: probado.** Problema: la IA inventa el tamaño de cada producto y su proporción respecto a los demás (uno sale más grande, otro achatado, otro más bajo).

## Cuándo usarlo
Bodegones y fotos de uno o varios productos donde los tamaños relativos importan: cosmética, alimentación, electrónica, moda, menaje. Si el producto va en la mano o sobre una persona, se combina con `02-producto-en-mano.md`; si la etiqueta importa, con `03-etiqueta-fiel.md`.

## Qué pedir
- Medidas de cada producto (alto, ancho, fondo, tapa) y de qué fuente salen; una foto limpia de cada uno, de frente y sin recortes cortados.
- Qué escena quiere (superficie, ambiente, formato, nº de imágenes). Si no lo dice, propón una composición natural y avisa de que se cambia gratis.
- Si dispone de una foto de la marca o una imagen que le gustó, como guía de ambiente (se describe en palabras; no se manda como referencia).

## Qué hace Blender
1. Un bloque por producto con su silueta real (`loft`, `cilindro`, `caja`), un color plano por producto y la tapa en el mismo color más oscuro. Medidas y leyenda arriba del script.
2. Composición natural con 1 a 2 cm de aire, cámara de 85 mm a distancia de fotógrafo.
3. Tres renders: con regla, limpio y, si se va a controlar, de identificación.
4. El usuario aprueba el previs limpio.

## Qué hace la IA
Recibe el previs limpio como Image 1 y **una foto real por producto**. El prompt traduce cada color a su producto (código de colores) y pide superficie, luz y estilo con palabras. Siguiendo `references/03-reglas-de-prompting.md`: el previs manda en tamaños y disposición, las fotos en todo el detalle.

## Paso opcional: mejorar la luz
Si el usuario echa en falta una luz más cuidada tras fijar la escala, puede hacerse **una generación extra** con Nano Banana 2.1, Seedream 5.5 u otro modelo, partiendo de la imagen ya aprobada y editando solo la luz («Change only the lighting; keep every object, size, position and label identical»). Es opcional y no hace falta en la mayoría de casos. Si la luz importa desde el principio, usa `07-direccion-de-luz.md`.

## Comprobar
Superposición al 50 % con el previs (`scripts/superponer.py`); productos del mismo tamaño relativo que el previs; letra pequeña ampliada. Si la etiqueta falla, `03-etiqueta-fiel.md`.

## Salida
Foto del bodegón con los tamaños correctos, el previs y la comparativa, los créditos gastados y lo que quede provisional (medidas estimadas).

## Sin medidas oficiales
Estímalas con proporciones de las fotos y el volumen del envase, márcalas como provisionales, dilo al usuario y pídele que mida con una regla. Una escala con medidas estimadas no es una garantía de escala real.
