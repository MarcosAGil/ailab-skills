# Uso de AILAB

1. `models [--tipo imagen|video|audio] [--buscar texto]` lista lo que tu cuenta puede usar.
2. `info <modelo>` enseña sus campos. Cambian en el servidor: no los recuerdes de otra sesión.
3. `prepare <modelo> --campo valor` valida, sube las referencias, pide el precio y no gasta.
4. La persona confirma el proyecto y el precio.
5. `submit <preparación> --confirmado <créditos>` envía justo lo preparado.
6. `status <generación> --wait 180` espera y descarga.

## Campos

- Una lista repite la opción: `--image_urls a.png --image_urls b.png`.
- Una lista de objetos repite la opción con un objeto JSON cada vez.
- Un valor que empieza por guiones va con `=`: `--prompt=--texto`.
- `--entrada archivo.json` lleva la entrada entera como objeto JSON. Es lo seguro para textos
  con comillas o saltos de línea. Las opciones sueltas mandan sobre el archivo.

## Archivos

- Imagen (JPEG, PNG, WebP) hasta 30 MB, vídeo (MP4, MOV, WebM) hasta 200 MB y audio (MP3,
  WAV, FLAC, OGG, M4A, AAC) hasta 150 MB. El contenido tiene que ser del tipo de su extensión.
- `generacion:<id>:<posición>` usa un resultado tuyo como referencia.
- Los enlaces no valen. Descarga el archivo solo si la persona lo pide.
- Con un fondo transparente u opaco forzado (Nano Banana 3), las referencias tienen que ser
  PNG o JPEG: un WebP para `prepare` con el motivo y sin gastar. Con fondo automático vale.
- Un resultado 8K puede pesar más de 30 MB. Si usarlo como referencia con `generacion:` falla
  por tamaño, no lo fuerces: usa una resolución menor para reutilizarlo.

## Kling 4.5 Preview

`kling-4-5-preview` (vídeo con sonido generado). Mira `info` para los campos exactos.

- Texto a vídeo: solo `--prompt`. Imagen a vídeo: primer fotograma obligatorio y último
  opcional; en el prompt se citan como `@image_1` y `@image_2`. La proporción solo se elige
  en texto a vídeo.
- La duración es de 3 a 45 segundos y se pide siempre: no hay modo automático.
- La resolución es 1080p o 480p (borrador, más barato para probar).
- El sonido lo genera el modelo y no se puede desactivar. No prometas voces ni música concretas.
- De un borrador a 1080p: `drafts --modelo kling-4-5-preview-draft-1080p` lista los borradores
  480p de Kling 4.5 Preview (sin `--modelo` salen solo los de Seedance 2.5). Después
  `prepare kling-4-5-preview-draft-1080p --draft_task_id <id>` y, con la confirmación,
  `submit`. No admite más campos: se cobra como 1080p de la misma duración que el borrador.
- El precio sale siempre de `prepare`; no lo calcules.

## Resultados

Se guardan en `~/Downloads/AILAB/<generación>/` o en `--output <carpeta>`. Nunca se
sobrescribe un archivo. La extensión sale del archivo que devuelve el servidor (por ejemplo
`.png` o `.jpg`). Con fondo transparente el resultado es un PNG con canal alfa y se guarda
tal cual, sin convertirlo. Repetir `status` no genera ni cobra.

## Precio

Lo da el servidor en `prepare` y caduca a las 24 horas. Si enseña un máximo, es lo que se
autoriza. No calcules precios a mano.
