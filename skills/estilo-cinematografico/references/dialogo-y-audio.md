# Diálogo y audio

## Entrada del guion

- El texto hablado **lo trae el usuario** y se respeta literal: ortografía, abreviaturas, muletillas y puntuación. Esta skill no escribe ni mejora diálogos.
- Si falta quién dice cada línea, se pregunta (también en modo Rápido: es lo único que no se puede inventar).
- Si el texto tiene números, siglas, nombres extranjeros o cifras, se avisa en la comprobación previa: el modelo puede leerlos mal. Se propone escribirlos como se dicen (`veintitrés`, `uve, i, pe`) y se cambia solo con el OK del usuario.

## Contrato de palabras

En `[Critical]`, sin reescribir las líneas:

```text
SPOKEN WORDS: exactly 4 braced lines. Mara says lines 1 and 3, Iker says lines 2 and 4. Nobody says anything else, and nobody speaks outside these lines.
```

## Cada línea, una vez, en su tramo

Justo antes de cada línea: hablante, idioma y variedad (la primera vez), forma de decirlo y, si importa, la palabra que se acentúa **sin comillas**.

```text
Dialogue language: Spanish (Spain). Mara says in a low, steady Castilian Spanish, without looking up, stressing the word nunca: {Yo nunca te pedí eso.}
```

Siguientes líneas del mismo hablante: `Mara continues in the same voice, after a one-second pause: {...}`.

- **Una línea, una sola vez.** No se repite en `[Critical]`, `[Maintain Consistency]` ni `[Audio]`. Repetirla tres veces es una hipótesis por probar (H1 en `registro-de-fallos.md`), no la regla.
- Nunca entre comillas normales. Nunca palabras sueltas entre comillas para anclar gestos.
- Gestos ligados a la línea, justo después y sin repetir el texto: `On the last word, she lifts her eyes to him.`

## Voz en off

La voz que se oye sin que nadie en cuadro hable (locución de un anuncio, narrador, pensamiento):

```text
Dialogue language: Spanish (Spain). A woman's voice-over, warm and close to the microphone, unhurried, heard over the scene with no on-screen source: {Tu piel, sin filtros.}
```

- Se declara como voz en off y sin fuente en cuadro.
- **Las personas en cuadro no la dicen:** `Nobody on screen speaks; her lips stay relaxed and closed while the voice-over plays.` Si no, el modelo tiende a hacer que la modelo la pronuncie.
- Cuenta en el contrato de palabras: `SPOKEN WORDS: exactly 2 braced voice-over lines and no on-screen speech.`
- Si la locución ya está grabada, va como pista exacta y manda sobre los tiempos.

## Escenas sin diálogo

- Se omite la línea de diálogo de los tramos y no hay contrato de palabras.
- En su lugar, en `[Critical]` o en `[Maintain Consistency]`: `Nobody speaks. No lips move to form words.` Los sonidos de la boca que sí ocurren (respirar, jadear, un quejido) se escriben como efectos con su causa.

## Una boca cada vez

- Solo habla una persona en cada momento. Los solapes se evitan salvo que se pidan, y entonces se describen como interrupción con tiempo (`Iker cuts in on her last word`).
- Quien no habla en un tramo: `Iker says nothing in this beat; his lips stay closed.` y una acción (ver `actuacion.md`). La boca en positivo (cerrada, quieta, apretada) además de la negación (H12).
- En `[Maintain Consistency]`: `Lips move only on the braced lines, and only for their speaker.`
- Personas al fondo: `The people in the background talk inaudibly; no words from them are heard.` o `nobody in the background speaks`.

## Presupuesto de palabras

| Ritmo | Palabras por segundo | Uso |
|---|---|---|
| Pausado | 1,8 a 2,2 | Drama contenido, confesión |
| Natural | 2,3 a 2,6 | Conversación normal |
| Rápido | 2,7 a 3,0 | Discusión, nervios |

- **Techo:** 3 palabras por segundo en la duración total, y menos si hay reacciones, silencios o acción sin diálogo. El comprobador avisa por encima de 2,6 y marca error por encima de 3,0.
- Un tramo con diálogo necesita además tiempo para respirar antes y después: 0,5 s al menos.
- **Nunca se comprime el habla para que quepa.** Si no cabe: más duración, dividir en dos prompts o recortar con el usuario.
- **Tampoco se deja el silencio sin dueño.** Una línea corta en un tramo largo deja segundos vacíos, y el audio tiende a llenarlos con medio habla inventada o a repetir la línea. Si después de la línea y su respiro quedan más de unos 2 s, ese tiempo recibe un trabajo (una acción, una mirada, un sonido con causa) y cada cara visible un estado de boca (`her lips stay closed and still`). Si no hay nada que hacer en ese tiempo, el tramo se acorta (H11).
- Los presupuestos de esta tabla son para castellano y están sin medir. Hay quien recomienda bastante menos para que la sincronía de labios aguante (unas 16 a 20 palabras en 15 s, en inglés); se trata como hipótesis (H13) y, en escenas donde la sincronía importa mucho, se va al ritmo pausado.

