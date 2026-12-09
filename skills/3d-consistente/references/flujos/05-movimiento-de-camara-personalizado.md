# Flujo · Movimiento de cámara personalizado

**Estado: probado.** Problema: un movimiento de cámara concreto, largo o imposible (un vuelo que baja, rodea y sube, un plano que cruza un espacio con tráfico) no se puede dirigir solo con texto: la IA de vídeo lo interpreta a su manera.

## Cuándo usarlo
Cuando el usuario sabe cómo quiere que se mueva la cámara y qué debe pasar, y no basta con describirlo. También para un recorrido que deba repetirse igual con otro producto.

## Qué pedir
- La escena, el formato, la duración y **el recorrido de la cámara contado con palabras**, por tramos de tiempo.
- Qué se mueve y a qué velocidad (vehículos, personas, objetos) y qué es el protagonista.
- Las imágenes reales de los sujetos (producto, vehículo, personaje) y, si quiere un look definido, fotos de look aprobadas.

## Qué hace Blender
1. **Entorno y sujetos en bloques de colores planos** (código de colores: protagonista, otros objetos, suelo, edificios...). Es lo que permite al modelo de vídeo distinguir qué es cada cosa.
2. **Ruta de la cámara** con `ruta_camara(...)` (`scripts/blender/animacion.py`): puntos con fotograma, posición y punto de mira, a velocidad constante (interpolación lineal; con Bézier la cámara acelera y frena y atraviesa lo que sigue). Objetos animados también a velocidad constante. Cámara emparentada al protagonista si lo sigue.
3. **Temblor de mano** con `temblor(cam, fuerza)`: el giro tiembla moviendo el punto de mira. Hay que reforzarlo en un tramo si el plano lo pide (por ejemplo, al acercarse a un detalle).
4. **Los fotogramas de cada punto son los tramos del prompt**: márcalos y escribe esos segundos en él (24 fps).
5. Render de la secuencia (`render_secuencia(...)`) y vídeo con ffmpeg: `ffmpeg -framerate 24 -i f_%04d.png -c:v libx264 -pix_fmt yuv420p previs.mp4`. Una hoja de contactos con `ffmpeg -i previs.mp4 -vf "fps=1,scale=480:-1,tile=5x4" hoja.png`.
6. Mira el previs: lo que se ve raro en el previs (un vehículo pegado a otro, un sujeto que se sale de cuadro) sale raro en el vídeo.
7. El usuario aprueba el previs en vídeo antes de gastar.

## Qué hace la IA
Un modelo de vídeo de AILAB que admita **vídeo de referencia** (Seedance 2.5 en modo referencias, Kling 4.0, Wan 3.0, MAGI-2... mira `info <modelo>`). El previs va como referencia de movimiento y de posición de cada elemento; las imágenes de sujetos y de look, como referencias de imagen. Antes de escribir el prompt, mira con `info <modelo>` cómo se sube el vídeo de referencia (campo y límites de duración y tamaño) y enseña el coste con `prepare`: el vídeo de entrada también suele cobrarse; el prompt lo escribe `video-prompter` o la skill de estilo que toque, y `adaptar-modelo` lo lleva al formato del modelo si hace falta. El prompt sigue la estructura del flujo común: referencias con su función («Video 1 es el previs, manda en la cámara, el tiempo y la posición de cada elemento»), traducción del código de colores, la **línea de tiempo por tramos** idéntica al previs, el look y lo que no debe aparecer. Izquierda y derecha, «de pantalla».

Primero un **borrador barato** (el modo de menor resolución del modelo, si lo hay) y se sube de resolución solo el elegido. Una generación nueva a más resolución no es la misma toma: si el usuario quiere «esa misma» con más calidad, se finaliza el borrador con el procedimiento del propio modelo.

## Comprobar
Hoja de contactos del resultado frente a la del previs: la cámara sigue el recorrido, cada elemento va por su carril y nadie se detiene ni desaparece. El **movimiento y el audio no se pueden juzgar en fotogramas sueltos**: dilo.

## Salida
El vídeo, el previs, el prompt exacto, los créditos y lo no verificado. Para quitar o añadir efectos de cámara, se cambia la ruta en Blender y se repite el previs (gratis) antes de volver a generar.
