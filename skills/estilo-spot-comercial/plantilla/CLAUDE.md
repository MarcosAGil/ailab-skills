# Proyecto de spot: {{NOMBRE}}

Creado el {{FECHA}} con la skill `estilo-spot-comercial` (Ailendra Labs · AILAB). Cualquier agente que trabaje aquí sigue estas reglas.

## Antes de hacer nada

1. Lee `brief/brief.md`: brief, escaleta y bloques fijos.
2. Mira el estado del proyecto: `python3 "{{SPOT}}" estado .`

## Carpetas

| Carpeta | Qué va |
|---|---|
| `brief/` | `brief.md` y lo que aporta el usuario: `referencias/`, `logos/`, `productos/` |
| `assets/` | Lo que se crea y se reutiliza: `personajes/` y `audios/` |
| `imagenes/prompts/` | Un `.md` por generación de imagen |
| `imagenes/generaciones/`, `imagenes/finales/` | Imágenes generadas y copia de las aprobadas |
| `videos/generaciones/NNN-palabras/` | Prompt, referencias ordenadas y vídeo de cada generación |
| `videos/finales/` | Copia de los vídeos aprobados |

## Nombres

- `NNN-dos-o-tres-palabras.ext`: número global de tres cifras para todo el proyecto (imágenes, vídeos y prompts) y palabras de producto y entorno, en minúsculas, sin tildes, con guiones.
- El prompt se llama igual que lo que genera, en `.md`. Varias salidas de un prompt: `-a`, `-b`, `-c`.
- Cada vídeo tiene su carpeta: se crea con `spot.py video`, que copia las referencias en orden de subida.
- No hay carpeta de prompts en la raíz.
- Nada se renombra. Aprobar es copiar a `finales/` con el mismo nombre.
- Una corrección lleva número nuevo y su prompt dice en `viene_de` de qué número viene.
- Los archivos del usuario (logos, productos, referencias) no se numeran ni se renombran sin preguntar.

## Reglas

- No se gastan créditos sin enseñar el coste y tener un sí del usuario.
- No se inventan datos de la marca: lo que falta es `(pendiente)`.
- Los bloques fijos de `brief/brief.md` se copian literal en todos los prompts de vídeo.
- Las referencias van siempre en el mismo orden: producto, personaje, primer frame.
- No se borra nada sin preguntar.
- El montaje lo hace el usuario: música, textos y logo final van ahí salvo que pida generarlos.
