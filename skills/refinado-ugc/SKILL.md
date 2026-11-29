---
name: refinado-ugc
description: >-
  Posproducción de un vídeo UGC ya generado con IA para que parezca grabado de verdad: aplica a la
  imagen una LUT de cámara real y repara la voz metálica separando voz y ambiente con SAM Audio y
  pasando solo la voz por el Voice Isolator de ElevenLabs, las dos cosas a través de AILAB. Como
  paso opcional, cambia la voz con el Voice Changer de ElevenLabs. Úsala cuando pidan refinar un
  UGC, "refinado-ugc", quitar la voz metálica o robótica de un vídeo generado, cambiarle la voz, bajar el aspecto de IA o el contraste de un clip, aplicarle el LUT o dejar listo un
  vídeo de MAGI-2, Seedance u otro modelo. Trabaja sobre vídeos terminados: no escribe ni audita
  prompts (para eso están estilo-ugc y refinar-prompt), no monta, no subtitula y no publica.
  Necesita la skill ailab y gasta créditos.
---

# Refinado UGC

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**. Versión 0.2.0. Es autocontenida salvo por la reparación de audio, que se genera con la skill `ailab`.

Arregla dos fallos de los vídeos UGC generados con IA, después de generarlos:

- **Imagen:** contraste y luces que delatan. Se corrige con una LUT (`assets/ugc-camara-real.cube`), en local y gratis.
- **Audio:** voz metálica. Se separa voz y ambiente con SAM Audio, y solo la voz pasa por el Voice Isolator. Gasta créditos de AILAB.
- **Voz (opcional):** el Voice Changer de ElevenLabs elimina todavía más lo metálico, a cambio de modificar la personalidad de la voz. Solo si el usuario lo quiere.

Entrada: un vídeo con imagen y audio. Salida: `<nombre>-refinado.mp4` junto al original, que no se toca.

Responde en castellano de España.

## Requisitos

- La skill **`ailab`** con sesión iniciada. Es una dependencia obligatoria para el audio.
- `ffmpeg`, `ffprobe`, Python 3 y `numpy`.

Localiza la CLI de AILAB y comprueba la sesión (no gasta):

```bash
A="$(ls -1 "$HOME"/.claude/plugins/cache/ailendra-labs/ailab/*/skills/ailab/scripts/ailab.mjs 2>/dev/null | sort -V | tail -1)"
[ -n "$A" ] || A="$HOME/.claude/skills/ailab/scripts/ailab.mjs"
node "$A" doctor
```

Si falta la skill o la sesión, dilo y para. El `login` lo ejecuta el usuario en su terminal. Se puede entregar solo la imagen corregida si lo pide, avisando de que el audio queda igual.

Para el gasto mandan las reglas de la skill `ailab`: consulta su `SKILL.md` ante cualquier duda.

## Flujo

`R` es la carpeta de esta skill. Con varios vídeos, haz el flujo completo de uno en uno.

**Antes de empezar, el cambio de voz.** Si el usuario no ha dicho si lo quiere, pregúntalo una vez, con este aviso: «El cambio de voz modifica la personalidad de la voz: deja de ser la que generó el modelo. A cambio mejora el sonido y elimina lo metálico». Di también que la voz predeterminada es de mujer joven con castellano de España y que puede elegir otra (paso 5). Si no lo quiere o no contesta que sí, sáltate el paso 5.

### 1. Preparar (local)

```bash
python3 "$R/scripts/refinar.py" preparar "<video>"
```

Aplica la LUT, extrae el audio y devuelve la `CARPETA` de trabajo (`W`), por defecto `refinado-ugc/<nombre>/` junto al vídeo.

### 2. Separar voz y ambiente (AILAB, SAM Audio)

```bash
node "$A" prepare sam-audio --audio_url "$W/audio-original.flac" --prompt "person speaking clearly"
```

`prepare` no gasta. Antes del primer envío, di el coste de este paso y el estimado del paso 4 (`node "$A" info eleven-audio-isolation`). Si el usuario ya pidió refinar el vídeo, eso autoriza una pasada de cada paso; si solo preguntó el precio, espera.

```bash
node "$A" submit <manifest_id> --confirmed --output "$W/sam-1"
```

Descarga dos pistas: normalmente la primera es la voz y la segunda el resto.

### 3. Comprobar la separación (local y oído)

```bash
python3 "$R/scripts/refinar.py" comprobar "$W" "<pista 1>" "<pista 2>"
```

Reconoce cuál es la voz, deja `voz.wav` y `ambiente.wav` en `W`, mide y avisa. **Los avisos orientan, no deciden:** tú no puedes escuchar el audio y los umbrales solo están probados con un clip. Enseña al usuario las dos pistas y los avisos.

