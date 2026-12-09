---
name: 3d-consistente
description: "Skill oficial de la comunidad de Ailendra Labs, parte del sistema de producción audiovisual de AILAB. Método para que una IA de imagen o vídeo respete un producto real: Blender fija la escala, la disposición, la forma general, la cámara y la luz, y la IA pone el realismo usando las fotos reales del producto. Siete flujos con nombre propio: escala real, producto en mano, etiqueta fiel, campaña multicámara, movimiento de cámara personalizado, despiece animado (beta, no usar por ahora) y dirección de luz. Genera con AILAB (Seedream 5.5, Nano Banana 2.1 u otro modelo), siempre con el coste a la vista. Úsala cuando pidan un producto a escala o con sus medidas, con etiqueta o logo fiel, en mano o sobre una persona, varias fotos del mismo set desde distintos ángulos, un movimiento de cámara concreto o controlar de dónde viene la luz, o cuando una imagen de IA haya fallado por tamaño, texto, consistencia o luz, aunque no mencionen Blender."
---

# 3D consistente con Blender + IA · Ailendra Labs

> **Skill oficial de la comunidad de Ailendra Labs.** Sirve para cualquier producto y cualquier marca, y funciona mucho mejor con AILAB: las imágenes las genera el plugin de AILAB (Seedream 5.5, Nano Banana 2.1 u otro modelo) y los prompts los puede escribir Image Prompter. Es autocontenida: todo lo que necesita está dentro de su carpeta, salvo Blender y el plugin de AILAB, que se instalan aparte. Versión 0.1.0, en pruebas.

La IA de imagen y de vídeo inventa lo que no controla: el tamaño real de un producto, dónde está cada objeto, qué dice la etiqueta, de dónde viene la luz, cómo se mueve la cámara. Este método reparte el trabajo:

```
Blender decide lo medible: escala, disposición, forma general, cámara y luz
+ la IA pone el realismo, con las fotos reales del producto como fuente de todos los detalles
= un producto que se ve real y es el de verdad
```

El resultado final **siempre sale de la IA**: quien usa esto busca imagen o vídeo fotográfico, no un 3D. Blender es el andamio, nunca la entrega (la única excepción, de último recurso y con permiso del usuario, es componer encima el producto de Blender cuando una etiqueta no sale bien en la IA). No propongas terminar en Blender porque sea más exacto.

## Regla que vale en TODOS los flujos: el render es una referencia

El render de Blender (el previs) se manda a la IA como **referencia de disposición, tamaño y forma general**: dónde está cada elemento, cuánto mide, qué silueta tiene, desde dónde se ve. **No es referencia de detalle**: etiquetas, logos, textos, texturas, materiales, colores finos y acabado salen de las fotos reales del producto. El previs es plano y de aspecto 3D: si la IA lo copia como look, el producto sale de plástico. Todo prompt debe decir esto con claridad (reglas completas en `references/03-reglas-de-prompting.md`).

Corolarios:

- No se manda como referencia una imagen de IA con fallos de forma o de tamaño, ni el máster de la campaña como referencia de look: arrastran sus errores y su encuadre. El look se describe en palabras.
- La IA debe generar realista y potente: materiales reales, reflejos correctos, fotografía, no aspecto render.
- Si la persona o la marca no ha dado una foto real del producto, se pide: sin ella la IA vuelve a inventar.

## Elegir el flujo

Cada flujo tiene su receta en `references/flujos/`. Se elige por el **problema que el usuario quiere resolver**, no por un número. Si encajan varios, se combinan (escala real y producto en mano casi siempre van juntos).

| Flujo | Problema que resuelve | Receta | Estado |
|---|---|---|---|
| **Escala real** | Los productos salen con tamaños inventados o desproporcionados entre sí | `references/flujos/01-escala-real.md` | Probado |
| **Producto en mano** | El producto no guarda proporción con la mano, la cara o el cuerpo | `references/flujos/02-producto-en-mano.md` | Probado |
| **Etiqueta fiel** | La IA reescribe o desplaza textos, logos y etiquetas | `references/flujos/03-etiqueta-fiel.md` | Probado |
| **Campaña multicámara** | Cada foto de la campaña sale desde un ángulo distinto y no se puede repetir el mismo set | `references/flujos/04-campana-multicamara.md` | Probado |
| **Movimiento de cámara personalizado** | Un movimiento de cámara concreto, largo o imposible no se puede pedir solo con texto | `references/flujos/05-movimiento-de-camara-personalizado.md` | Probado |
| **Despiece animado** | Piezas que cambian de forma o de número al animar un montaje | `references/flujos/06-despiece-animado-beta.md` | **Beta: no usar por ahora; no lo propongas** |
| **Dirección de luz** | No se controla de dónde viene la luz ni cómo caen las sombras | `references/flujos/07-direccion-de-luz.md` | Probado con sol duro |

