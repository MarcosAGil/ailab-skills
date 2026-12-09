# 05 · Control de calidad y corrección

Cada imagen generada se revisa antes de enseñarla. No se mide nada: se **comprueba** que lo que debe ser igual lo es. Mira tú cada imagen y di con honestidad qué has comprobado y qué no.

## Qué se comprueba (en todos los flujos)

1. **Encaja con el previs.** `python3 -I scripts/superponer.py previs.png generada.png control/sup.jpg` (al 50 %). Si hay dobles contornos, algo se ha movido, ha cambiado de tamaño o de forma. Con `scripts/control_contornos.py` se pintan en cian los contornos del pase de identificación sobre la imagen: un producto que se sale de su línea ha cambiado.
2. **Logos, etiquetas y textos en la misma posición** que en el producto real: mismo sitio, misma orientación, mismos márgenes y letras correctas. Compara con la foto real, ampliando al 100 % la letra pequeña.
3. **Detalles correctos:** formas, tapones, cierres, colores, acabados, cantidad de objetos y lo que lleva cada uno.
4. **Nada añadido, quitado ni cambiado:** objetos nuevos, texto inventado, un producto que desaparece o se duplica, una mano de más.
5. **Realismo:** que no tenga aspecto render ni plástico (materiales, reflejos, sombras).
6. **Entre varias imágenes del mismo set:** los mismos objetos en los mismos sitios relativos, el mismo decorado, las mismas etiquetas. Una hoja con todas lado a lado lo deja a la vista (`scripts/control_contornos.py` monta `hoja_campana.jpg`).

Lo que no se puede juzgar en miniatura (letra pequeña) se amplía; lo que no se ve en fotogramas sueltos (movimiento, audio) se dice que no se ha verificado.

## Corregir, de menos a más coste

1. **Prompt:** si el fallo es de una instrucción que faltaba (un recuento, una exclusión, una función de referencia), se corrige el prompt y se repite **solo esa imagen**.
2. **Edición corta:** la imagen aprobada como Image 1 y un prompt corto con solo lo que cambia («Change only the cap of the product; keep everything else identical»).
3. **Parche local:** si el modelo toca de más, `scripts/mascara.py` crea la máscara de la zona y `scripts/componer_parche.py` pega solo esa zona sobre la original: lo de fuera conserva los píxeles.
4. **Componer el producto de Blender encima** (`scripts/componer_producto.py`): último recurso para etiquetas y logos que la IA no consigue copiar, y solo con permiso del usuario, porque el producto conserva aspecto de render. Ver `references/flujos/03-etiqueta-fiel.md`.
5. **Repetir la imagen** con otro modelo o ajustando referencias.

Una corrección que no se puede arreglar se explica al usuario con las opciones; no se promete.

## Antes de entregar

Hoja con previs y resultado, la lista de lo comprobado y de lo no verificado, y cualquier desvío conocido (producto algo más grande, luz distinta, etiqueta pegada), con su propuesta de arreglo.
