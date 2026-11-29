# Proyecto de spot (opcional)

Solo si el usuario ha dicho que sí. Todas las rutas `plantilla/...` y `scripts/...` son relativas a la carpeta de la skill.

## La carpeta

Se crea siempre con el script, nunca a mano:

```bash
python3 scripts/spot.py nuevo <nombre-del-proyecto> --ruta <carpeta>
```

- **Ruta:** la que diga el usuario. Si no dice ninguna, el Escritorio (`~/Desktop`). Se pregunta antes de crear.
- **Nombre:** marca y producto en minúsculas con guiones, por ejemplo `lumen-serum-vitamina-c`.

```text
<nombre-del-proyecto>/
├── CLAUDE.md                reglas del proyecto (las lee cualquier agente que entre)
├── brief/                   lo que aporta el usuario
│   ├── brief.md             brief, dirección, escaleta y bloques fijos
│   ├── referencias/         vídeos, imágenes y capturas de inspiración
│   ├── logos/               logos de la marca
│   └── productos/           fotos reales del producto
├── assets/                  lo que se crea y se reutiliza
│   ├── personajes/          una carpeta por personaje: hojas de cara y de outfit
│   └── audios/              voz, ambiente y música, cada uno con su prompt
├── imagenes/
│   ├── prompts/             un .md por generación de imagen
│   ├── generaciones/        todo lo generado
│   └── finales/             copia de lo aprobado
└── videos/
    ├── generaciones/
    │   └── NNN-palabras/    prompt, referencias ordenadas y vídeo de esa generación
    └── finales/             copia de lo aprobado
```

No hay carpeta de prompts en la raíz: cada prompt vive junto a lo suyo. En un proyecto creado con una versión anterior (`prompts/` e `intermedias/`) se respeta lo que hay y no se mueve nada sin preguntar.

Si el proyecto ya existe, se lee su `CLAUDE.md` y su `brief/brief.md` y se sigue desde donde está (`python3 scripts/spot.py estado <proyecto>`).

## Nombres

- Formato `NNN-dos-o-tres-palabras.ext`: número de tres cifras y dos o tres palabras de producto y entorno, en minúsculas, sin tildes, con guiones. Ejemplo: `004-serum-lavabo-marmol.png`.
- **El número es global en todo el proyecto**: imágenes, vídeos y prompts comparten contador. El siguiente lo da `python3 scripts/spot.py siguiente <proyecto> "palabras"`, que devuelve el nombre ya formado.
- Cada generación tiene su prompt con el mismo nombre en `.md`. Imágenes: `imagenes/prompts/NNN-palabras.md` y salida en `imagenes/generaciones/`; si da varias, llevan `-a`, `-b`, `-c`.
- Vídeos: una carpeta `videos/generaciones/NNN-palabras/` que se crea con `python3 scripts/spot.py video <proyecto> "palabras" <referencias en orden>`. Copia las referencias como `01_Image1_nombre`, `02_Image2_nombre`... Dentro van además `NNN-palabras.md`, `NNN-palabras.txt` (el prompt limpio, listo para pegar) y el vídeo `NNN-palabras.mp4`.
- Audios: `assets/audios/NNN-palabras.ext` con su prompt `NNN-palabras.txt` al lado.
- **Nada se renombra.** Aprobar es copiar a `finales/` con el mismo nombre: `python3 scripts/spot.py aprobar <proyecto> <archivo>`.
- Una corrección es una generación nueva con número nuevo, y su prompt dice de qué número viene.
- Los archivos que aporta el usuario (logos, productos, referencias) no se numeran ni se renombran sin preguntar.

## Cabecera de cada prompt guardado

Cada prompt se guarda como `NNN-palabras.md` (los de imagen en `imagenes/prompts/`, los de vídeo dentro de su carpeta de `videos/generaciones/`) con esta cabecera y el prompt entero en un bloque de código:

```markdown
---
nombre: NNN-palabras
tipo: video            # o imagen
modelo: Seedance 2.5   # y modo: texto, imagen a vídeo, referencias
ratio: 9:16
duracion: 8            # segundos enteros, solo vídeo
plano: 2               # plano o planos de la escaleta
camara: "05"           # ficha del catálogo de planos
referencias:
  "@Image1": 01_Image1_serum-frontal.png      # en vídeo, el nombre dentro de su carpeta
  "@Image2": 02_Image2_serum-lavabo.png
viene_de: (ninguno)    # número del que corrige o en el que se apoya
estado: borrador       # borrador, generado, aprobado o descartado
coste: (pendiente)     # créditos de AILAB, del presupuesto antes de generar
salidas: []            # archivos generados con este prompt
notas: ""              # qué falló o qué funcionó
---
```

## Aprobar y entregar

- Lo aprobado se copia a `finales/` con `python3 scripts/spot.py aprobar <proyecto> <archivo>` y su prompt pasa a `aprobado`.
- Cada salida se descarga con el nombre de su prompt: las imágenes en `imagenes/generaciones/`, cada vídeo dentro de su carpeta. La cabecera se actualiza con `estado`, `coste` y `salidas`.
