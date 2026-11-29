# Reparar una generación

Modo para **después** de generar: el vídeo salió con un fallo y hay que corregir el prompt. El principio es el **cambio mínimo**: se toca solo lo que causó el fallo y se protege todo lo que salió bien.

**Regla de oro:** reparar respeta siempre la estética original del prompt (cine, spot, UGC, compacta CCD o testigo espontáneo). Nunca convierte un prompt de una estética a otra.

## Protocolo

1. **Ver el fallo.** Si hay vídeo, mirarlo (con `vervideo` o extrayendo frames con `ffmpeg`); si no, pedir al usuario el segundo exacto y qué ve. Nunca diagnosticar sin saber qué salió.
2. **Nombrar el síntoma** con las tablas de abajo, en una frase y con su tiempo (`a los 4 s el vaso pasa a la otra mano`).
3. **Encontrar la causa en el prompt:** qué línea lo permitió o qué faltaba. Citarla.
4. **Decidir el cambio mínimo:**
   - **Objetivo:** qué tiene que pasar ahora.
   - **Cambio:** qué líneas se añaden, quitan o reescriben (una o dos cosas; nunca rehacer el prompt entero).
   - **Protegido:** lo que salió bien y no se toca.
5. **Comprobar mecánicamente:** ejecutar `python3 scripts/comprobar_prompt.py <archivo>.txt --style <estetica> --duration N` antes de entregar.
6. **Entregar el prompt completo** con el cambio aplicado, la línea de parámetros (`📐 Aspect ratio: ... | ⏱ Duration: ...s`) y, fuera del bloque, una línea: `Cambio: [qué se tocó y por qué].`

Si el fallo se repite tras dos reparaciones, la causa suele ser estructural (demasiada acción por tramo, una referencia que contradice el texto, un movimiento imposible): se dice y se propone reestructurar.

## Tabla general de síntomas (cine, spot y narrativa)

