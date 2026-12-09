#!/bin/bash
# Genera UNA imagen con un modelo de imagen de AILAB a partir de un prompt y de imágenes de referencia, EN DOS FASES para no
# gastar nunca sin el sí del usuario:
#
#   1) PREPARAR (no cobra): muestra el coste y guarda el manifiesto.
#        generar_imagen.sh preparar <prompt.txt> <carpeta_salida> <imagen_1> [imagen_2 ...]
#      Enseña al usuario modelo, nº de imágenes y coste, y espera su sí.
#   2) ENVIAR (cobra): solo tras el sí.
#        generar_imagen.sh enviar <carpeta_salida>
#
# Variables (todas opcionales, en la fase preparar):
#   MODELO       id del modelo en AILAB. Por defecto nano-banana-2-1. Recomendados: nano-banana-2-1, seedream-5-5.
#                Sirve cualquier modelo de imagen con referencias: mira `ailab info <modelo>` y pasa su MODO.
#   MODO         por defecto el de edición con referencias del modelo (nano-banana-2-1: edit · seedream-5-5: i2i).
#   RESOLUCION   1K | 2K | 4K según el modelo (Seedream: 1K o 2K). Por defecto 2K.
#   PROPORCION   por defecto 4:5 (Seedream no tiene 4:5: usa 3:4 y recorta con recortar_proporcion.py).
#   AILAB_SKILL  ruta de la skill ailab (por defecto, la última instalada).
# Usa UNA carpeta de salida nueva por imagen (p. ej. prompts/<imagen>/<modelo>): si ya tiene imágenes, se niega, para no dar por
# buena una generación vieja. Orden de las imágenes = el que cita el prompt ("Image 1", "Image 2"...). Image 1 = previs limpio.
# Escribe <carpeta_salida>/tarea.txt con el ID para recuperar con `status` sin volver a cobrar.
set -u
FASE="${1:-}"; [ -z "$FASE" ] && { sed -n 2,22p "$0"; exit 2; }
shift
S=""
if [ -n "${AILAB_SKILL:-}" ] && [ -f "$AILAB_SKILL/scripts/ailab.mjs" ]; then S="$AILAB_SKILL"
else
  for cand in \
    "$(ls -d "$HOME"/.claude/plugins/cache/ailendra-labs/ailab/*/skills/ailab 2>/dev/null | sort -V | tail -1)" \
    "$HOME/.claude/plugins/marketplaces/ailendra-labs/skills/ailab" \
    "$HOME/.claude/skills/ailab" "$HOME/.codex/skills/ailab"; do
    [ -n "$cand" ] && [ -f "$cand/scripts/ailab.mjs" ] && { S="$cand"; break; }
  done
fi
[ -z "$S" ] && { echo "No encuentro la skill AILAB (ver references/01-requisitos-e-instalacion.md)"; exit 1; }
CLI="node $S/scripts/ailab.mjs"
imagenes() { ls "$1"/*.png "$1"/*.jpg "$1"/*.jpeg "$1"/*.webp 2>/dev/null; }

if [ "$FASE" = "preparar" ]; then
  [ $# -lt 3 ] && { sed -n 2,22p "$0"; exit 2; }
  PROMPT="$1"; OUT="$2"; shift 2
  [ -f "$PROMPT" ] || { echo "No existe el prompt: $PROMPT"; exit 1; }
  mkdir -p "$OUT"
  [ -n "$(imagenes "$OUT")" ] && { echo "La carpeta $OUT ya tiene imágenes. Usa una carpeta nueva por imagen."; exit 1; }
  MODELO="${MODELO:-nano-banana-2-1}"; RES="${RESOLUCION:-2K}"; AR="${PROPORCION:-4:5}"
  case "$MODELO" in nano-banana-2-1) MODO_DEF=edit ;; seedream-5-5) MODO_DEF=i2i ;; *) MODO_DEF="" ;; esac
  MODO="${MODO:-$MODO_DEF}"
  args=(); for f in "$@"; do [ -f "$f" ] || { echo "No existe: $f"; exit 1; }; args+=(--image_urls "$f"); done
  modo=(); [ -n "$MODO" ] && modo=(--mode "$MODO")
  preparar() { $CLI prepare "$MODELO" "${modo[@]}" --prompt "$(cat "$PROMPT")" "${args[@]}" --resolution "$RES" --aspect_ratio "$AR" 2>&1; }
  out=$(preparar)
  if echo "$out" | grep -q "limitado"; then s=$(echo "$out" | grep -oE "Espera [0-9]+" | grep -oE "[0-9]+" | head -1); sleep "${s:-10}"; out=$(preparar); fi
  echo "$out" | grep -E "Estimacion|Saldo|MODELO CARO|Maximo"
  id=$(echo "$out" | grep -oE "Manifiesto: [0-9a-f-]+" | awk '{print $2}')
  [ -z "$id" ] && { echo "$out" | tail -8; echo "No se pudo preparar. Revisa los parámetros con: $CLI info $MODELO"; exit 1; }
  echo "$id" > "$OUT/manifiesto.txt"; echo "$MODELO" > "$OUT/modelo.txt"
  echo "Preparado (NO se ha cobrado nada). Enseña el coste al usuario y, con su sí: $0 enviar $OUT"
  exit 0
fi

if [ "$FASE" = "enviar" ]; then
  OUT="${1:-}"; [ -f "$OUT/manifiesto.txt" ] || { echo "No hay manifiesto preparado en $OUT"; exit 1; }
  [ -n "$(imagenes "$OUT")" ] && { echo "La carpeta $OUT ya tiene imágenes; no se envía otra vez."; exit 1; }
  id=$(cat "$OUT/manifiesto.txt")
  sub=$($CLI submit "$id" --confirmed --output "$OUT" 2>&1)
  echo "$sub" | grep -E "Tarea|Guardado|Coste|rror|limitado|fallo"
  tarea=$(echo "$sub" | grep -oE "(encolada|Tarea)[^0-9a-f]*[0-9a-f]{20,}" | grep -oE "[0-9a-f]{20,}" | head -1)
  [ -n "$tarea" ] && echo "$tarea" > "$OUT/tarea.txt"
  if [ -z "$(imagenes "$OUT")" ] && [ -n "$tarea" ]; then
    echo "Esperando el resultado de la tarea $tarea ..."
    $CLI status "$tarea" --output "$OUT" 2>&1 | grep -E "Guardado|fallo|Coste|rror|curso"
  fi
  if [ -n "$(imagenes "$OUT")" ]; then echo "Imagen:"; imagenes "$OUT"; exit 0; fi
  echo "Sin imagen todavía. NO generes otra: recupera más tarde con:"; echo "  $CLI status ${tarea:-<id>} --output \"$OUT\""
  exit 3
fi
echo "Fase desconocida: $FASE (usa preparar o enviar)"; exit 2
