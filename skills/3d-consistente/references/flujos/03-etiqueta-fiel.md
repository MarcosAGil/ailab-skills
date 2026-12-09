# Flujo · Etiqueta fiel

**Estado: probado.** Problema: la IA reescribe los textos, deforma los logos o coloca la etiqueta donde quiere (pegada al tapón, desviada a un lado, asimétrica).

## Cuándo usarlo
Siempre que un producto lleve texto, logo o gráfica que deba ser exactamente el real. Se combina con cualquier otro flujo.

## Qué pedir
- El **arte de la etiqueta** (el archivo de la marca). Si no existe, una **foto frontal limpia, de buena resolución y completa** del producto. Un recorte al que le falte un trozo (la punta de un tapón, un borde) deforma la forma y las sombras: si está cortada, se pide otra.
- Una medida real del producto (su alto o su ancho) para pasar píxeles a milímetros.

## Qué hace Blender
1. **Tener la etiqueta enderezada.** Del arte directamente; o de la foto con `scripts/etiqueta_desde_foto.py` (esquinas leídas con `scripts/cuadricula_medicion.py`), que le quita la perspectiva y la deja a escala.
2. **Sacar la posición de la foto, en milímetros.** `scripts/posicion_etiqueta.py` convierte las cajas de la foto (producto y etiqueta) y el alto real del producto en: ancho, alto y centro de la etiqueta, y su distancia a la tapa, a la base y a cada lado. Se conservan **todas las distancias y márgenes**: la etiqueta debe quedar exactamente donde está en el producto real, centrada si lo está en el real, nunca pegada a una pieza ni desviada.
3. **Colocarla** con `etiqueta(obj, imagen, ancho_mm, alto_mm, centro_z_mm, centro_x_mm, forma="plana"|"cilindrica", radio_mm=..., lado=...)` en `scripts/blender/etiqueta.py`. Plana para caras planas; cilíndrica para envolver un bote (el ancho es el largo del arco y no puede pasar de media vuelta: un envoltorio completo se parte en caras). Etiqueta delante y detrás: una llamada por lado.
4. **Comprobar la colocación** con una vista casi frontal de óptica larga (135 mm) y mirarla junto a la foto real: márgenes, simetría izquierda-derecha, distancia al tapón y a la base. Es una comparación visual lado a lado (`scripts/superponer.py` deja una hoja con las dos): si no coincide, se corrige la cifra y se reenvía el script. Un producto de vidrio, brillante o transparente refleja y deforma la etiqueta: se revisa con más cuidado.
5. **Render con Cycles** (`escena_cycles`) con la vista Standard; si se quema, baja la luz antes de tocar el material. Punto de partida para producto claro: sol de 2 a 2,5 y mundo de 0,3, y se ajusta mirando. Dos salidas: la escena completa y los productos solos con transparencia (`fondo_transparente`).

## Qué hace la IA
- **Plano detalle o medio** (la etiqueta se ve grande): se manda el render con la etiqueta puesta como Image 1 (manda en la disposición, el tamaño y dónde está la etiqueta) y el **arte o la foto real de la etiqueta como otra imagen con su función escrita**: «copy the label text, logo and layout exactly from Image 2, placed as in Image 1». La IA suele conservar la etiqueta nítida sin pegar nada.
- **Plano general** (la etiqueta se ve pequeña) y siempre que la IA siga fallando: primero prueba a repetir con el prompt ajustado. Si no sale, **último recurso y con permiso del usuario**: componer encima el producto de Blender (`scripts/componer_producto.py`), de modo que la etiqueta es exacta. Se avisa de que el producto conserva el aspecto más limpio y plano de un render; si el usuario quiere unificarlo, se hace una pasada de armonización con la IA (la composición como Image 1, «keep every text, logo and label exactly as is; only unify light, grain and reflections») y se comprueba que no ha cambiado ningún texto.

El prompt pide mantener los productos alineados con Image 1, no redibujar textos y cambiar solo superficie, luz y sombras.

## Comprobar
Recorte al 100 % de la letra pequeña, comparándola letra a letra con el arte; el logo en su sitio; la etiqueta en el mismo lugar que en la foto real. En una composición, mira los bordes (un filo fino si la IA dibujó el objeto algo más grande).

## Límites
Con etiquetas muy curvas o productos muy reflectantes, la proyección se deforma en los bordes. Los textos legales diminutos no se garantizan en planos generales.
