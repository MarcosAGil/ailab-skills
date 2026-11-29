# Receta y origen

Validada el 2026-11-29 con un clip de MAGI-2 (11 s, vertical, persona hablando dentro de un coche). Después se pasó entera por AILAB un segundo clip de 11 s en la calle, sin avisos de separación. El resto de situaciones está sin probar.

## Color

Ajustes de CapCut que capturó la LUT:

| Ajuste | Valor |
|---|---|
| Temp | -3 |
| Tinte | +2 |
| Saturación | -6 |
| Exposición | -3 |
| Contraste | +12 |
| Iluminar | -35 |
| Sombra | +18 |
| Desvanecer | 6 |
| Resto | 0 |

Sobre la carta de color, la LUT difiere de CapCut en 0,65 niveles de media sobre 255. No se ha comparado contra CapCut en una escena real, aunque el resultado visual se dio por bueno.

La LUT es para vídeo SDR BT.709.

## Audio

En el clip de referencia, la voz original se cortaba en seco hacia los 11 kHz. Lo que funcionó:

1. SAM Audio con `person speaking clearly`: voz por un lado, resto por otro.
2. Voice Isolator de ElevenLabs solo sobre la voz.
3. Mezcla con el resto que devolvió SAM.

### Cambio de voz (opcional)

Voice Changer de ElevenLabs sobre la voz aislada elimina todavía más lo metálico, según la escucha del autor. Modifica la personalidad de la voz. Probado en un segundo clip (persona hablando en la calle) con `eZxqQzb5CuYo3Kl6EXfZ`; la salida llegó unos 30 ms tarde con ritmo constante, y el montaje lo compensa. Esa prueba se generó fuera de la skill: el envío de `eleven-voice-changer` desde aquí está sin probar.

Probado y descartado:

- Ecualización, de-esser, corte de agudos y ruido de fondo: sin mejora audible.
- Separación con Demucs y los mismos filtros: sin cambio apreciable.

## Rehacer la LUT

Solo si cambian los ajustes de color.

1. `python3 scripts/lut_capcut.py carta carta.mp4`
2. En CapCut, importar la carta en un proyecto 9:16 sin recortar. Exportar sin ajustes y, después, con los ajustes nuevos. SDR, sin mejoras automáticas ni clip de cierre.
3. `python3 scripts/lut_capcut.py extraer sin-ajustes.mp4 con-ajustes.mp4 nueva.cube`
4. Si "dependencia del entorno" no es casi cero, el ajuste no es global y la LUT no lo copiará entero.
5. Comparar con un clip real antes de sustituir `assets/ugc-camara-real.cube`.