| Síntoma | Causa probable | Cambio mínimo |
|---|---|---|
| La cara cambia a mitad del plano | Referencia sin exclusiones, rasgos que se desvían sin reforzar, ángulo extremo | Reforzar 2 o 3 rasgos que se desvían en `[Characters]` y uno en `[Critical]`; evitar el perfil completo; en `personaje-consistente`, pasar al modo B si hay clip |
| Se mezclan dos personajes | Mapeo colectivo o alias sin handle | Una línea por persona con su handle; `never swap features between them` |
| Aparece el fondo de la hoja de personaje | Falta la exclusión | `Do not use the background or panel layout of @ImageN` |
| La óptica deriva (tele que se vuelve angular) | Sin bloqueo, o movimiento de cámara que lo fuerza | Añadir el candado de deriva; quitar el movimiento que la provoca o separarlo con corte |
| La cámara hace otra cosa o encadena movimientos | Más de un movimiento por tramo, término ambiguo | Un movimiento por tramo con fórmula completa (soporte + dirección + medida + velocidad + causa + final) |
| Temblor digital en vez de cámara en mano | "Shake" o "jitter" sin causa | Reescribir el registro con su causa física (pasos, respiración, impactos) |
| Alguien dice palabras que no están | Contrato de palabras ausente; quien escucha sin acción | Añadir `SPOKEN WORDS` en `[Critical]`; `says nothing in this beat` y una acción para cada oyente |
| Habla quien no debe o mueven los labios dos | Una boca cada vez sin declarar | `Lips move only on the braced lines, and only for their speaker` |
| Diálogo en otro idioma o acento | Idioma implícito | `Dialogue language: Spanish (Spain)` y variedad en la forma de decirlo |
| Diálogo comprimido o cortado | Demasiadas palabras para la duración | Bajar a 2,5 palabras por segundo: más duración o menos texto (con el usuario) |
| La acción se comprime o se salta | Demasiados eventos por tramo | Un evento por tramo; dividir el tramo o recortar |
| Un objeto cambia de mano, se duplica o desaparece | Sin dueño, mano ni cantidad | Dueño, mano y cantidad en `[Props]` y en el tramo donde se mueve |
| Un objeto flota o atraviesa otro | Sin contacto ni sombra | Cadena física con contacto y sombra de contacto |
| El producto cambia de forma o la etiqueta se reescribe | Sin tamaño, sin instancia única, texto pedido | Tamaño en cm, `exactly one`, etiqueta solo por referencia (`never redrawn, rewritten or replaced`) |
| Mira a cámara | Mirada sin declarar | Mirada por tramo y `never looks into the lens` |
| Las miradas se invierten entre planos | Eje sin declarar | Lados de cuadro fijos por persona en `[Critical]` |
| La luz cambia sola | Sin regla de continuidad | `The light changes only as described` y fuente fija |
| Todo está demasiado iluminado de noche | Luz sin fuente o "cinematic lighting" | Solo prácticos con su sitio; `whatever no source reaches stays dark` |
| Niebla o humo que nadie pidió | Palabras de atmósfera sin fuente | `Clear air, no haze, no fog`, o fuente declarada |
| Piel de plástico | Adjetivos de belleza, dial favorecedor sin textura | Quitar los adjetivos; `real pores, fine hair, natural asymmetry` |
| Aparece texto, subtítulos o marca de agua | Sin bloqueo de texto | `No on-screen text, no subtitles, no captions, no watermark` en `[Critical]` |
| Aparece música | Sin política de música | `No music` en `[Audio]` y en `[Maintain Consistency]` |
| Hay un corte que nadie pidió | Toma continua sin declarar, o demasiados cambios de lugar | `ONE continuous take, no transitions` en objetivo y consistencia (en espontáneo/UGC, sin la palabra `cut`) |
| La cámara lenta no vuelve o reinicia el estado | Sin vuelta declarada | Vuelta a tiempo real y `nothing resets` |
| La extensión salta en la unión | Frontera incompleta | Describir pose, objetos, fondo, cámara, luz, dirección y sonido del frame de frontera |
| En la precuela aparece algo del futuro | Sin prohibir la aparición temprana | Declarar qué aparece solo cuando empieza el vídeo fuente |
| Los labios no siguen la pista exacta | Contratos mezclados, diálogo reescrito | Contrato de pista exacta solo; las llaves como asignación |
| Primer frame ignorado | Primer frame descrito como pose o con otro ratio | Describirlo como instante de acción; mismo ratio que la imagen |
| La cara salta de una emoción a otra | Sin base ni reconocimiento, o sin residuo | Añadir el reconocimiento antes y el residuo después |
| Sobreactúa | Todas las zonas al máximo a la vez | Bajar un canal y retrasar el cuerpo: primero ojos, luego boca, luego manos |
| Cara congelada, como una máscara | Ninguna señal pequeña declarada | Respiración, un parpadeo que se prepara, la mandíbula que se suelta un poco |
| Boca de goma | Apertura sin límite | Limitar la apertura y escribir antes la compresión de los labios; cumbre más corta |
| Ojos de muñeca | Mirada sin destino | Un objetivo para la mirada, párpado inferior tenso, cuándo parpadea |
| Sonrisa simétrica y sintética | Sonrisa sin orden | Que una comisura vaya antes y la otra mejilla después |
| Dice en voz alta lo que debía callar | Subtexto escrito con palabras ("una mirada que dice...") | Reescribirlo como conducta, sin comillas ni llaves |
| Balbuceo o la línea dicha dos veces | Línea corta con segundos vacíos en su tramo | Dar trabajo al silencio (una acción, una mirada, un sonido) y estado de boca; o acortar el tramo |
| La acción va y vuelve (avanza y retrocede) | La acción acaba antes que el tramo | Encadenar otra acción en la misma dirección o una pausa con vida, y decir dónde acaba la cámara |
| Las manos actúan y el objeto no cambia | Solo el verbo ("abre la caja") | Escribir la cadena en cinco pasos: estado inicial, qué lo sujeta, dónde va la fuerza, cómo responde, estado final |
| El resultado no se ve o el plano siguiente empieza ya hecho | El estado final no se sostiene | Que el estado final aguante al menos medio segundo antes del corte |
| Aparece una mano de más | Manos sin dueño en un plano con varias personas | Cuántas manos hay en cuadro y de qué manga sale cada una; orden de izquierda a derecha |
| Aparecen muebles o estancias que no estaban | Referencia de lugar sin límite | `The set contains only what @ImageN shows and what this prompt lists` |
| Dos personas salen con la misma altura | Alturas sin fijar | Altura en cm de cada una en `[Characters]` |
| La persona sale diminuta en un plano general | Sin ancla de escala | Un objeto de tamaño conocido junto a ella (una puerta, un coche) y su tamaño en cuadro |
| Un color que no se pidió (una ventana verde, un neón) | El color no tiene dueño | Asignar ese color a una sola fuente y tamaño, o decir que esa fuente está apagada |

