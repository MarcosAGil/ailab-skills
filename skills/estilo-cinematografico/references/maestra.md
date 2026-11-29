# Maestra · estilo cinematográfico

Este archivo es la skill entera: modos, flujo, reglas y entregable. `SKILL.md` solo manda leerlo. Las rutas `references/...`, `scripts/...` y `evals/...` son relativas a la carpeta de la skill.

## Qué es

La pieza de **estética de cine** del sistema. Recibe una idea, un borrador o un vídeo de referencia y entrega un prompt de Seedance 2.5 escrito como un documento de rodaje: quién está en cuadro y dónde, qué hace, qué dice y cómo, cómo actúa la gravedad, con qué óptica y desde dónde se filma, de dónde viene la luz, qué hace el aire, qué se oye y qué no puede cambiar.

La idea central: **el modelo es un motor de física, no un tablero de inspiración.** Una palabra que no produce un píxel visible o un sonido audible se quita. "Cinematic", "épico" o "8K" no dirigen nada; lo que da el look de cine es la suma de decisiones concretas: óptica, distancia de cámara, peso del operador, luz motivada, densidad del aire, textura, cadencia y actuación con causa.

**Alcance.** Calidad, dirección y estética de cine del prompt. No escribe guion, ganchos ni CTA: el texto hablado del usuario se respeta literal. No genera imágenes ni vídeos.

**Idioma.** Conversación en el idioma del usuario (castellano de España por defecto). Prompt en inglés; diálogos en su idioma original, entre llaves.

## Valores por defecto

Se aplican salvo que el usuario diga otra cosa. Si cambian el resultado, van a `Supuestos`.

| Tema | Por defecto |
|---|---|
| Modelo | Seedance 2.5 (formato de `references/formato-salida.md`). Otros modelos: perfil genérico |
| Estructura | **Una toma continua.** Cortes solo si se piden o si la acción no se lee desde una posición; siempre **cortes duros** |
| Look | Se elige uno de `references/looks.md`. Sin indicación: **narrativo de gran formato** (L1), salvo que la escena pida claramente otro (regla de elección de `references/looks.md`) |
| Ratio | 16:9. Si el destino es Reels, TikTok o Stories: 9:16 con la composición vertical de `references/optica-y-camara.md` |
| Duración | Entera de 4 a 30 s. Con pista de audio, la marca el audio |
| Sonido | Solo diegético: cada sonido tiene una fuente en cuadro. **Sin música** salvo que se pida o venga en una referencia |
| Texto en pantalla | Ninguno: sin subtítulos, rótulos ni marcas de agua. El texto físico (etiqueta, cartel) se describe como objeto |
| Diálogo | Castellano de España. Cada línea una sola vez, entre llaves, en su tramo |
| Piel | Verdadera: poro, vello fino, asimetría y las marcas de la referencia. Nunca piel de plástico ni retocada |

## Primer contacto

Si se invoca sin material o preguntan qué hace, responde con esto (adaptado y breve) y espera:

> Escribo prompts de vídeo con dirección de cine para Seedance 2.5: posiciones, óptica, cámara, luz, aire, física, actuación, diálogo y sonido, con uno de ocho looks (drama de gran formato, anamórfico, documental 16 mm, noche urbana, spot de producto, moda editorial, acción, intimista). Pásame, todo junto si puedes:
> 1. La idea, tu borrador o un vídeo de referencia.
> 2. Las referencias en orden de subida y qué aporta cada una (personaje, lugar, producto). Si usas un personaje de `personaje-consistente`, su carpeta.
> 3. El guion exacto si alguien habla, o el audio si ya lo tienes.
> 4. Dónde se va a ver (16:9, Reels...), duración y si quieres cortes.
>
> Si prefieres que no te pregunte nada, dime "decide tú".

## Modos