## Sonido diegético

Todo lo que se oye tiene una fuente en cuadro o justo fuera y declarada.

- **Espacio acústico** en `[Audio]`: tamaño, materiales y reverberación (`a small tiled kitchen with a short, bright reverb`; `a carpeted bedroom, dry and close`).
- **Ambiente continuo** en `[Audio]`: lo que suena todo el rato (nevera, tráfico lejano, lluvia en el cristal).
- **Efectos puntuales** en el tramo, entre `< >`, con su causa visible: `<The chair legs scrape the tiles as he stands>`.
- Los pasos, la ropa, los objetos que se apoyan y la respiración cerca de la cámara dan presencia.
- Sin cámara lenta, el sonido va en tiempo real.

## Música

- **Por defecto, ninguna:** `No music.` en `[Audio]`.
- Si se pide, entre `( )`, descrita por instrumento, tempo, registro y energía, y cuándo entra: `(A solo cello enters at 8.00s, slow and low, barely above the room tone)`.
- Nunca títulos de canciones, nombres de artistas ni "estilo de".
- Música diegética (una radio, un bar): su fuente en cuadro y su sonido filtrado por el espacio (`a radio on the shelf plays thin, tinny guitar music`).

## Pistas de audio adjuntas

Se elige uno de dos contratos y **nunca se mezclan**:

**Pista exacta** (el audio ya está terminado y manda):
```text
@Video1 is a black video carrying only the audio track. Use only its audio and ignore its black image. @Video1 is the sole authority for the exact dialogue, voice, accent, pauses, ambience and sound timing. Do not regenerate, rewrite or replace any word, and do not create a second voice. Lips, breathing, gestures and actions synchronise to the existing audio. The braced lines below are the words already in @Video1; they assign speaker and timing, not a new performance.
```

**Guía libre** (solo orienta la voz):
```text
Use only @Video1's audio as a loose vocal guide, not an exact track. Ignore its black image. Inherit only the voice's timbre, accent and energy for Mara. The words she says are the braced lines below.
```

Una guía libre se acota en tres partes: **qué se toma** (timbre, acento, energía), **qué no** (las palabras, el ritmo, el ambiente del audio) y **de dónde sale lo que no se toma** (las palabras, de las llaves; el ambiente, de `[Audio]`). Si falta la tercera, el modelo rellena con lo que oye en la guía.

- Con pista exacta, la duración la marca el audio (redondeada hacia arriba al segundo entero) y los cortes y cambios de tramo caen en sus silencios. Se mide con `scripts/medir_audio.py`.
- Con pista exacta no se añade música, voz ni narración que no esté en ella.
- Si el adjunto es un audio (no un vídeo negro), igual pero con `@Audio1`.

## Personajes de `personaje-consistente`

Su `LEEME.md` manda. En resumen:

- **Método 1:** el vídeo negro del pangrama es una **guía libre** de la voz. El diálogo de la escena se escribe entre llaves.
- **Método 2:** la pista de escena de Seed Audio es una **pista exacta**. Exige el modo A de referencias (hojas). La duración y los tramos salen de su mapa de tiempos.

## Lipsync de canción (videoclip)

Con la pista de la canción adjunta como pista exacta:

1. La canción manda: `@Audio1 is the exact song and timing master. Do not regenerate or alter the music or the vocals.`
2. Solo las frases que la persona canta a cámara van entre llaves, en el tramo donde suenan, como asignación de tiempo.
3. La boca sigue la voz: vocales abiertas en las notas largas, labios cerrados en m, b y p, respiración visible antes de cada frase.
4. El cuerpo va al pulso: la cabeza o los hombros marcan el tiempo; los cortes, si los hay, caen en golpes de la canción.
5. En las partes sin voz, la boca está cerrada o en reposo.

| Sonido | Boca |
|---|---|
| a, notas largas abiertas | Mandíbula abierta, lengua baja |
| e, i | Labios estirados, poca apertura |
| o, u | Labios redondeados hacia delante |
| m, b, p | Labios cerrados un instante |
| f, v | Labio inferior contra los dientes |
| Respiración | Boca entreabierta, pecho que sube |

## Subtítulos y texto en pantalla

Por defecto, ninguno: `No on-screen text, no subtitles, no captions, no watermark.` en `[Maintain Consistency]`. Si el usuario quiere subtítulos, mejor en posproducción (`subtitulos-lima-crema`); si los quiere generados, entre `【 】` y avisando de que pueden salir con errores.
