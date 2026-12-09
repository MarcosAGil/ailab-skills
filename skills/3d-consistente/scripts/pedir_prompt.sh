#!/bin/bash
# Pide a Image Prompter (asistente de AILAB) el prompt final para el modelo de imagen elegido a partir de un brief, EN DOS FASES.
# Gasta créditos (pocos: se cobra el consumo real) solo en la fase enviar.
#
#   1) PREPARAR (no cobra): pedir_prompt.sh preparar <brief.md> <carpeta_vista> <imagen_1> [imagen_2 ...]
#      Muestra la estimación. Enséñasela al usuario y espera su sí.
#   2) ENVIAR (cobra):      pedir_prompt.sh enviar <carpeta_vista>
#
# - brief.md: el encargo completo (plantilla en assets/plantillas/brief-image-prompter.md), con la lista numerada de imágenes y lo
#   que fija cada una. Se adjuntan las MISMAS imágenes y en el MISMO orden que irán luego al modelo de imagen.
# Guarda la respuesta en <carpeta_vista>/respuesta_image_prompter.md. De ahí se extrae el prompt, se revisa con la lista de
# references/03-reglas-de-prompting.md y se guarda como <carpeta_vista>/prompt.txt.
set -u
FASE="${1:-}"; [ -z "$FASE" ] && { sed -n 2,14p "$0"; exit 2; }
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
[ -z "$S" ] && { echo "No encuentro la skill AILAB"; exit 1; }
CLI="node $S/scripts/ailab.mjs"
if [ "$FASE" = "preparar" ]; then
  [ $# -lt 3 ] && { sed -n 2,14p "$0"; exit 2; }
  BRIEF="$1"; DIR="$2"; shift 2; mkdir -p "$DIR"
  args=(); for f in "$@"; do [ -f "$f" ] || { echo "No existe: $f"; exit 1; }; args+=(--image "$f"); done
  out=$($CLI assistant-prepare image-prompter --message "$(cat "$BRIEF")" "${args[@]}" 2>&1)
  echo "$out" | grep -E "Estimacion|Adjuntos|Maximo"
  id=$(echo "$out" | grep -oE "Peticion: [0-9a-f-]+" | awk '{print $2}')
  [ -z "$id" ] && { echo "$out" | tail -6; echo "No se pudo preparar la petición a Image Prompter."; exit 1; }
  echo "$id" > "$DIR/peticion_image_prompter.txt"
  echo "Preparado (NO se ha cobrado nada). Con el sí del usuario: $0 enviar $DIR"; exit 0
fi
if [ "$FASE" = "enviar" ]; then
  DIR="${1:-}"; [ -f "$DIR/peticion_image_prompter.txt" ] || { echo "No hay petición preparada en $DIR"; exit 1; }
  id=$(cat "$DIR/peticion_image_prompter.txt")
  res=$($CLI assistant-submit "$id" --confirmed 2>&1)
  printf '%s\n' "$res" > "$DIR/respuesta_image_prompter.md"
  echo "Respuesta guardada en $DIR/respuesta_image_prompter.md"
  echo "Si quedó a medias, recupérala sin duplicar con: $CLI assistant-status $id"; exit 0
fi
echo "Fase desconocida: $FASE (usa preparar o enviar)"; exit 2