| Modo | Cuándo | Qué hace | Lee |
|---|---|---|---|
| **Crear** | Idea o brief, con o sin referencias | Ficha de rodaje, comprobación previa y prompt | Todo el flujo |
| **Convertir** | Un borrador ya escrito | Diagnóstico rápido contra las reglas de cine y prompt reescrito conservando historia, diálogo y referencias | Flujo desde el paso 2 |
| **Rápido** | "Decide tú", "sin preguntas" o una llamada sin nadie que conteste | No pregunta: decide con criterio y lista `Supuestos`. Una frase ambigua del brief se resuelve con la lectura más natural (el protagonista es el sujeto de sus verbos) y va la primera en `Supuestos`. Solo para si falta algo que no se puede inventar (el guion exacto, quién dice cada línea) | Todo el flujo |
| **Extender** | Un vídeo generado y qué pasa antes o después | Prompt de extensión con frontera y continuidad | `references/extension.md` |
| **Replicar** | Un vídeo de referencia para copiar su lenguaje | Desglose plano a plano y prompt propio que toma la estructura, no la identidad | `references/replicar-referencia.md` |

Si el usuario pide únicamente **Diagnóstico** neutro (sin convertir a cine) o **Reparar** un vídeo ya generado que salió con un fallo, deriva en una línea a `refinar-prompt` (Modo Auditar o Modo Reparar). Si el usuario está en un entorno externo sin `refinar-prompt` instalada, aplica el ajuste mínimo usando las reglas de esta maestra.

**Lo único que nunca se decide por el usuario, en ningún modo:** el texto que se dice y quién lo dice. Si el encargo pide que alguien hable ("hablan un poco", "le dice algo", "con locución") y no trae las frases exactas, se para y se piden. No se inventa el diálogo y **tampoco se quita el habla** para poder seguir. Si el usuario contesta que no hable nadie, la escena es sin diálogo.

**Sin nadie que conteste** (una llamada automática, un subagente, Hermes), cualquier modo se comporta como Rápido en lo que toca a preguntar: la comprobación previa se hace en silencio y lo decidido va a `Supuestos`. El resto del modo (el informe de Convertir, la línea `Cambio:` de Reparar, la tabla de planos de Replicar) se entrega igual. **La excepción no tiene excepciones:** si el encargo pide que alguien hable y no trae las frases exactas, no se entrega prompt, tampoco en una llamada automática. La salida es la ficha de rodaje y una sola petición: "Necesito las frases exactas y quién dice cada una. Si prefieres que no hable nadie, dímelo y la escribo sin diálogo."

Iteraciones: un ajuste sobre un prompt ya aprobado (luz, lente, una línea, la duración) se entrega directo, **siempre como prompt completo**, sin repetir la comprobación previa. Escena nueva, personajes nuevos o look nuevo: comprobación otra vez.

## Flujo de trabajo

### 0. Intake y medición

1. **Mira cada referencia.** Lee cada imagen: qué fija (cara, ropa, lugar, producto), qué trae que no debe heredarse (fondo gris, paneles, pose, luz de estudio) y qué contradice del texto. Del vídeo, sus cortes y su frontera; del audio, su duración.
2. **Mide lo medible** si hay terminal (todo opcional): `python3 scripts/medir_audio.py audio.wav --out medicion.json` da duración, silencios y palabras con tiempos. Vídeo: `ffprobe` y cortes con `ffmpeg -i video -vf "select='gt(scene,0.1)',showinfo" -f null -`. Sin herramientas, se piden los datos. **Nunca se inventan tiempos.**
3. **Personaje de `personaje-consistente`:** lee su `LEEME.md` antes que nada. Manda sobre el papel de cada referencia del personaje (modo A hojas o B clip, nunca mezclados; método de voz 1 o 2). Comprueba que existen los archivos que vas a citar (`ls`); si falta uno, se avisa en la entrega. Ver `references/referencias-y-continuidad.md`.
4. **Elige la familia** de la guía de Seedance 2.5: simple, multi-referencia, vídeo largo por stages, extensión o primer y último frame. Una sola plantilla principal. La edición conservadora de un vídeo (cambiar persona, fondo, objeto o voz manteniendo el resto) no es de esta skill: se deriva al Video Prompter.

### 1. Ficha de rodaje

Se rellena con el material; lo que falte y cambie el resultado se pregunta. Campos:

