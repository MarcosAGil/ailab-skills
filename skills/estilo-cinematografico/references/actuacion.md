# Actuación

El modelo no entiende "triste" ni "nervioso". Entiende hombros, ojos, manos, respiración y tiempo. Actuar en un prompt es escribir **qué haría un actor con el cuerpo** para conseguir algo de otra persona.

## La escena por dentro

Antes de escribir señales, se decide para cada personaje:

1. **Objetivo:** qué quiere conseguir del otro en esta escena (que se quede, que confiese, que no se dé cuenta).
2. **Obstáculo:** qué se lo impide.
3. **Táctica:** cómo lo intenta (seducir, presionar, quitar importancia, callar).
4. **Beats:** los momentos en que cambia de táctica. Cada cambio es una transición visible.
5. **Subtexto:** lo que piensa y no dice. No se escribe en el prompt; se convierte en señales.

Esto no va en el prompt como texto. Va como señales.

## La curva de una emoción

Una emoción que cambia no salta de un estado a otro: pasa por fases. Se eligen las que caben en la duración:

1. **Base:** cómo está antes de que pase nada.
2. **Reconocimiento:** entiende lo que acaba de ver u oír. Se nota primero en la mirada (se detiene, parpadea, enfoca).
3. **Resistencia:** intenta mantener la cara que tenía (la sonrisa social, la calma).
4. **Fuga:** algo se le escapa por un canal (el párpado inferior, la mandíbula, la respiración).
5. **Cumbre:** la frase, la decisión o la pérdida de control.
6. **Residuo:** lo que queda después. La cara no vuelve a cero: queda la mirada baja, la sonrisa a medias, la respiración aún rápida.

El residuo es la fase que más se olvida y la que más verdad da. Un tramo que acaba en la cumbre deja al modelo sin saber qué hacer con la cara, y suele devolverla a neutra de golpe. El residuo es una pausa con vida, no necesita acción nueva: se llena con la respiración que aún no se calma, la mirada que no vuelve, un gesto pequeño (se pasa el pulgar por el borde del papel) y la cara que se queda a medio camino.

Tiempos orientativos: un reconocimiento con residuo, en primer plano, cabe en 3 a 4 s; reconocimiento, resistencia y residuo, en 5 a 6 s; con una frase o un acercamiento, en 7 a 9 s. Se ajustan a la rejilla de medio segundo y a la densidad de `espina.md`.

## Tres mandos de intensidad

Para cada personaje y cada fase se deciden, en la ficha de rodaje y no en el prompt, tres valores del 1 al 5:

- **Presión:** cuánto siente por dentro.
- **Amplitud:** cuánto se le nota por fuera.
- **Control:** cuánto lo contiene.

Separarlos evita la cara de catálogo. Alguien entumecido tiene presión 5, amplitud 1 y control 5: casi no se mueve, pero la mirada no fija nada y parpadea despacio. Una crisis que se rompe empieza en presión 5, amplitud 1 y control 5, y acaba en amplitud 5 y control 1. En el prompt los números se traducen a señales; nunca se escriben.

## Orden de los canales

Cuando una emoción cambia, el cuerpo no se mueve todo a la vez. El orden que se lee como verdad:

1. Ojos y párpados (la mirada se detiene, el párpado inferior se tensa).
2. Boca y mandíbula (los labios se aprietan, la mandíbula se cierra).
3. Respiración (contiene el aire, exhala por la nariz).
4. Cabeza y hombros.
5. Manos.
6. Voz.

Se escribe en ese orden y con `then` entre canales: `Her eyes stop on the letter, then her lips press together, then she holds her breath.` Toda la cara a la vez y al máximo parece una animación.

## Señales observables

Por cada transición, **de 2 a 4 señales** del cuerpo, ligadas a un desencadenante:

```text
When Iker says the name, Mara stops stirring, her eyes drop to the cup for one second, she exhales through her nose and sets the spoon down without a sound.
```

Familias de señales:

| Familia | Ejemplos |
|---|---|
| Ojos | Aparta la mirada, la sostiene sin parpadear, mira la puerta, parpadea más rápido, se le humedecen sin llorar |
| Boca y mandíbula | Aprieta los labios, se muerde el interior de la mejilla, la mandíbula se cierra, una sonrisa que no llega a los ojos |
| Respiración | Contiene el aire, exhala por la nariz, el pecho sube rápido, un suspiro corto antes de hablar |
| Manos | Deja de hacer lo que hacía, toca un objeto propio (anillo, manga), cierra el puño bajo la mesa, se frota el pulgar |
| Cuerpo | Se echa atrás 10 cm, gira los hombros hacia la salida, se cruza de brazos, el peso pasa al pie de atrás |
| Tiempo | Tarda un segundo en contestar, contesta demasiado rápido, interrumpe |

