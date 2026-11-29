# Ejemplo completo: de brief a prompt

Un ciclo entero en modo **Crear**. El prompt final pasa `scripts/comprobar_prompt.py --duration 12` con 0 errores y 0 avisos.

## 1. Lo que trae el usuario

> Quiero una escena de pareja discutiendo en la cocina de noche, muy contenida, de película. Ella gana sin levantar la voz. Tengo la hoja de cara de ella (Mara), la de él (Iker) y una foto de la cocina de día. Diálogo:
> Mara: ¿Has vuelto a llamarla?
> Iker: Solo para saber si estaba bien.
> Mara: Yo nunca te pedí eso.
> Iker: Ya lo sé.
> Para YouTube, unos 12 segundos.

## 2. Ficha de rodaje (interna)

1. **Qué pasa:** discusión contenida en una mesa de cocina a las 11 de la noche; ella cierra la discusión, él cede.
2. **Look:** L1 narrativo de gran formato · 16:9 (YouTube).
3. **Formato:** una toma continua · 12 s · 3 tramos (pregunta, respuesta defensiva, cierre).
4. **Mapa:** cámara al final de la mesa a 2,5 m, mirando a la ventana; Mara a la izquierda de cuadro, Iker a la derecha; nevera a la derecha; puerta del pasillo detrás de cámara.
5. **Primer frame:** los dos sentados, ella con la taza en las manos, él girando el móvil boca abajo.
6. **Personas:** Mara quiere que él admita que la ha llamado (táctica: preguntar y esperar); Iker quiere quitarle importancia (táctica: justificarse rápido).
7. **Objetos:** una taza (de Mara), una servilleta de papel que Iker rompe (su tarea), un móvil boca abajo lejos de sus manos (nadie lo toca).
8. **Óptica y cámara:** 47° · al hombro suave · plano a dos.
9. **Luz y aire:** lámpara de techo con pantalla de tela, cálida y suave, sobre la mesa; farola ámbar al otro lado de la ventana; la pared del fondo cae a oscuro; aire limpio.
10. **Sonido:** cocina pequeña de azulejo, nevera, tráfico lejano, sin música.
11. **Riesgos:** miradas que se invierten, palabras inventadas, móvil que acaba en la mano, deriva óptica.

## 3. Comprobación previa (lo que ve el usuario)

```text
Comprobación previa
- Referencias: @Image1 = hoja de cara de Mara, @Image2 = hoja de cara de Iker, @Image3 = cocina (solo distribución; la luz de día no se usa)
- Look: L1 narrativo de gran formato · 16:9
- Escena: cocina de noche, mesa pequeña, discusión contenida
- Formato: 1 toma continua · 12 s · 3 tramos
- Diálogo: 4 líneas, 2 hablantes, 18 palabras (1,5 por segundo) · sin avisos
- Cámara: al hombro suave · 47°
- Sonido: diegético, sin música
¿Lo escribo así?
```

## 4. Prompt