- **Sin avisos:** sigue al paso 4.
- **Con avisos, o si el usuario oye voz en el ambiente, voz cortada o palabras cambiadas:** reintenta con otro prompt, cambiándolo poco.

Prompts para reintentar, en este orden:

| Intento | Prompt | Estado |
|---|---|---|
| 1 | `person speaking clearly` | Validado |
| 2 | `person speaking` | Sin probar |
| 3 | `woman speaking clearly` o `man speaking clearly`, según quién hable | Sin probar |
| 4 | `main speaking voice` | Sin probar |

Cada reintento cuesta créditos: **propón el prompt y espera el sí**. Usa una carpeta nueva (`sam-2`, `sam-3`) y vuelve a comprobar. Si dos reintentos no lo arreglan, para y enséñale lo que hay. Con dos personas hablando, `people speaking clearly` es la opción razonable, aunque está sin probar.

Si un prompt distinto del primero funciona claramente mejor, díselo al usuario para actualizar la tabla.

### 4. Aislar la voz (AILAB, ElevenLabs)

Solo la capa de voz, nunca la mezcla ni el ambiente:

```bash
node "$A" prepare eleven-audio-isolation --audio_url "$W/voz.wav"
node "$A" submit <manifest_id> --confirmed --output "$W/aislador"
```

### 5. Cambiar la voz (opcional, AILAB, ElevenLabs)

Solo si el usuario lo ha pedido o aceptado tras el aviso. Se aplica a la **voz ya aislada** del paso 4, que conserva ritmo y contenido.

**Qué voz:**

- **Predeterminada:** `eZxqQzb5CuYo3Kl6EXfZ` (Sofia - Natural Conversations: mujer joven, castellano de España). No es obligatoria.
- **Un ID que dé el usuario:** úsalo tal cual en `--voice_id`.
- **Una de la biblioteca:** busca y enséñale nombre, género, edad, acento y enlace de muestra (`preview_url`). Elige él.

```bash
node "$A" voices eleven                                  # voces ya disponibles
node "$A" voices eleven --language es --search "<texto>" --page 0   # biblioteca
```

Usa solo voces con `usable: true`. Si la elegida (también la predeterminada) tiene `added: false`, hay que incorporarla a la cuenta: pide permiso y ejecuta `voice-select <voice_id> --owner <public_owner_id> --name "<nombre>" --confirmed`, y usa el ID que devuelva. Requiere un token con «Permitir gestionar voces», que el usuario crea y registra él con `login`. Una voz propia de «Mis voces» va con `--private_voice_id`, solo si `voice-list` indica que admite voice-changer.

Si habla un hombre, o alguien cuyo perfil no encaja con la voz predeterminada, adviértelo antes de gastar. Con dos o más personas hablando no uses este paso: todas saldrían con la misma voz. Para un mismo personaje en varios clips, usa siempre el mismo ID.

```bash
node "$A" prepare eleven-voice-changer --audio_url "<voz aislada>" --voice_id eZxqQzb5CuYo3Kl6EXfZ
node "$A" submit <manifest_id> --confirmed --output "$W/cambio-voz"
```

AILAB lo marca como **modelo caro**: di modelo, coste y archivo antes de enviar. Probar otra voz es otro gasto: espera el sí.

### 6. Montar (local)

```bash
# sin cambio de voz
python3 "$R/scripts/refinar.py" montar "$W" "<voz aislada>"
# con cambio de voz
python3 "$R/scripts/refinar.py" montar "$W" "<voz cambiada>" --sufijo refinado-<nombre-voz>
```

Mezcla la voz con el ambiente de SAM sobre la imagen con LUT, compensa desfases pequeños, iguala el volumen al original e informa de duración, volumen y desfase. Nunca sobrescribe: añade `-2`, `-3`.

El cambio de voz se puede pedir después de entregar el vídeo: se parte de la voz aislada guardada en `W`, sin repetir ni pagar de nuevo los pasos 2 y 4.

## Entrega

Da la ruta del vídeo final, el coste real que imprimió AILAB y lo que no se haya podido comprobar. Pide que lo escuche con auriculares y mire tres cosas: que no suene metálico, que no haya cambiado ninguna palabra y que los labios sigan en su sitio. Con cambio de voz, que mire además acento y entonación.

## Reglas

- El original no se modifica nunca.
- No añadas filtros de ecualización, ruido de fondo ni otras mejoras: se probaron y no aportaban nada (ver `references/receta.md`).
- Si un envío de AILAB queda incierto, recupéralo con `status`; no lo repitas.

## Referencias

- `references/receta.md`: valores de color, qué se probó y descartó, y cómo rehacer la LUT.