Si la petición no nombra un flujo, deduce el problema y propón el flujo con una frase. Un flujo "probado" ha funcionado en ensayos reales, pero cada ensayo fue corto: dilo si te lo preguntan y no prometas resultados.

## El proceso común

0. **Entorno.** `bash scripts/comprobar_entorno.sh`: Blender, Python con Pillow, Node, plugin de AILAB y su sesión, ffmpeg y el MCP de Blender (opcional). No instala nada ni gasta. Lo que falte, con el comando exacto en `references/01-requisitos-e-instalacion.md`. El `login` de AILAB lo hace **siempre el usuario** en su terminal.
1. **Encargo.** Entiende el caso y pregunta solo lo que cambia el resultado (guía en `assets/plantillas/preguntas-de-encargo.md`): qué producto o productos, medidas reales, fotos limpias, arte de etiquetas, para qué se usará, formato, cuántas imágenes. Con opciones y una recomendación. Pide siempre lo que la IA no puede adivinar. Carpeta de proyecto en `references/00-mapa-de-la-skill.md`.
2. **Previs en Blender** (`references/02-previs-en-blender.md`). Colores planos distintos por elemento, cámara con óptica real, un render con regla para comprobar medidas y otro limpio. Blender en vivo si hay MCP; si no, en segundo plano.
3. **Aprobación del encuadre.** Enseña el previs y espera el visto bueno. Aquí se itera gratis. **No se gasta un crédito antes de esta aprobación.**
4. **Prompt** (`references/03-reglas-de-prompting.md`): referencias con su función y sus exclusiones, traducción del código de colores, look en palabras. Image Prompter de AILAB o las plantillas de `assets/plantillas/`.
5. **Generación** (`references/04-generacion-ailab.md`). Modelo recomendado: Seedream 5.5 o Nano Banana 2.1, pero vale cualquier modelo de imagen con referencias. Antes de gastar: modelo, cantidad, formato y coste. Con un sí, se lanza.
6. **Control** (`references/05-control-de-calidad.md`). Cada imagen se revisa contra el previs y contra las fotos reales: logos y etiquetas en su posición, detalles correctos, nada añadido, quitado ni cambiado. Lo que falle se corrige o se repite solo esa imagen.
7. **Entrega.** Imagen, prompt exacto, rutas guardadas, créditos gastados y lo que no se ha podido comprobar.

## Cómo preguntar y cómo hablar

El usuario no tiene por qué saber Blender ni prompting. Habla en medidas reales y en lo que se ve, no en nodos ni parámetros. En cada paso: qué has hecho, la imagen, qué problema de la IA resuelve ese paso (muchos usuarios lo enseñan a otros) y qué falta decidir, con opciones y una recomendación. Si algo se desvió, dilo con honestidad y propón cómo corregirlo. Si no puedes comprobar algo (letra pequeña, movimiento, audio), dilo.

## Dinero

- Solo se gasta con una petición directa del usuario en el chat. Antes del primer gasto: modelo, cuántas imágenes o segundos y el coste que da `prepare`. Los scripts de generación van en dos fases: `preparar` muestra el coste sin cobrar y `enviar` cobra. Nunca se envía sin haber enseñado el coste y tener el sí del usuario. Otra tanda, otro modelo o más imágenes se vuelven a preguntar.
- Sin cifras de memoria: el precio lo da siempre la CLI de AILAB (`prepare`, `info <modelo>`).
- Un envío incierto o con timeout se recupera con `status <id>`; nunca se genera otra para "arreglarlo".
- Si el usuario fija un tope de créditos, se respeta; si no lo fija, la estimación tuya no es un límite.

## Con qué skills se combina

- **`ailab`** (o `ailab-v2` si la cuenta ya está en AILAB V2): genera todo. Sin ella, la skill funciona en modo solo previs y prompts.
- **Image Prompter** (asistente de AILAB, con `scripts/pedir_prompt.sh`) y el agente `image-prompter`: escriben el prompt de imagen.
- **`personaje-consistente`**: crea y mantiene al personaje (ficha, hojas de cara y de outfit, voz). Aquí su hoja es la referencia de identidad del flujo producto en mano; esta skill no crea personajes.
- **`entorno-consistente`**: si el producto va dentro de un espacio completo (una tienda, una habitación) y hay que mantener ese espacio, esa skill lo construye; esta fija el producto. Son independientes.
- **`video-prompter`, `estilo-spot-comercial` y las demás skills de estilo, `refinar-prompt` y `adaptar-modelo`**: escriben, auditan y adaptan el prompt de los vídeos del flujo de movimiento de cámara personalizado.

## Límites

No publica, no gestiona campañas, no monta vídeo final ni edita fotos de personas reales sin su permiso. No inventa medidas, textos ni datos de marca: lo que falte se pide o se marca como provisional. Las reglas de la marca del usuario (tono, colores, textos legales) mandan sobre cualquier sugerencia de esta skill.