- **Medidas solo para el cuerpo en el espacio y para los objetos** (se echa atrás 10 cm, gira 90°). En la cara y los hombros se nombra el gesto y su duración, sin medidas: `her jaw tightens for a second`, no `her jaw lowers 3 mm`. El modelo no mide milímetros: los ignora o los exagera.
- **Cada señal se tiene que ver** con el encuadre del tramo (filtro de resolución de `accion-y-fisica.md`). En plano general o desde un dron, solo postura y dirección.
- **Nunca solo la etiqueta.** "She looks sad" no produce nada. "Her chin drops, she blinks slowly twice and stops answering" sí.
- **Menos es más en primer plano.** A 18° una sola señal sostenida pesa más que cuatro.
- **En primer plano de cara, las manos no se ven.** Si la escena necesita a la vez la cara y lo que hacen las manos (abrir una carta, servir), o se abre a un plano medio corto que incluya la mesa, o se corta a un detalle de las manos. Ver la tabla de tamaños de `optica-y-camara.md`.
- **Señales que no se contradicen.** No se sonríe y se aprieta la mandíbula a la vez salvo que esa contradicción sea el subtexto, y entonces se dice cuál gana.

## La cara por zonas

Cuando el plano es lo bastante cerrado para ver la cara (filtro de resolución de `accion-y-fisica.md`), cada señal se escribe por la zona que se mueve, en lenguaje llano:

| Zona | Gesto | Cómo se escribe |
|---|---|---|
| Cejas | El extremo interior sube | `the inner ends of her brows lift slightly` |
| Cejas | Se juntan y bajan | `his brows draw together and press down` |
| Párpados | El superior sube y deja ver más iris | `her upper lids lift and show more of the iris` |
| Párpados | El inferior se tensa y estrecha el ojo | `his lower lids firm and his eyes narrow` |
| Mejillas | Suben y marcan arrugas junto al ojo | `her cheeks rise and crease at the outer corners of her eyes` |
| Nariz | Se arruga | `the bridge of his nose wrinkles` |
| Labios | Comisuras arriba o abajo | `the corners of her mouth turn up` / `turn down` |
| Labios | Se aprietan en una línea | `his lips press into a flat line` |
| Labios | Se separan sin abrir la mandíbula | `her lips part without the jaw dropping` |
| Barbilla | Se tensa y se arruga | `his chin tightens and puckers` |
| Mandíbula | Se cierra o se suelta | `her jaw sets` / `her jaw loosens` |

### Combinaciones que se leen bien

| Lo que se quiere | Señales |
|---|---|
| Gracia contenida | Mejillas que suben poco, una comisura que sube antes que la otra, los ojos se estrechan por fuera. Nunca una sonrisa con dientes de golpe |
| Dolor que se aguanta | Cejas que suben por dentro, párpado inferior tenso, labios que se aprietan y luego se sueltan, barbilla tensa, los ojos se humedecen sin lágrima |
| Decepción | La mirada atenta se apaga y baja, la boca pierde tensión (no hace un puchero), la mandíbula se suelta, una exhalación larga |
| Ira | Cejas juntas y bajas, párpados tensos, labios apretados o mandíbula firme, la mirada fija en el otro. Los ojos muy abiertos la convierten en miedo |
| Miedo | Cejas y párpados superiores arriba, párpado inferior tenso, labios separados, una inspiración corta. Sin la tensión del párpado inferior se lee como sorpresa |
| Asco | Nariz arrugada, labio superior que sube, la cabeza se retira un poco |
| Desprecio | Una sola comisura que se tensa o sube, mirada de lado |
| Entumecimiento | Menos movimiento, no ninguno: mirada sin foco, parpadeo lento, mandíbula suelta, reacción con retraso |
| Sonrisa social que esconde sospecha | Sonríe la boca, los ojos se quedan fríos y fijos, la sonrisa se apaga antes de apartar la mirada |
| Alivio | La mirada se sostiene un instante, exhalación larga, los párpados se ablandan, la mandíbula se suelta, una sonrisa desigual |

### Choques que el modelo no resuelve

