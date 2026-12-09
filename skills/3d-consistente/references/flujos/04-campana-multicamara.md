# Flujo · Campaña multicámara

**Estado: probado.** Problema: pedir varias fotos de un mismo set a la IA da cada una en un decorado, con los productos en otro orden y desde un ángulo que no controlas.

## Cuándo usarlo
Varias fotos del mismo set, desde ángulos distintos, para una campaña, un catálogo o una web. Aquí el protagonista es el producto y el set es sencillo; para construir un espacio grande y mantenerlo con personas dentro existe la skill `entorno-consistente`, independiente de esta.

## Qué pedir
- Tipo de espacio o superficie y ambiente (lo que se ve alrededor), cuántos planos y qué se ve en cada uno. Si no lo dice, propón un set típico y avisa de que se cambia gratis: general, picado tres cuartos, a ras de superficie a contraluz, detalle y cenital.
- Fotos reales de cada producto, y la etiqueta si importa.
- Formato único para todo el set.

## Qué hace Blender
1. Construye **una sola vez** el decorado a medidas creíbles (encimera, pared, ventana como fuente de luz) y coloca los productos con la escala del flujo `01-escala-real.md` (se pueden traer de ese `.blend` con `bpy.data.libraries.load`).
2. **Cámaras con nombre y óptica real**, todas en la misma proporción: general (35 mm), tres cuartos (50), cenital (50), detalle (85), lateral (35). Nombre con clave y descripción (`Cam_02_picado_tres_cuartos`). `encuadrar(...)` y `camaras.py`.
3. Un render limpio y un pase de identificación por cámara (`scripts/blender/render_pases.py`), con un estado por vista si hace falta mover un objeto en un plano (`scripts/blender/estado_vista.py`).
4. Una hoja con todas las cámaras para que el usuario apruebe los encuadres.

## Qué hace la IA
Cada foto se genera **desde el render de su propia cámara** (Image 1) más las **fotos reales** de los productos; el look (luz, superficie, ambiente) va **en palabras**, con el mismo vocabulario de cámara y la misma luz en todas. **No se pasa como referencia el máster ni ninguna foto anterior** como look: la IA repite su encuadre en vez de seguir la cámara pedida. El prompt dice «the same room photographed from another angle in the same session» y fija los materiales con las mismas palabras en todas.

Cada cámara se describe con cuerpo, óptica y diafragma («cinema camera, 85 mm, f/2.8, shallow depth of field»), con una óptica distinta por plano si el plano lo pide.

## Comprobar
Cada foto con su previs (superposición al 50 %) y todas juntas en una hoja: las mismas paredes, el mismo mueble, los mismos objetos en los mismos sitios relativos (si un objeto está delante de otro en un plano, está delante en todos), las mismas etiquetas. El control de contornos (`scripts/control_contornos.py` pinta sobre cada foto los contornos de su pase de identificación) deja ver si algo se ha movido: nada debe moverse entre fotos. Los planos de arriba (cenital) son los más flojos: mira ese con más cuidado y genera dos.

## Salida
Las fotos del set, la hoja de campaña (`scripts/control_contornos.py` la monta con el logo), el previs de cada cámara y los créditos gastados.
