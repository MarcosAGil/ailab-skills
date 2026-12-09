<p align="center">
  <img src="plugins/ailab/assets/ailab-logo.png" alt="AILAB" width="120">
</p>

# AILAB Skills

Repositorio público oficial de AILAB para Claude Code y Codex: el plugin de AILAB y las skills de
prompting y creación de la comunidad de Ailendra Labs.

> **Beta técnica:** disponible para cuentas de AILAB que tengan habilitado el
> acceso beta. Catálogo, asistentes y actualizaciones se sirven desde AILAB y el
> servidor sigue siendo la autoridad de acceso, saldo y cobro.

Las skills son clientes públicos. Descargar este repositorio no concede acceso a
AILAB, créditos ni credenciales de proveedores. Cada miembro utiliza su propia
cuenta y un token de dispositivo personal y revocable creado desde AILAB.

## Instálalo con tu agente (lo más fácil)

Copia el prompt de [`docs/instalar-con-tu-agente.md`](docs/instalar-con-tu-agente.md), pégalo en una
conversación nueva de Claude Code o Codex y sigue sus pasos. Hay uno para el plugin de AILAB y otro
para las skills de la comunidad.

## Plugin de AILAB

El plugin `ailab` instala la skill `ailab` en Claude Code y en Codex sin copiar carpetas a
mano. Modelos, precios y mejoras llegan solos desde AILAB; el plugin solo cambia cuando tú lo
actualizas.

Claude Code:

```bash
claude plugin marketplace add MarcosAGil/ailab-skills
claude plugin install ailab@ailendra-labs
```

Codex:

```bash
codex plugin marketplace add MarcosAGil/ailab-skills
codex plugin add ailab@ailendra-labs
```

Abre una sesión nueva, ejecuta `login` y `doctor` en tu terminal y pide al agente que prepare
algo con AILAB. La guía completa (macOS, Linux, Windows, sandbox de Codex, actualización y
migración desde la skill manual) está en [`docs/instalacion-plugin.md`](docs/instalacion-plugin.md).

### AILAB V2 (plataforma nueva)

`ailab-v2` es un plugin aparte, para las cuentas ya trasladadas a la plataforma nueva
(`https://ailab.ailendra.com/`). Convive con `ailab`: otra skill, otra credencial y otro estado
(`~/.config/ailab-v2`). Si tu cuenta sigue en la AILAB anterior, instala `ailab`.

```bash
claude plugin marketplace add MarcosAGil/ailab-skills
claude plugin install ailab-v2@ailendra-labs
```

## Skills disponibles

| Skill | Estado | Descripción |
|---|---|---|
| `ailab` | Beta (plugin) | Playground, modelos generativos y asistentes de AILAB. |
| `estilo-espontaneo-viral` | Estable | Prompts de Seedance 2.5 con estética espontánea grabada a mano. |
| `estilo-amateur-ccd` | Estable | Prompts de Seedance 2.5 con estética de compacta CCD de los 2000 (crea y refina). |
| `estilo-ugc` | Estable | Prompts de vídeo UGC grabados con móvil realista (11 formatos). |
| `estilo-cinematografico` | Estable | Dirección de cine para Seedance 2.5: óptica, luz, física, actuación y looks L1-L8. |
| `estilo-spot-comercial` | Estable | Método completo para spots comerciales: arco, 23 cámaras, producto y Seedance 2.5. |
| `refinar-prompt` | Estable | Auditoría crítica neutra y Modo Reparar posgeneración para Seedance 2.5. |
| `personaje-consistente` | Beta | Personaje de IA consistente: ficha, hojas de referencia, voz y vídeo negro con AILAB. |
| `search` | Beta | Investigación multifuente con citas fechadas y wiki local; responde siempre en castellano. |
| `vervideo` | Beta | Análisis completo o editorial de vídeos locales y URLs públicas, con Antigravity o tu clave de OpenRouter. |
| `entorno-consistente` | Beta | Espacio consistente en Blender: cualquier vista, con personajes en posición y pose exactas, con Image Prompter y Nano Banana 2.1 en AILAB. |
| `3d-consistente` | Beta | Producto real consistente con Blender y AILAB: escala real, producto en mano, etiqueta fiel, campaña multicámara, movimiento de cámara y dirección de luz. |
| `refinado-ugc` | Beta | Posproducción de UGC ya generado: color de cámara real y voz sin sonido metálico con AILAB. |
| `reverse-any-video` | Beta | Reconstruye un vídeo como proyecto HyperFrames editable y genera con AILAB lo que no se puede hacer con código. |