```text
[Generation Goal]
Create a 12-second live-action scene in ONE continuous take: a couple in their thirties have a quiet argument across a small kitchen table at night, and she ends it without raising her voice. Naturalistic large-format drama, lit only by the kitchen's own lamps.

[Critical]
1. SPOKEN WORDS: exactly 4 braced lines. Mara says lines 1 and 3, Iker says lines 2 and 4. Nobody says anything else.
2. Mara stays screen-left looking screen-right, Iker stays screen-right looking screen-left, for the whole take.
3. The 47° optic never changes. No zoom, no lens switch.
4. No on-screen text, no subtitles, no captions, no watermark.

[Characters]
Mara corresponds to @Image1. Use only her face, hair and skin texture. Do not use the grey background or the panel layout. Woman in her mid-thirties, slim, dark hair tied low, a small mole under her right eye that stays visible. Faded navy wool jumper with the sleeves pushed to the elbows. Right-handed. Voice: low, measured Castilian Spanish from Madrid, contained energy that never gets loud.
Iker corresponds to @Image2. Use only his face, hair and skin texture. Do not use the grey background or the panel layout. Man in his late thirties, broad shoulders, short greying beard. Creased white cotton shirt, collar open. Right-handed. Voice: mid-low, slightly husky Castilian Spanish from Madrid, quick when defensive.
Exactly two people in the scene.

[Props]
One white ceramic mug of tea, 10 cm tall, in front of Mara, half full and steaming faintly.
One black smartphone, face down at the window end of the table, 70 cm from Iker's hands. Nobody touches it at any point.
One paper napkin in front of Iker, which he tears into thin strips during the scene.

[Scene]
The kitchen references @Image3. Use its layout, pale wooden table, green tiles and window position. Do not use its daylight: it is 11 at night. Do not use @Image3 as a first frame. The camera stands at the end of the table, 2.5 m away, at seated eye height, facing the window. Foreground: the near corner of the table, out of focus. Midground: Mara seated screen-left, Iker seated screen-right, facing each other across the 80 cm table. Background: the dark window with the street lamp's amber glow beyond it, and the fridge on screen-right humming. The hallway door is off-frame behind the camera.

[Visual Style]
Naturalistic large-format drama look. Soft highlight roll-off, rich midtones, deep blacks that still hold detail, restrained saturation with natural skin warmth, fine organic grain visible only in the shadows. The eyes are sharp; the window behind them stays readable as a window. Skin shows real pores, fine hair and natural asymmetry. Motion has the soft natural blur of film-rate capture.

[Lighting]
Key light: a warm tungsten pendant lamp hanging low above the table, soft because it has a cloth shade. It falls on both faces from above and slightly in front, and dies before the back wall, which stays dark. The camera sits on the side of the shadow cast by Iker's shoulder. Fill comes only from the light bouncing off the pale table and keeps detail in the shadow side of the faces. Secondary: the warm amber of the sodium street lamp through the window, only on the window glass and the edge of Iker's hair. Exposure is set for the faces; the window glows but does not burn. Clear air, no haze.

[Camera]
47° field of view: natural human-eye perspective from 2.5 m away. Stable face and body proportions, no edge distortion, background depth readable, no telephoto compression. The perspective stays natural and grounded for the whole take. Soft shoulder-mounted handheld: the operator's breathing gives a slow drift of a few centimetres, reframes arrive half a second late, no jitter. Two-shot with Mara in the screen-left third and Iker in the screen-right third.

[Stage 1 | 0.00-4.00s]
Initial state: frame 0.00, Mara holds the mug in both hands without drinking, eyes on Iker. Iker tears a thin strip from the paper napkin with both hands, eyes on the napkin.
Primary event: Mara asks the first question.
Dialogue language: Spanish (Spain). Mara says quietly, in an even Castilian Spanish, without moving her hands: {¿Has vuelto a llamarla?}
Performance: Iker stops tearing, the half-torn strip still between his fingers. He does not look up yet. Mara holds her gaze on him and does not blink.
Camera: the frame drifts a few centimetres toward Mara as she speaks.
Sound: <the soft rip of the paper napkin, cut short>
End state: Iker's hands rest on the napkin, his eyes still down; Mara is still, mug in both hands.

[Stage 2 | 4.00-8.50s]
Continue from the previous stage: Iker lifts his eyes to her.
Primary event: Iker answers, too fast.
Dialogue: Iker answers immediately, in a defensive, slightly rushed Castilian Spanish, stressing the word bien: {Solo para saber si estaba bien.}
Performance: Mara says nothing in this beat. She sets the mug down on the table, her right hand still around it, and her jaw tightens for a second. Iker leans back 10 cm and rubs his beard once with his left hand.
Camera: the frame settles back to the centred two-shot.
Sound: <the mug touches the wood with a dull ceramic knock>
End state: the mug on the table under Mara's right hand; Iker leaning back, left hand back on the napkin.

[Stage 3 | 8.50-12.00s]
Continue from the previous stage: Mara lets go of the mug.
Primary event: Mara closes the argument.
Dialogue: Mara says slowly, lower than before, stressing the word nunca: {Yo nunca te pedí eso.} After a one-second pause, Iker says almost in a whisper, looking down at the table: {Ya lo sé.}
Performance: on her line, Mara keeps both hands flat on the table and her eyes on him. On his line, Iker's shoulders drop and he lets the torn strips fall from his fingers. Mara exhales through her nose and looks toward the window.
Camera: the frame holds, breathing slightly.
Sound: <the fridge hum continues alone after his line>
End state: Mara looking at the window, hands flat on the table; Iker looking down at the torn napkin; the phone untouched at the far end of the table. Held until the last frame.

[Maintain Consistency]
One continuous take, no cuts, no transitions. Exactly two people. Mara and Iker keep their identities, clothes and seats from start to end. The optic never changes. Only the braced lines are spoken; lips move only on them, and only for their speaker. The light changes only as described. No on-screen text, no subtitles, no captions, no watermark. The final state holds until the last frame.

[Audio]
A small tiled kitchen with a short, bright reverb. Continuous ambience: the fridge hum and very distant traffic beyond the window. Only diegetic sound from sources in the room. No music.
```

📐 Aspect ratio: 16:9 | ⏱ Duration: 12s
Referencias en orden de subida: @Image1 Mara · @Image2 Iker · @Image3 cocina
Supuestos:
- La lámpara de techo es la única luz de la cocina; la foto de día solo aporta la distribución.
Siguiente paso: refinar-prompt para auditarlo en neutro, o ailab para generarlo (con presupuesto y tu OK).

## 5. Por qué está escrito así

- **`[Critical]`** solo lleva los cuatro riesgos de esta escena: palabras, eje, óptica y texto. El resto va en su tramo.
- **Cada línea de diálogo aparece una vez**, con la forma de decirlo justo antes y la palabra acentuada sin comillas.
- **Quien escucha actúa:** en el tramo 2, Mara deja la taza y aprieta la mandíbula mientras él habla.
- **Las manos terminan antes que la cara:** Mara suelta la taza al empezar el tramo 3 y después cambia la mirada.
- **La luz tiene fuente, calidad, dirección y dónde muere**; la exposición manda en las caras.
- **El móvil está lejos de las manos y nadie lo toca**, y la tarea de Iker es otra (la servilleta): el diálogo habla de una llamada, y un móvil a mano de alguien nervioso tiende a acabar en su mano.
- **Cada uno tiene algo que hacer con las manos** (la taza, la servilleta), y la tarea cambia con las líneas: él deja de romper cuando ella pregunta.
