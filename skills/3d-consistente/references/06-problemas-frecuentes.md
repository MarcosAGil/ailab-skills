# 06 · Problemas frecuentes

| Síntoma | Causa habitual | Solución |
|---|---|---|
| Los productos salen con tamaños inventados | Sin previs o sin medidas, o medidas provisionales | Previs a escala con medidas reales, comprobadas con la regla |
| El resultado se parece al previs: plástico, aspecto 3D | El render se tomó como look, o las fotos reales no pesan | Prompt: Image 1 solo de disposición y tamaño; materiales y detalle desde las fotos reales; realismo pedido en positivo |
| La IA vuelve a los tamaños o formas erróneos | Se mandó como referencia una imagen de IA con esos fallos | Quitarla; el look, en palabras |
| La IA repite el encuadre de una foto anterior | Se mandó el máster o una vista anterior como referencia | Quitarla; render de la cámara de esa vista + fotos reales + look en palabras |
| La IA no sigue el previs | Función de cada referencia ambigua, o demasiadas referencias | Reescribir las funciones (qué gobierna y qué ignora) y reducir a las necesarias; la proporción del modelo = la del render |
| Etiqueta o logo reescritos, con letras raras | Plano general o etiqueta pequeña | Flujo etiqueta fiel: detalle con la etiqueta real o composición del producto de Blender encima |
| Etiqueta mal colocada: pegada al tapón, desviada, asimétrica | Posición puesta por ojo, o foto del producto con el recorte cortado | Sacar la posición en mm desde la foto real y comprobar simetría y márgenes; pedir una foto completa si el recorte está cortado |
| Se copian muestras, manchas o polvo de la foto del producto | La foto trae restos alrededor | Prompt: «take only the product's appearance; ignore swatches, dust and marks» |
| La luz queda plana tras corregir la escala | El previs no lleva información de luz | Opción de una generación extra solo de luz (flujo escala real) o flujo dirección de luz |
| Falta o sobra un objeto | Sin recuento en el prompt | Añadir recuentos y «do not add or remove anything» |
| Dos productos fusionados o uno duplicado | Objetos que se atraviesan en el previs o muy juntos | `solapes(...)` y separar 1 a 2 cm |
| La mano o el gesto salen mal | Izquierda y derecha ambiguas, pose antinatural en el previs | Lados «de la persona», pose más natural, generar al menos dos |
| La persona no se parece a su foto | La pose o el previs pesaron más que la hoja | Hoja de identidad como referencia propia y explícita; probar otra tirada |
| Vistas extremas (cenital, contrapicado) más flojas | Perspectiva muy distinta a la de las fotos de producto | Solo previs + fotos de producto; describir la vista; generar dos |
| El modelo devuelve otra proporción | El modelo no admite la pedida | Pedir la más cercana y recortar; revisar con `superponer.py` |
| El previs sale apagado | Vista de color distinta de Standard | `escena_previs` ya la fija; no cambiarla |
| El render de Cycles tarda mucho | CPU y resolución alta | Probar a resolución baja y pocas muestras; el definitivo, en la app con GPU |
| Una tarea se queda sin archivo o da timeout | Fallo del proveedor o de la descarga | `status <id>`; no generar otra |
