# 02 · Previs en Blender

El previs es el andamio: da a la IA lo que ella inventa mal (tamaño, disposición, forma general, cámara) y se itera gratis. Funciones en `scripts/blender/producto.py` y `scripts/blender/camaras.py`.

## 1. Medidas: de dónde salen

Por orden de fiabilidad, y se anota en `medidas.md` cuál se usó con cada producto:

1. **Oficiales** (ficha del fabricante, web de la marca, caja).
2. **Medidas por el usuario** con una regla, si no hay oficiales.
3. **Estimadas** desde las fotos (proporciones respecto a un objeto de tamaño conocido) o desde el volumen del envase. Se marcan como **provisionales**, se avisa al usuario y se dejan las cifras arriba del script para corregirlas. Nunca bloquees el trabajo por esto, pero nunca presentes una estimación como un dato.

Sin medidas, la escala del resultado no es fiable: dilo.

## 2. Construir cada producto

1 unidad de Blender = 1 metro. Los scripts de producto, etiqueta, luz, cuerpo y animación aceptan **milímetros**; `camaras.py` y `estado_vista.py` aceptan **metros** (cada firma lo indica). Origen de cada objeto: centro de su base. Z es arriba y la mesa es z = 0.

`loft` une secciones y sirve para casi cualquier producto. Cada sección lleva `z`, `w` (ancho), `d` (fondo) y `n` (forma: 2 = elipse o círculo, 4 = cuadrado de esquinas redondeadas, 8 o más = casi rectángulo).

| Producto | Cómo se describe |
|---|---|
| Cilindro (bote, lata, vela) | `cilindro(nombre, diametro, alto, ...)` |
| Frasco con hombro y cuello | Secciones circulares que bajan de ancho: cuerpo, hombro, cuello |
| Tubo aplanado | Secciones con `d` pequeño y `n` entre 3 y 6; el sellado, una sección casi plana arriba |
| Caja, estuche, tarro cuadrado, neceser rígido | `caja(nombre, ancho, fondo, alto, ..., esquina=...)` |
| Bolsa o neceser blando | Secciones con `n` bajo y ancho variable |
| Tapa o pieza aparte | Otro objeto con el mismo color más oscuro (`oscurecer`) y `agrupar(...)` para moverlo con el cuerpo |

`medidas_mm(objeto)` devuelve ancho, fondo y alto reales: compáralos con la tabla de medidas. `solapes(objetos)` detecta productos que se atraviesan.

Qué NO modelar: texto (va en el flujo de etiqueta fiel), piezas opcionales que no deban aparecer (lo que existe en Blender aparece en la imagen: una tapa abierta, un precinto) y detalles que ocultará la cámara. Sí importa la silueta: es lo que la IA copia.

## 3. Código de colores

Un color plano y distinto por elemento, y una leyenda escrita arriba del script y en `medidas.md`: "magenta = tubo, naranja = frasco, cian = tarro...". Es el idioma con el que luego se le dice a la IA qué es cada bloque. Tapas y piezas secundarias, el mismo color más oscuro. Motor Workbench, color de objeto, vista **Standard** (sin ella los colores salen apagados y la IA los confunde).

## 4. Composición

- Natural, no en fila (la fila solo vale para una ficha de medidas): unos productos de pie, otros tumbados (`tumbar`), triángulos, **uno o dos centímetros de aire** entre ellos. «Dispersos» es la queja habitual: júntalos y acerca la cámara.
- Un objeto delante de otro respeta cómo se vería en la realidad: lo que está delante tapa lo que está detrás.
- Comprueba `solapes(...)` y mira el render: los fallos típicos son objetos que se atraviesan y encuadres descentrados.
- Si hay una escena de referencia (la foto de la marca, una tirada de la IA que gustó), copia su disposición con las medidas reales.

## 5. Cámara

Óptica real de fotógrafo: sensor 36 mm. Producto pequeño o bodegón, 85 mm a 0,5 a 0,8 m; retrato, 85 mm; visión general de un set, 35 a 50 mm. `encuadrar(nombre, objetos, lente, direccion, margen)` la coloca a la distancia justa para que todo quepa. Cambiar de formato (4:5, 9:16, 16:9, 1:1) pide reencuadrar, no solo cambiar la resolución. **El render se hace en la misma proporción que se pedirá al modelo.**

## 6. Los renders

| Render | Para qué |
|---|---|
| Con regla (`regla(...)`, tira de 1 cm, y una vista frontal) | Comprobar medidas con el usuario. No va a la IA |
| Limpio (`mostrar("Regla", False)`) | Es el que se manda a la IA como Image 1 |
| Identificación (`renderizar_id(ruta)`) | Un color por objeto, sin luz: de aquí salen los contornos del control |
| Con transparencia (`fondo_transparente(mesa)`) | Los productos solos, para componer encima de la IA |
| Cycles (`escena_cycles`) | Cuando importan materiales, etiqueta o sombras reales |

Mira cada render tú antes de enseñarlo. Con varias cámaras, `scripts/blender/render_pases.py` saca el render limpio y el pase de identificación de cada una (en la resolución de la escena), y `scripts/blender/estado_vista.py` permite mover un objeto o mostrar uno solo en una vista sin tocar el resto.

## 7. Aprobación

El usuario aprueba el previs limpio antes de gastar créditos. Cada vuelta, versión nueva (`guardar_version`). Si cambia una medida, se corrige el número arriba del script y se reenvía: la escena entera se rehace.
