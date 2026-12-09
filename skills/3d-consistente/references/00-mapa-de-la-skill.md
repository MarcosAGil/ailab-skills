# 00 · Mapa de la skill

| Ruta | Qué es |
|---|---|
| `references/01-requisitos-e-instalacion.md` | Dependencias, instalación, Blender en vivo o en segundo plano |
| `references/02-previs-en-blender.md` | Cómo construir y renderizar el previs de cualquier producto |
| `references/03-reglas-de-prompting.md` | Cómo escribir el prompt, qué se manda como referencia y cómo preguntar |
| `references/04-generacion-ailab.md` | Modelos, formatos, costes, secuencia y recuperación de tareas |
| `references/05-control-de-calidad.md` | Cómo revisar cada imagen y cómo corregir |
| `references/06-problemas-frecuentes.md` | Síntoma, causa y solución |
| `references/flujos/` | Una receta por flujo (ver tabla de `SKILL.md`) |
| `assets/plantillas/brief-image-prompter.md` | Brief para pedir el prompt a Image Prompter |
| `assets/plantillas/prompts-base.md` | Esqueletos de prompt de reserva por tipo de imagen |
| `assets/plantillas/preguntas-de-encargo.md` | Qué preguntar al usuario según el caso |
| `assets/plantillas/medidas.md`, `assets/plantillas/leeme.md` | Tabla de medidas y ficha de entrega del proyecto |
| `scripts/comprobar_entorno.sh` | Comprobación de dependencias (paso 0) |
| `scripts/blender/producto.py` | Escena, formas de producto, regla, mesa, render, pase de identificación |
| `scripts/blender/etiqueta.py` | Etiqueta o logo real sobre un producto, por medidas |
| `scripts/blender/luz.py` | Sol dirigido, caja de luz, relleno |
| `scripts/blender/camaras.py` | Cámaras con óptica real y `encuadrar` |
| `scripts/blender/cuerpo.py` | Maniquí de bloques (cabeza, torso, brazo, mano) |
| `scripts/blender/animacion.py` | Ruta de cámara, temblor, secuencia de render |
| `scripts/blender/render_pases.py`, `scripts/blender/estado_vista.py` | Pases por cámara y estados por vista |
| `scripts/generar_imagen.sh`, `scripts/pedir_prompt.sh` | Generación y Image Prompter con AILAB (gastan créditos) |
| `scripts/superponer.py`, `scripts/control_contornos.py`, `scripts/componer_producto.py` | Control visual y composición |
| `scripts/etiqueta_desde_foto.py`, `scripts/posicion_etiqueta.py`, `scripts/cuadricula_medicion.py`, `scripts/muestrear_colores.py` | Sacar la etiqueta, su posición en mm y los colores de las fotos |
| `scripts/recortar_proporcion.py`, `scripts/hoja_referencias.py` | Recortar a la proporción pedida y juntar fotos en una hoja |
| `scripts/mascara.py`, `scripts/componer_parche.py`, `scripts/gif_comparativa.py` | Corrección local y GIFs |
| `assets/marca/`, `assets/AILL.png` | Logo de Ailendra Labs |

## Carpeta de proyecto

Una por encargo, dentro del directorio de trabajo del usuario: `<proyecto>/3D-<nombre>/`.

```text
referencias/        fotos reales del producto, arte de etiquetas, fotos de personas autorizadas, referencias de estilo
medidas.md          cada producto: medidas, de dónde salen (oficial, estimada o provisional) y qué falta confirmar
blender/            el .blend y versiones/ (una por vuelta; nunca se sobrescribe lo que ya generó imágenes aprobadas)
renders/            previs con regla, previs limpio, pases de identificación, renders con transparencia
prompts/<imagen>/   brief.md, prompt.txt y la respuesta de Image Prompter
generaciones/       <modelo>_<NN>_<descripcion>.png, en orden de generación
control/            superposiciones, contornos y hojas de campaña
LEEME.md            qué hay, qué modelo y prompt dio cada imagen y créditos gastados
```
