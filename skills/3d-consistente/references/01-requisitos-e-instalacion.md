# 01 · Requisitos e instalación

Antes de nada: `bash <skill>/scripts/comprobar_entorno.sh`. Dice qué está bien, qué falta y el comando exacto para instalarlo. No instala nada ni gasta créditos.

## Dependencias

| Dependencia | Para qué | Cómo se instala |
|---|---|---|
| Claude Code (con un modelo capaz de escribir código) | Orquesta todo y escribe los scripts | https://claude.ai/download |
| Blender 4.2 o superior (validado en 5.2.3 LTS) | Previs, cámaras, etiquetas y luz | `brew install --cask blender` o https://www.blender.org/download/ |
| Python 3 con Pillow | Superposiciones, composición, recortes, hojas | `python3 -m pip install --user Pillow` |
| Node.js 18 o superior | CLI de AILAB | `brew install node` |
| Plugin `ailab` de Ailendra Labs y cuenta con créditos | Generar imágenes y usar Image Prompter | Plugin de la comunidad; el usuario hace `login` |
| ffmpeg (opcional) | Vídeo del previs, GIFs, hojas de contactos | `brew install ffmpeg` |
| MCP de Blender (opcional) | Blender abierto y a la vista mientras se trabaja | ver abajo |

Sistema validado: macOS en Apple Silicon. En Windows o Linux cambian la ruta de Blender y los comandos `open` y `brew`.

## Dos formas de ejecutar Blender

1. **En segundo plano (siempre disponible).** Cada paso es un script `.py`:
   ```bash
   /Applications/Blender.app/Contents/MacOS/Blender -b <archivo.blend> --python paso.py
   ```
   Sin interfaz. Usa **rutas absolutas** para los archivos de salida: la carpeta de trabajo de Blender no es la tuya. Un script de arranque carga las funciones con `exec(open("<skill>/scripts/blender/producto.py").read())`.
2. **En vivo con el MCP de Blender (recomendada si el usuario quiere ver Blender).** Instalación, en este orden:
   - `curl -LsSf https://astral.sh/uv/install.sh | sh` (instala `uv`) y abre una terminal nueva.
   - `uvx mcp-for-blender install-addon`, y en Blender: Preferencias > Add-ons > activar "Blender MCP" > Start MCP Server (escucha en `127.0.0.1:9876`).
   - `claude mcp add blender -s user -e DISABLE_TELEMETRY=true -e BLENDER_MCP_DISABLE_TELEMETRY=true -- uvx mcp-for-blender` (el nombre va antes de los `-e`) y reinicia la sesión.
   - Si Blender está cerrado, ábrelo tú (`open -a Blender "<archivo.blend>"`) y espera al puerto 9876. No le pidas al usuario que lo abra.
   - Si sale `No module named 'blender_mcp'`, el archivo del addon tiene que llamarse `blender_mcp.py` dentro de la carpeta de addons de esa versión de Blender.

El MCP, si lo hay, también permite mirar lo que ve la cámara con `mcp__blender__look`.

## AILAB

- `login` y `doctor` los ejecuta **el usuario** en su terminal, con la ruta del plugin. Nunca se pide ni se pega un token en el chat ni se leen `~/.config/ailendra/` o `~/.config/ailab/`.
- La sintaxis vigente la da `node <ailab>/scripts/ailab.mjs guide`. Consúltala ante cualquier duda: la CLI se actualiza sola.
- Los scripts `scripts/generar_imagen.sh` y `scripts/pedir_prompt.sh` usan la skill `ailab` clásica. Si la cuenta del usuario está en AILAB V2, se usa la skill `ailab-v2` con los mismos pasos (preparar, enseñar coste, enviar) según su `guide`.

## Reglas al escribir código para Blender

- Busca nodos por tipo (`n.type == "BSDF_PRINCIPLED"`), no por nombre: la interfaz puede estar en otro idioma.
- Pon el color en el nodo (render) y en `o.color` (previs de Workbench). `pintar()` lo hace.
- Carga tus funciones en cada ejecución: el espacio de nombres no siempre persiste.
- Las tandas largas (Cycles, secuencias) se lanzan en segundo plano o por partes; un MCP corta por tiempo.
- Cycles tarda: en CPU, minutos por imagen a resolución alta. Prueba a baja resolución y pocas muestras, y lanza el definitivo cuando el encuadre esté aprobado. Dentro de la app de Blender con GPU es bastante más rápido.
- Antes de un cambio grande, `guardar_version(...)`: nunca sobrescribas la versión que ya generó imágenes aprobadas.
