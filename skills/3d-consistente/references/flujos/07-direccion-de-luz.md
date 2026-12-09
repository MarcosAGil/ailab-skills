# Flujo · Dirección de luz

**Estado: probado con sol duro.** Luz suave de ventana o varias fuentes, sin probar. Problema: no se controla de dónde viene la luz ni hacia dónde y cuánto caen las sombras.

## Cuándo usarlo
Cuando al usuario le importa la dirección y la longitud de la sombra: que varias fotos de una campaña compartan luz, que sea «luz de atardecer desde la izquierda», o elegir entre varias luces viéndolas antes de generar. No es el paso opcional de «mejorar la luz» de `01-escala-real.md`: aquí la luz se define desde el principio.

## Qué pedir
De dónde viene la luz y cuánta dureza quiere (hora del día, ventana, foco). Si no lo dice, ofrece dos o tres opciones **renderizadas** en el previs: se eligen mejor viéndolas.

## Qué hace Blender
La escena a escala del flujo `01-escala-real.md` con un sol definido por **dos números** (`scripts/blender/luz.py`):
- `altura`: grados sobre el horizonte. La sombra mide: alto del objeto / tan(altura). Baja = sombras largas.
- `desde`: de dónde viene, vista desde arriba: 0 = del fondo, 90 = de la derecha, 180 = de la cámara, 270 = de la izquierda.

`sol(altura, desde)` compensa la energía con 1,5 / sin(altura) para que un sol alto no queme la mesa. Cycles (`escena_cycles`) con los colores planos del código de colores pero con **sombras reales**; mesa gris claro y relleno de mundo bajo (`fondo_mundo`) para que la sombra se lea. Para luz suave, `caja_luz(...)`.

## Qué hace la IA
Prompt de edición como en el flujo de campaña, con el render y las fotos reales de los productos, y un bloque LIGHT: de dónde viene la luz, hacia dónde caen las sombras y su longitud relativa («about twice as long as the objects are tall»), más «keep the light direction and the outline of every shadow exactly as in Image 1». La IA añade además la temperatura de color de esa hora.

## Comprobar
Superposición al 50 % del previs con el resultado: las sombras deben coincidir en dirección, longitud y forma (también la sombra de una tapa sobre el contenido o de un objeto sobre otro).

## Límites
Probado con sol duro. Con luz suave de ventana o varias fuentes, puede salir con otra sombra: se avisa y se compara siempre con el previs.