**Objeto que se usa sin permiso** (coge el móvil, bebe del vaso): el primer cambio es espacial (alejarlo más de 60 cm de la mano o sacarlo de cuadro) y mirar si el diálogo lo invoca; la frase de "no lo toca" va después. El modelo pesa más lo que está a mano que lo que se prohíbe.

## Síntomas de cámara de consumo (UGC, compacta CCD y espontáneo-viral)

| Síntoma | Causa probable | Cambio mínimo |
|---|---|---|
| Aparece el móvil, manos en la lente o reflejo del aparato | Superficie reflectante en cuadro, se narró una acción del aparato ("lifts the phone") o se nombró "phone" muchas veces | Quitar o reorientar la superficie reflectante; reescribir el movimiento como movimiento del encuadre (`the frame rises`); dejar una sola prohibición en `[Maintain Consistency]` |
| El vídeo sale demasiado estabilizado, con bokeh o cinematográfico | Falta perfil de cámara en mano con causa, o se colaron palabras como `smooth`, `cinematic` o `shallow depth` | Poner causa física del temblor (pasos, muñeca, respiración), quitar adjetivos de cine y declarar en móvil `Full depth of field; everything in focus front to back` |
| La adaptación de exposición (AE) oscurece o apaga las luces de la sala | El modelo lee el cambio de brillo como fallo o apagón de la luz | Declarar la AE como medición interna (`camera metering, never a light dimming`) y añadir en `[Maintain Consistency]`: `★ NO LIGHT IN THIS SCENE EVER CHANGES. ★` |
| Corte inesperado en toma continua (al levantarse, en un whip pan o por escribir `no cuts`) | Aparece la palabra `cut` (el modelo la ejecuta) o un cambio de postura grande con reencuadre brusco | Eliminar toda aparición de la palabra `cut`, usar `Same continuous take.`, dar encuadre inicial que contenga la acción y un único movimiento lento |
| Dos personajes con ropa similar se funden o intercambian | Pronombres sueltos o falta de posiciones y roles fijos | Fijar posiciones (`screen-left` / `screen-right`), nombrar por rol en cada frase sin pronombres sueltos y añadir `never fuse, never swap` |
| Zoom digital o óptico donde debía haber acercamiento andando (CCD) | Verbo ambiguo (`pushes in` sin aclarar, o uso de `zoom`) | Escribir `physical movement forward, NEVER a zoom; the subject grows larger because distance closes physically` |

## Lo que no se hace al reparar

- Reescribir el prompt entero "por si acaso": se pierde lo que salió bien.
- Añadir un bloque de negativas al final.
- Cambiar a la vez la óptica, la luz y la acción: si sale mejor, no se sabe por qué.
- Prometer que el fallo no volverá: la generación no es determinista. Se dice "esto reduce el riesgo".
