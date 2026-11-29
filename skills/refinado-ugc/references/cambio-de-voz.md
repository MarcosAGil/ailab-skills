# Cambio de voz (opcional)

Paso 5 del flujo. `$A` es la CLI de AILAB y `$W` la carpeta de trabajo.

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