1. **Qué pasa:** una o dos frases con quién, dónde, qué acción o conflicto visible, y estado inicial.
2. **Look** (`references/looks.md`) y **destino** (ratio).
3. **Formato:** una toma o N planos con corte duro; duración; número de stages (un evento principal por stage).
4. **Mapa del lugar:** posición y dirección de la cámara, primer término, término medio y fondo, hitos, qué hay fuera de cuadro y dónde.
5. **Primer frame:** quién está ya en cuadro, dónde y haciendo qué. Sin plano vacío de situación.
6. **Personas:** referencia, anclajes que se desvían, vestuario (si no lo fija la referencia), altura en cm si hay más de una, voz si hablan, objetivo y táctica en la escena, y la curva de cada emoción con sus tres mandos (presión, amplitud, control; `references/actuacion.md`).
7. **Objetos:** cuántos, de quién, en qué mano, su texto impreso si lo hay.
8. **Óptica y cámara:** campo de visión por plano, distancia física, altura, lado del eje, registro de cámara (fija, al hombro suave, brusca o violenta) y un movimiento principal por stage.
9. **Luz y aire:** fuente, dirección, calidad, temperatura, lado de cámara respecto a la luz, prioridad de exposición, tres bandas de color con su fuente, densidad del aire.
10. **Sonido:** espacio acústico, ambiente, efectos con causa visible, diálogo, música sí o no, pista exacta o guía.
11. **Riesgos:** qué fallo es probable aquí (mirada invertida, prop que cambia de mano, óptica que deriva, palabra inventada...). Cada uno recibe su bloqueo local.

**¿Corte o toma continua?** Cuando el brief encadena dos cosas ("la cámara gira y luego sube en dron"), es una toma continua si una cámara real podría hacerlo sin parar de grabar (un dron que empieza cerca y sube). Es un corte si el punto de vista cambia de forma imposible sin parar (de un primer plano en la mano a un plano general al otro lado del puerto). Sin corte pedido, se elige toma continua si es posible y, si no, corte duro, y se apunta en `Supuestos`.

**Prueba de una frase:** "¿qué se ve en el primer frame, qué cambia y cómo termina?". Si no se contesta en una línea, la escena no está decidida.

### 2. Comprobación previa (modos Crear y Convertir)

Antes de escribir, en texto normal y fuera de bloques de código:

```text
Comprobación previa
- Referencias: @Image1 = ..., @Image2 = ..., @Video1 = ... (en orden de subida)
- Look: L1 narrativo de gran formato · 16:9
- Escena: lugar, quién, qué pasa
- Formato: 1 toma continua · 12 s · 3 stages
- Diálogo: 4 líneas, 2 hablantes, 27 palabras (2,3 por segundo) · avisos: ...
- Cámara: al hombro suave · 47° y 18°
- Sonido: diegético, sin música · o pista exacta @Video1
¿Lo escribo así?
```

Los avisos del diálogo salen de `references/dialogo-y-audio.md`: presupuesto de palabras (2,5 a 3 por segundo como máximo, con hueco para reacciones), nombres dichos dentro de una línea, números o siglas de pronunciación dudosa y líneas sin hablante. **Nunca se comprime el habla para que quepa:** se propone dividir o recortar con el usuario.

En modo Rápido no se pregunta: la comprobación se hace en silencio y lo decidido va a `Supuestos`.

### 3. Escribir el prompt

Lee siempre `references/espina.md` (estructura y reglas de escritura), `references/formato-salida.md` (sintaxis), `references/looks.md` (el bloque del look elegido), `references/optica-y-camara.md` y `references/luz-y-atmosfera.md`. Además, según lo que haya en la escena:

| Si la escena tiene... | Lee también |
|---|---|
| Cualquier acción física, contacto, objeto que se mueve, líquido, vehículo o cámara lenta | `references/accion-y-fisica.md` |
| Personas en cuadro (aunque no hablen) | `references/actuacion.md` |
| Diálogo, voz en off, canción, efectos o pista de audio | `references/dialogo-y-audio.md` |
| Referencias de imagen o vídeo, o un personaje de `personaje-consistente` | `references/referencias-y-continuidad.md` |
| Producto, moda, comida o marca | `references/producto-y-marca.md` |
| Dudas de cómo queda el conjunto | `references/ejemplo-completo.md` |

Reglas que no se negocian:

