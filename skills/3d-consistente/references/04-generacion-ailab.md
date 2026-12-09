# 04 · Generación con AILAB

Todo pasa por el plugin de AILAB (`ailab`). Ruta de la CLI:

```bash
A=$(ls -d ~/.claude/plugins/cache/ailendra-labs/ailab/*/skills/ailab | sort -V | tail -1)
node $A/scripts/ailab.mjs guide      # guía vigente (sin gasto): consúltala ante cualquier duda
node $A/scripts/ailab.mjs info <modelo>   # parámetros y tarifas de hoy de un modelo
```

## Reglas de dinero (obligatorias)

- Solo se gasta con una petición directa del usuario en el chat. Antes de cada tanda, enseña el alcance: modelo, cuántas imágenes, cuántas consultas a Image Prompter y el coste que da la CLI, y espera el sí. Los scripts lo imponen: `preparar` no cobra y `enviar` cobra. Otra tanda, otro modelo o más imágenes se preguntan de nuevo.
- `prepare` y `assistant-prepare` no cobran; `submit --confirmed` y `assistant-submit --confirmed` sí.
- **Los precios los da siempre AILAB** (`prepare`, `info`). No los cites de memoria ni los calcules a mano; esta skill no lleva tarifas.
- Los modelos «CARO» se avisan con modelo, coste y archivos antes de enviar.
- Un tope de créditos que fije el usuario se respeta; una estimación tuya no es un tope.
- Nunca pidas, leas ni pegues tokens. El usuario hace `login` en su terminal.
- HTTP 429 («limitado temporalmente»): espera lo que diga la CLI y **un solo** reintento. Nada de bucles ni envíos en paralelo.
- Un envío incierto o un timeout se recupera con `status <id>`. No generes otra para «arreglarlo»; un timeout del proveedor no cobra (compruébalo con `balance`).
- Un fallo repetido del proveedor: no insistas, díselo y pregunta si espera o prefiere otro modelo.

## Modelos

Se recomiendan dos, pero **no son obligatorios**: sirve cualquier modelo de imagen de AILAB que admita imágenes de referencia (`models` y `info` lo dicen). Lo que importa es que haya un modo de edición con referencias, que acepte la proporción del render y que el prompt cite las imágenes por orden.

| Modelo | Id | Notas de uso |
|---|---|---|
| Nano Banana 2.1 | `nano-banana-2-1` (modo `edit`) | Hasta 14 referencias, 1K a 4K, incluye 4:5. Suele respetar bien silueta y posición. Es el que usa el script si no se indica otro |
| Seedream 5.5 | `seedream-5-5` (modo `i2i`) | Hasta 10 referencias, 1K o 2K, sin 4:5 (usa 3:4 y recorta). Luz a veces más cinematográfica, y puede acercar algo el encuadre |

El script usa uno por defecto solo por comodidad: cuál rinde mejor depende del caso y de la imagen, así que **no des un ganador por supuesto**. Si el usuario quiere comparar, genera dos con cada modelo con el mismo prompt y las mismas referencias, y compáralos con `scripts/superponer.py`; el resultado se mide contra el previs y contra las fotos reales, no al gusto. Otros modelos (Ideogram, GPT Image...) se pueden probar igual si el usuario los pide; consulta su `info` y avisa de que no están validados en este método.

## Generar una imagen (dos fases)

```bash
# 1) Preparar: NO cobra. Muestra el coste. Enséñaselo al usuario y espera su sí.
MODELO=nano-banana-2-1 RESOLUCION=2K PROPORCION=4:5 \
  bash <skill>/scripts/generar_imagen.sh preparar <prompt.txt> <carpeta_nueva> render_limpio.png foto_producto_1.png foto_producto_2.png
# 2) Enviar: cobra. Solo tras el sí.
bash <skill>/scripts/generar_imagen.sh enviar <carpeta_nueva>
```

- Usa una **carpeta nueva por imagen** (por ejemplo `prompts/<imagen>/<modelo>`): si ya tiene imágenes, el script se niega, para no dar por buena una generación vieja. Guarda el manifiesto y el ID de la tarea (`tarea.txt`) para recuperarla con `status` sin volver a cobrar.
- El orden de las imágenes es el del prompt (`Image 1`, `Image 2`...). Image 1 es el previs limpio.
- Imágenes de más de unos 5 MB, pásalas a JPG de unos 2K antes de subir (los PNG pesados tardan más).
- Si el modelo no admite la proporción del render (Seedream no tiene 4:5): pide la más cercana (3:4) y recorta al centro con `scripts/recortar_proporcion.py <entrada> <salida> --proporcion 4:5`, y comprueba con `scripts/superponer.py` que sigue encajando con el previs.
- Cuando la imagen se apruebe, cópiala a `generaciones/<modelo>_<NN>_<descripcion>.png` y apunta en `LEEME.md` (plantilla `assets/plantillas/leeme.md`) el prompt, las referencias y el coste.

## Secuencia en varias imágenes

| Caso | Image 1 (composición) | Resto (aspecto) |
|---|---|---|
| Una imagen | Previs limpio | Una foto real por producto |
| Varias vistas del mismo set | El render de **esa** cámara | Las mismas fotos reales; el look, en palabras |
| Imagen con persona | Previs con maniquí | Hoja de la persona + foto del producto |
| Corrección | La imagen aprobada que se corrige | Solo la referencia de lo que debe cambiar |

## Entrega

Prompt exacto enviado, previsualización de cada imagen, `Guardado en:` con la ruta absoluta de cada archivo, créditos gastados y qué se ha verificado y qué no. No afirmes que existe un archivo si la descarga falló.