Las ocho skills de la comunidad son **100 % independientes y autocontenidas**, no dependen unas de otras ni rompen al actualizarse por separado, y sirven con cualquier plataforma que use Seedance 2.5 (con AILAB rinden mejor). `personaje-consistente` genera hojas y voces con tus créditos y tu aprobación en cada fase; `entorno-consistente` construye el espacio en Blender y genera sus vistas con AILAB, también con tus créditos y tu aprobación.

`refinado-ugc` trabaja sobre vídeos ya generados y depende del plugin de AILAB para reparar el audio, también
con tus créditos.

El índice legible por máquinas está en [`registry.json`](registry.json). Cada skill
es independiente y vive dentro de `skills/<id>/`.

La sección **Skills y automatización** de [AILAB](https://ailendra.com/ailab/skills.html)
utiliza [`marketplace.json`](marketplace.json) para sus fichas y la documentación de
su asistente de instalación. Las versiones proceden de `registry.json`; el despliegue
de AILAB publica una copia validada junto a los ZIP, sin depender de GitHub al abrir
la página. Al publicar una skill nueva, actualiza ambos catálogos y sincroniza AILAB.

## Cambios relevantes

- 2.5.0: el precio lo da siempre el servidor (`price.php`) y catálogo y asistentes (v3) no llevan tarifas; `proyectos` y `proyecto <id>` muestran el historial; `flow open` admite `--proyecto` y `--titulo`; Kling Image 4.0 (`kling-image-4-0`) de 2K a 8K, en lotes o series, con referencias y personajes; catálogo 1.33.0.
- 2.4.0: precio por cuenta congelado en el manifiesto, `--proyecto` y comandos de proyectos, cabecera `X-AILAB-Client` y comando `flow` de las cuentas de cliente.
- 2.3.19: Gemini Omni Flash 1.2 pasa a Kie con referencias, Character IDs, semilla y edición de vídeo (se cobra la duración del vídeo, medida en local); Extend (`gemini-omni-flash-1-2-extend` y el comando `omni12-videos`) y creación gratuita de Character IDs y Voice IDs (`gemini-omni-character`, `gemini-omni-audio`); catálogo 1.32.0.
- 2.3.18: Seedance 2.5 Lite pasa a VideoRouter (con vídeo se factura salida más entrada) y deja de tener draft; ayuda de `--voice_id` en el Voice Changer; catálogo 1.31.0 con GPT Image 2.6, Seedream 5.5 y Gemini Omni Flash 1.2.
- 2.3.17: tarifas de Kling de Kie del 4 de noviembre de 2026 en Kling 3.0, Kling O3 y Kling 2.6 y 3.0 Motion Control; Kling 2.5 Turbo no cambia.
- 2.3.16: modo draft de Seedance 2.5 Normal y Lite (`--draft true`), comando `drafts` y `seedance-2-5-draft-1080p` para generar un draft a 1080p al precio que fija el servidor.
- 2.3.15: precios exactos de Seedance 2.5 Normal y Lite, 10 vídeos y 10 audios de referencia en ambos; Seedance 2.5, 2.0 y Mini miden los vídeos de referencia y presupuestan (salida + entrada) con la tarifa con vídeo; Editar vídeo cobra 2 x segundos del clip. Kling 2.6 y 3.0 Motion Control cobran por el vídeo medido, no por `--duration`.
Las versiones anteriores están en el historial de Git.

Una fuente nueva requiere empaquetado, publicación firmada y verificación del catálogo servido: no
acredita por sí sola disponibilidad en producción.

## Requisitos

- Node.js 18.17 o posterior.
- Para `ailab`: una cuenta de AILAB habilitada y créditos para las operaciones de pago.
- Para `search`: tus claves de Parallel y twitterapi.io (opcionales), GitHub CLI y yt-dlp; para redes, la skill `last30days`.
- Para `reverse-any-video`: Node.js, FFmpeg y la skill `hyperframes` (de otro autor); el plugin de AILAB y créditos solo si hay algo que generar.
- Para `vervideo`: Python 3.9 o posterior, FFmpeg, FFprobe y yt-dlp. El modo completo usa la CLI de
  Antigravity si la tienes; sin ella, y para transcribir en modo mini, una API key propia de OpenRouter
  en `~/.config/openrouter/.env` (permisos `600`; nunca dentro de la skill ni en el chat).
- Para instalar las skills de la comunidad desde el repositorio: Git. Las skills de prompting
  (`estilo-ugc`, `estilo-cinematografico`, `estilo-spot-comercial`, `estilo-amateur-ccd`,
  `estilo-espontaneo-viral` y `refinar-prompt`) usan Python 3 para sus scripts locales de
  comprobación y medición de audio (opcional); `personaje-consistente`, FFmpeg y FFprobe (opcional).
- Para `refinado-ugc`: FFmpeg, FFprobe, Python 3.9 o posterior con `numpy` y el plugin de AILAB.
- Para `entorno-consistente`: Blender 4.2 o posterior, el MCP de Blender (`uvx mcp-for-blender`),
  Python 3.9 o posterior con Pillow y el plugin de AILAB; FFmpeg opcional.
- Para `3d-consistente`: Blender 4.2 o posterior, Python 3.9 o posterior con Pillow, Node.js 18 y el
  plugin de AILAB; FFmpeg y el MCP de Blender, opcionales.

## Instalación manual de las skills

Clona este repositorio y ejecuta el instalador desde su raíz:

```bash
git clone https://github.com/MarcosAGil/ailab-skills.git
cd ailab-skills
node tools/install.mjs estilo-ugc refinar-prompt --target claude   # ~/.claude/skills/
node tools/install.mjs --all --target codex                         # todas, en ~/.codex/skills/
```

También puedes extraer el ZIP de cada skill (página Skills de AILAB) en la carpeta `skills` de tu
agente, con `SKILL.md` directamente dentro. No instales `ailab` por las dos vías a la vez: si ya la
tienes como skill manual, retírala con `node tools/migrate-to-plugin.mjs` (simulación) y `--apply`.

El instalador valida el registro, rechaza enlaces simbólicos y realiza una copia atómica. Ejecuta el
autodiagnóstico de las skills ejecutables; en las de solo instrucciones valida archivos y referencias
sin ejecutar comandos de la skill.

## Primer uso

Invoca la skill por su nombre (`$ailab`, `$estilo-ugc`…) o deja que el agente la descubra. Para
AILAB, la primera vez ejecuta personalmente en tu terminal `login` y `doctor` (el agente te da el
comando con la ruta exacta del plugin). Nunca pegues el token en un chat: `login` lo pide de forma
oculta y lo guarda fuera del repositorio con permisos restringidos.

## Actualizaciones

Los modelos, parámetros, precios finales y asistentes se obtienen desde AILAB. El
runtime comprueba releases firmadas y conserva la última versión válida si una
actualización falla. No necesitas hacer `git pull` cada vez que se añade un modelo.

Los cambios en las instrucciones de uso de `SKILL.md` requieren actualizar el plugin
(`claude plugin marketplace update ailendra-labs` y `claude plugin update ailab@ailendra-labs`;
en Codex, `codex plugin marketplace upgrade ailendra-labs`) o volver a ejecutar el instalador de
la skill manual. La sesión y la configuración personal viven fuera de la carpeta de la skill y se
conservan. La guía de uso vigente, siempre al día, la devuelve `guide`.

Las skills de la comunidad se actualizan con `git pull --ff-only` y el instalador. Una skill nueva se
publica como una carpeta adicional y una entrada nueva en `registry.json` y `marketplace.json`.

## Seguridad

Consulta [`SECURITY.md`](SECURITY.md). No abras una incidencia que contenga tokens,
datos de cuenta, URLs firmadas, prompts privados o información personal.

## Estado de la beta

La infraestructura y los contratos automatizados no equivalen a una verificación
real de todos los proveedores. Los modelos disponibles y su estado operativo se
controlan desde el servidor de AILAB.

## Licencia

Este repositorio se publica bajo la [licencia MIT](LICENSE).

Excepción: `skills/reverse-any-video` es una adaptación de la skill de HyperFrames (© HeyGen) y conserva su licencia Apache 2.0 (`skills/reverse-any-video/LICENSE.txt` y `NOTICE.md`).