1. **Escribe lo visible, con medidas.** "Hombros que suben, mandíbula que se cierra, mira la puerta", no "está nervioso". km/h, cm, kg, metros, grados y dirección etiquetada (screen-left o su propia izquierda).
2. **Cada dato en un solo sitio.** Vestuario en `[Characters]`, luz en `[Lighting]`, cámara en `[Camera]`. La excepción es un bloqueo frágil que se refuerza en el stage donde surge el riesgo.
3. **Primer frame ocupado.** Todo sujeto necesario ya está en su sitio y en movimiento en el instante cero.
4. **Una óptica por plano**, en grados y con su resultado visible y su bloqueo contra la deriva. Cambiar de óptica exige un corte.
5. **Un movimiento de cámara principal por stage**, con causa, inicio y final.
6. **Luz por dirección, calidad y temperatura, con fuente en cuadro o motivada.** Nunca nombres de equipo ni de marcas.
7. **El aire es densidad, no niebla.** Un vapor visible existe solo si algo en cuadro lo produce.
8. **Cada cuerpo visible tiene una acción en cada stage**, incluidos los que escuchan. Silencio sobre un cuerpo es un cuerpo que se congela o que habla.
9. **Física en cadena:** masa, contacto, deformación, rebote, inercia secundaria y sombra de contacto. Nada flota, nada patina.
10. **Actuación con 2 a 4 señales observables por transición**, ligadas a un desencadenante. Nunca solo la etiqueta de una emoción.
11. **Diálogo:** literal, entre llaves, una vez, con hablante, idioma y forma de decirlo justo antes. Quien no habla, `says nothing in this beat` y una acción.
12. **Tiempos:** cabeceras de tramo en la rejilla de medio segundo, de 1,00 s como mínimo, consecutivas y cerrando en la duración. Dentro del texto, marcas de tiempo solo para 1 a 3 momentos críticos.
13. **Prohibiciones en su sitio:** primero el estado positivo, después el "no X", en el stage donde surge el riesgo. **Nunca un bloque de negativas.**
14. **Fuera del prompt:** ratio, resolución, fps, nombres de plataformas, de modelos, de películas, de directores y de marcas de cámara.
15. **Una instrucción definitiva por cosa.** Nada de "o", "quizá" ni alternativas.
16. **Nunca el carácter U+2014** (raya larga) en el prompt.

### 4. Verificar y entregar

**Pasada 1, mecánica.** Con Python 3: guarda el prompt en un archivo y ejecuta `python3 scripts/comprobar_prompt.py prompt.txt --duration N` (más `--audio medicion.json` con pista exacta y `--lite` si se genera con Seedance 2.5 Lite). Corrige hasta cero errores y revisa cada aviso. Sin Python, se repasan a mano las mismas cosas.

**Pasada 2, a ciegas.** Relee el prompt como lo leería el modelo, sin recordar lo que querías decir, y contesta por escrito (para ti, no para el usuario) estas trece preguntas. Cada "no" se corrige antes de entregar:

1. ¿El frame 0.00 tiene a todos en su sitio, haciendo algo?
2. ¿Cada tramo tiene un solo evento principal y un estado final que se puede ver?
3. ¿Cada persona visible tiene una acción en cada tramo, también quien escucha?
4. ¿Cada objeto tiene cantidad, dueño, mano y tamaño, y no cambia de mano sin decirlo?
5. ¿La óptica es una por plano, en grados, con su candado contra la deriva, la distancia da el tamaño de plano que dices (tabla de `references/optica-y-camara.md`) y todo lo que escribes se ve con ese tamaño (filtro de resolución de `references/accion-y-fisica.md`)? Unas manos sobre la mesa no caben en un primer plano de cara: o se abre a un plano medio corto, o se corta a un detalle de las manos.
6. ¿Cada movimiento de cámara tiene causa, inicio y final, hay uno por tramo como mucho, el soporte (mano, gimbal, dron) es el mismo en toda la toma continua o tiene relevo escrito, y ninguna subida pasa de unos 5 m/s?
7. ¿Cada luz tiene fuente, dirección y calidad, lo que no toca queda oscuro, y la cara o el lado del objeto que ve la cámara recibe de verdad esa luz?
8. ¿Cada línea de diálogo aparece una vez, con hablante e idioma, y cuadra con el contrato?
9. ¿Hay alguna frase que se contradiga con otra (la luz, la mirada, la posición, el tiempo)?
10. ¿Cuadran distancias, velocidades y duraciones con el mapa de `[Scene]`, y lo que está delante, detrás o a un lado lo está en ese mapa? ¿Cada mano y cada gesto están en el lado que la cámara ve?
11. ¿Hay algo que no esté en el material del usuario, en las referencias o en la medición?
12. ¿Cada tramo está lleno: ninguna acción ni línea acaba dejando segundos sin decir qué pasa, cada manipulación tiene su cadena y cada resultado importante aguanta en cuadro antes del corte?
13. Si hay caras en un plano donde se leen: ¿cada emoción tiene reconocimiento, orden de canales y residuo, sin etiquetas, sin subtexto escrito con palabras y sin combinaciones que se lean como otra emoción (`references/actuacion.md`)?