- Mejillas muy subidas con los ojos muy abiertos.
- Una sonrisa ancha y simétrica en una escena de pena, desprecio o rabia contenida.
- Mandíbula abierta y labios apretados en el mismo instante.
- Cejas relajadas en una ira intensa.
- Simetría perfecta de la cara: se lee como pose o como imagen sintética. Una comisura o una ceja va antes que la otra.
- Parpadeos idénticos y regulares, o contacto visual sin pausa: se lee como mecánico.

### La cámara al servicio de la cara

- La cámara se queda lo bastante quieta para leer párpados, labios y mandíbula.
- Un empuje hacia la cara empieza después del reconocimiento y para antes de la cumbre.
- Nunca una órbita alrededor de una cara que hace algo sutil.
- El foco va al ojo más cercano a cámara; en la cumbre, los dos ojos no se desenfocan.
- El cambio de tamaño de plano, la luz y la cara no cambian en el mismo instante.

## Escuchar

Quien escucha también actúa. **Cada cuerpo visible tiene una acción en cada tramo.**

```text
Iker says nothing in this beat. He listens with his eyes on her hands, his thumb rubbing the edge of the table, and he nods once, slowly, at the end of her line.
```

Un personaje sin acción declarada mientras otro habla tiende a mover los labios (y a robar la línea) o a congelarse como una foto.

## Mirada

- Se declara a dónde mira cada uno en cada tramo: al otro, al objeto, a la puerta, al suelo.
- **Nunca a cámara** salvo que se pida (`never looks into the lens`).
- En diálogo, las miradas respetan el eje: quien está en screen-left mira a screen-right.
- Un cambio de mirada es un evento: tiene causa y tiempo.

## Estatus y distancia

- **Estatus:** quién domina el espacio. El de estatus alto se mueve menos, ocupa más, no se apresura, mira sin buscar aprobación. El de estatus bajo se ajusta, mira más, se acerca menos.
- **Distancia:** íntima (menos de 45 cm), personal (45 cm a 1,2 m), social (1,2 a 3,5 m). Un cambio de distancia es un evento con causa.

## Tarea física

Una escena con algo que hacer con las manos (cocinar, recoger, fumar, reparar) suena más verdadera que dos personas quietas hablando. En un diálogo de más de 8 s, **cada personaje tiene una tarea** (secar un vaso, remover el café, doblar una servilleta); "hands flat on the table" durante toda la toma congela el cuerpo. La tarea:

- Es concreta y tiene estados (pelar la tercera patata, cerrar la maleta).
- Se interrumpe o se acelera según la emoción, y eso es la actuación.
- No usa objetos que el diálogo nombra o invoca: si se habla de una llamada, el móvil no es la tarea (el modelo tiende a cogerlo).

## Identidad vocal

Si la persona habla y no hay pista exacta, su voz se fija en `[Characters]`:

```text
Voice: [age range] [gender] voice, [pitch: low/mid/high], [pace: slow/measured/quick], [texture: warm, husky, clear, nasal, breathy], [accent: Castilian Spanish from Madrid], [energy: contained, tired, bright].
```

Ejemplo: `Voice: a man in his fifties, low pitch, measured pace, slightly husky, Castilian Spanish from Madrid, contained energy that never gets loud.`

Con guía de voz (`personaje-consistente`, método 1), la voz la fija la guía y aquí solo se pone el idioma y la entrega de cada línea.

## Bloque de actuación en un tramo

Orden recomendado dentro de `Performance:`:

1. El desencadenante (lo que ocurre o se dice).
2. La reacción del que habla o actúa: 2 a 4 señales.
3. La acción del que escucha.
4. El estado emocional observable al final del tramo (por señales, no por etiqueta).

## Lo que no se escribe

- Etiquetas de emoción sin señales ("emotional", "intense", "heartbroken").
- **Subtexto citado.** Una mirada "que dice ¿tú también?" o un gesto "como diciendo no" acaba hablado: el modelo pone esas palabras en la boca. El subtexto se escribe como conducta (`she holds his gaze a beat too long and does not answer`), nunca con palabras entre comillas ni entre llaves.
- Verbos con dos lecturas físicas sin aclarar cuál (`she breaks` puede ser llorar o romper algo): se escribe el gesto.
- Indicaciones de interpretación teatrales ("overacts", "dramatically").
- Lágrimas que caen a demanda en un tiempo exacto: se escribe "sus ojos se humedecen" y, si se pide llorar, una sola lágrima por un lado, sin más.
- Gritos sin causa ni crescendo: el volumen sube a lo largo del tramo, no aparece de golpe.