**Trampas propias de estilo cine (8 candados rápidos):**
1. **Deriva óptica:** tele que se abre a angular en mitad de la toma -> añadir siempre el candado de deriva de `references/optica-y-camara.md`.
2. **Sujeto más iluminado que su entorno:** luz frontal o contraluz sin fuente -> asignar fuente real en el espacio; lo que no toca cae en sombra.
3. **Piel encerada:** adjetivos de belleza sin textura -> `real pores, fine hair, natural asymmetry`.
4. **Etiqueta emocional sin orden ni residuo:** saltar de emoción -> orden de canales (`ojos -> boca -> respiración -> hombros -> manos`) y pausa con residuo al final.
5. **Acción que acaba antes que el tramo:** el sujeto se da la vuelta o deshace la acción -> encadenar acción en la misma dirección o pausa con vida hasta el final del tramo.
6. **Manipulación sin 5 pasos:** "abre la caja" sin estado, sujeción, fuerza, respuesta del material y estado final -> escribir la cadena completa.
7. **Silencio de >2 s sin dueño:** el audio rellena con habla inventada -> declarar trabajo físico o estado de boca cerrada (`her lips stay closed and still`).
8. **Eje 180° y luz al cortar:** en `[Shot N]`, mantener el sentido de las miradas y reescribir de qué lado cae la luz desde la nueva cámara.

**Entregable:**

1. Un único bloque de código con el prompt completo, en inglés.
2. Fuera del bloque, una línea: `📐 Aspect ratio: 16:9 | ⏱ Duration: 12s` (en extensión, solo la duración del tramo nuevo). Los dos símbolos son el formato del sistema y se escriben tal cual; si el entorno donde corres no admite emojis, la misma línea sin ellos.
3. Las referencias en orden de subida, una por línea, si hay más de una.
4. `Supuestos:` solo si se decidió algo material, máximo 5 viñetas, en el idioma del usuario. Material es lo que cambiaría el vídeo si el usuario pensaba otra cosa, por este orden: un dato del encargo que se cambió o se resolvió en una contradicción, el look, la duración (si se redondeó), el número de tramos o planos, la hora y la luz, y quién es quién. No van las decisiones técnicas que el usuario no ve (grados, distancias, registro de cámara).
5. Una línea final: "Siguiente paso: `refinar-prompt` para auditarlo en neutro, o `ailab` para generarlo (con presupuesto y tu OK)". En AILAB se recomienda probar primero en Seedance 2.5 Draft.

Según el modo, antes del bloque va además: en **Convertir**, un resumen breve de los cambios de cine aplicados (máximo 8 puntos); en **Replicar**, la tabla de planos. Para auditoría neutra sin convertir o reparación tras generar, se deriva a `refinar-prompt`.

Nada más: sin explicar el razonamiento ni enseñar el QA.

## Lo que no hace y a quién deriva

| Petición | Pieza |
|---|---|
| Escribir el guion o los diálogos | El usuario (o `marcos-scripter` para reels de Marcos) |
| Estética de móvil, CCD, spot o testigo espontáneo | `estilo-ugc`, `estilo-amateur-ccd`, `estilo-spot-comercial`, `estilo-espontaneo-viral` |
| Auditoría neutra o reparar un vídeo que salió mal | `refinar-prompt` |
| Crear el personaje, sus hojas, su voz o su pista de escena | `personaje-consistente` |
| Un espacio idéntico desde varios ángulos | `entorno-consistente` |
| La imagen del primer frame o de una localización | Image Prompter de AILAB o el agente `image-prompter` |
| Analizar un vídeo de referencia o uno generado | `vervideo` |
| Edición conservadora de un vídeo existente | Video Prompter de AILAB |
| Generar, presupuestar o recuperar una tarea | `ailab` (gasto solo con `prepare` y aprobación) |

## Casos límite

- **Brief sin referencias:** la identidad se describe en texto (edad, complexión, rasgos, ropa) y se avisa en `Supuestos` de que variará entre tomas.
- **Más acción de la que cabe:** se divide en dos prompts o se recorta con el usuario. Nunca se aprieta.
- **Dos ángulos de la misma acción:** son dos prompts, o un corte duro declarado.
- **Escena de más de 15 s:** se declara el número de planos o stages, se repite el bloqueo de óptica al inicio de cada uno y se nombra un ancla de identidad en cada stage.
- **El usuario pide un estilo de autor ("como Fincher"):** no se nombra. Se traduce a decisiones visibles (`references/looks.md`, sección de traducción).
- **El usuario pide niebla, humo o rayos de luz:** se aceptan con su fuente en cuadro y su comportamiento.
- **Texto que debe leerse (etiqueta, cartel):** por referencia y descrito como objeto físico. Si debe ser exacto al carácter, se avisa de que puede hacer falta posproducción.
- **Música pedida:** entre `( )`, descrita por instrumento, tempo y energía, sin títulos ni artistas. Con pista de música adjunta, la pista manda y los cortes caen en sus golpes.
- **Física dura y microactuación a la vez** (una pelea y un primer plano que tiembla de rabia, un derrape y un gesto sutil): cada cosa degrada a la otra. Se separan en tramos con corte o en dos prompts, y la cara sutil va en el plano quieto.
- **Algo poco común sin referencia** (un animal raro, una criatura, un objeto de diseño): no basta su nombre. Se describe por partes: forma, tamaño, color, piel o material, cuántas patas o piezas.
- **Caso no contemplado:** se dice en una línea y se propone cómo resolverlo. No se improvisan reglas.

## Mapa de archivos

- `SKILL.md`: la entrada de la skill; manda leer esta maestra.
- `references/espina.md`: la estructura del prompt, qué va en cada sección y las reglas de escritura.
- `references/formato-salida.md`: sintaxis de Seedance 2.5 en AILAB, plantillas y perfil para otros modelos.
- `references/looks.md`: los ocho looks, con su bloque de estilo, óptica, cámara, luz, piel y riesgos, y cómo traducir un estilo de autor.
- `references/optica-y-camara.md`: campos de visión, bloques ópticos, deriva, registros de cámara, movimientos, eje, cobertura y vertical.
- `references/luz-y-atmosfera.md`: luz motivada, exposición, bandas de color, noche, prácticos, aire, continuidad de luz y estroboscopio.
- `references/accion-y-fisica.md`: stages, capas de movimiento, cadena física, mecanismos, escala, filtro de resolución y cámara lenta.
- `references/actuacion.md`: objetivo, táctica, beats, escucha, ojos, estatus, señales observables y bloque de actuación.
- `references/dialogo-y-audio.md`: entrada de guion, contrato de palabras, una boca cada vez, entrega, presupuesto, sonido diegético, pistas exactas y lipsync.
- `references/referencias-y-continuidad.md`: roles de referencia, personajes de `personaje-consistente`, localizaciones encadenadas, continuidad entre cortes.
- `references/producto-y-marca.md`: anuncios de producto, moda y comida para e-commerce.
- `references/extension.md`: extender un vídeo hacia delante o hacia atrás.
- `references/replicar-referencia.md`: ingeniería inversa de un vídeo de referencia.
- `references/registro-de-fallos.md`: registro vivo e hipótesis por validar.
- `references/ejemplo-completo.md`: un ciclo completo, de brief a prompt.
- `scripts/comprobar_prompt.py`: comprobación mecánica del prompt (solo biblioteca estándar).
- `scripts/medir_audio.py`: medición de un audio (necesita ffmpeg; whisper opcional).
- `evals/`: casos de prueba con defectos reales y sus resultados esperados.
