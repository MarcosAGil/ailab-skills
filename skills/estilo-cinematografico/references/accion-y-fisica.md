# Acción y física

## Tramos

- **Un evento principal por tramo.** Si un tramo tiene "y entonces" dos veces, son dos tramos.
- Cada tramo empieza en el estado final del anterior y acaba en un estado observable: dónde está cada persona, cómo están sus manos, dónde está cada objeto.
- Duración mínima de un tramo: 1,00 s. Una acción física sencilla (coger un vaso, girarse) necesita entre 1,5 y 2,5 s; un cruce de habitación, de 3 a 4 s.
- **Acción ya en marcha:** el primer tramo empieza con el movimiento empezado, no con la gente esperando a que empiece.
- **La acción llena su tramo.** Si una acción termina antes de que acabe el tramo, el modelo tiende a gastar el tiempo que sobra deshaciéndola: quien avanza vuelve atrás, la mano que alcanza se retira, la cámara que llega regresa. Se encadena una segunda acción en la misma dirección (llega a la mesa, apoya la mano, se sienta), o se escribe una pausa con vida (respira, mira, ajusta algo) y dónde se queda la cámara. Ningún tramo deja segundos sin decir qué pasa.
- **El resultado se ve.** El estado final de una acción importante (la caja abierta, el vaso lleno) aguanta en cuadro al menos medio segundo antes de un corte o de la siguiente acción. Si no, el modelo se lo salta o lo pone ya hecho al empezar el plano siguiente.

## Las cuatro capas de movimiento

En cada tramo, algo se mueve en cada capa (aunque sea poco):

1. **Sujeto:** la acción principal.
2. **Secundario:** lo que el cuerpo arrastra: pelo, ropa, la correa del bolso, el colgante.
3. **Entorno:** lo que vive al fondo: una cortina, el vapor de la taza, tráfico lejano.
4. **Cámara:** su registro y su movimiento, o su quietud declarada.

Una capa sin nada declarado tiende a congelarse o a moverse al azar.

## Mecanismo

La acción se escribe con su mecánica, como la explicaría un coordinador de especialistas:

- **Pivote:** qué articulación mueve (`she turns from the hips, then the shoulders follow`).
- **Dirección:** hacia dónde, con lado de cuadro (`toward screen-right`).
- **Mano:** cuál, y en qué lado del cuadro queda (`his right hand, which is on the screen-left side because he faces the camera`).
- **Trayectoria de contacto:** cómo llega la mano al objeto y qué toca primero (`fingertips meet the rim first, then the palm wraps the glass`).
- **Estado final medido:** dónde acaba (`the glass ends 10 cm from the table edge, still half full`).

### Orientación del cuerpo y lados

| Mira hacia | La cámara ve | Su mano derecha queda | Para alcanzar algo a screen-right usa |
|---|---|---|---|
| La cámara | Toda la cara | A screen-left | Su mano izquierda |
| De espaldas | Nuca y espalda | A screen-right | Su mano derecha |
| Screen-right (perfil) | Su lado derecho | Hacia la cámara | Cualquiera, por delante |
| Screen-left (perfil) | Su lado izquierdo | Hacia el fondo | Cualquiera, por delante |

- Un gesto en el lado que la cámara no ve (la mejilla del fondo, la mano del fondo) no se escribe: se cambia de lado o de orientación.
- Para tocar algo o a alguien se usa la mano de ese lado, salvo que cruzar el cuerpo sea la intención.
- Con una cámara que orbita, se desplaza mucho o sube, screen-left y screen-right solo valen para el primer frame y el final del movimiento. Lo demás se ancla al lugar: el lado del mar, la puerta, la barra.

### Objetos y manos

- Nada se mueve sin una fuerza: un objeto que gira lo gira una mano o una base giratoria declarada en `[Props]`; un objeto que cae tiene quien lo suelta.
- Una operación de dos manos se escribe con las dos, en orden, y con lo que hace cada una (`she holds the bottle in her left hand and unscrews the cap with her right`).
- En un detalle, la mano que sostiene el objeto está en cuadro o se dice que está fuera de cuadro y en qué lado.
- **Manipular un objeto es una cadena, no un verbo.** "Abre la caja" da manos que actúan sobre una caja que no cambia. Se escribe en cinco pasos: cómo está el objeto, qué lo sujeta, dónde se aplica la fuerza, cómo responde el material y cómo queda (`the lid is shut; her left hand holds the box flat on the table; her right thumb pushes up under the front edge; the cardboard flexes and the lid swings back on its hinge; it rests open at about 100 degrees`).
- **Manos con dueño y recuento.** Con dos o más personas, o con una persona que manipula algo en primer plano, se dice cuántas manos hay en cuadro y de quién es cada una, por la manga si hace falta (`two hands in frame, both his, the left in the grey sleeve`). En grupos se fija el orden de izquierda a derecha y como mucho dos personas usan las manos en el mismo tramo; si no, aparecen manos sin cuerpo.

## Cuentas que tienen que cuadrar

Antes de entregar, se comprueban con números:

1. **Distancia = velocidad x tiempo** en cada tramo. 25 km/h son 7 m/s; si en un tramo de 3 s alguien recorre 4 m, va a 5 km/h y se escribe eso. Un vehículo que cruza un cuadro de 8 m de ancho a 10 km/h tarda unos 3 s.
2. **"Delante" de alguien es su dirección de marcha.** Un cruce, un obstáculo o un objeto que aparece delante está entre el sujeto y su destino en el mapa de `[Scene]`, con su distancia.
3. **Nadie invierte su sentido de marcha** en una toma fija sin girar en cuadro. Si viene hacia cámara y debe acabar alejándose, o la cámara gira con él cuando la pasa, o hay corte duro.
4. **Cámara que sube o se aleja:** el sujeto sigue en cuadro solo si la inclinación de la cámara cubre el ángulo hasta él (arctan de la altura entre la distancia horizontal). A 40 m de altura y 1,5 m de distancia está casi en vertical bajo la cámara: o la cámara retrocede mientras sube, o termina cenital.
5. **Prueba de una posición:** si el evento obliga a ver dos lados opuestos, o un detalle y un general, son dos planos con corte duro.

## Cadena física

Todo contacto tiene consecuencias en este orden: **masa, contacto, deformación, rebote, inercia secundaria, sombra de contacto.**

Ejemplo: `The 2 kg bag lands on the wooden table: the leather flattens at the base, the table jumps a few millimetres, the keys inside rattle, the strap keeps swinging for half a second, and the bag's contact shadow sits tight under it.`

- Nada flota: los objetos apoyados tienen sombra de contacto.
- Nada patina: los pies se plantan y el peso se transfiere.
- Los líquidos tienen peso y tensión superficial: se desbordan, gotean, salpican en una dirección.
- La tela pesa: la lana cae, la seda resbala, el vaquero se arruga en pliegues gruesos.

## Peso y escala

Medidas reales en lugar de adjetivos:

- Alturas y distancias en metros (`the wall is 2.4 m high; she stands 1.2 m from it`).
- Pesos en kg (`a 20 kg crate; he bends his knees to lift it`).
- Velocidades en km/h (`the car passes at about 50 km/h`).
- Tamaños de objetos en cm (`a 25 cm ceramic vase`).

La escala se lee por comparación: un objeto grande junto a una persona, una persona junto a un edificio.

- **Alturas de cada persona** en cm cuando hay más de una (`Mara is 165 cm, Iker 188 cm`). Sin ellas, el modelo tiende a igualarlas.
- **Ancla de escala en planos generales:** algo de tamaño conocido junto a la persona (una puerta de 2 m, un coche, una farola). Sin ancla, la persona tiende a encoger frente al paisaje.

## Filtro de resolución

**Lo que no se puede ver a esa distancia no se escribe.** A 6 m con 47°, nadie ve el temblor de un párpado ni la marca de un anillo. Describir detalles imposibles para el encuadre confunde al modelo (que puede acercar la cámara para mostrarlos).

| Encuadre | Se puede escribir | No se escribe |
|---|---|---|
| Plano general | Postura, dirección del cuerpo, ritmo de paso, ropa por color y forma | Microexpresiones, texto pequeño, joyas |
| Plano medio | Gestos de manos, expresión general, mirada | Poros, pestañas, texto de etiquetas pequeñas |
| Primer plano | Ojos, boca, piel, respiración, microgestos | Lo que pasa por debajo del pecho |
| Detalle | Textura, gotas, fibras, texto impreso | El rostro |

## Manos y cara

- **Las manos terminan antes de que cambie la cara:** si alguien deja un objeto y luego reacciona, primero se completa el gesto de las manos y después cambia la expresión. Dos cambios a la vez se mezclan.
- Las manos que no actúan tienen un sitio declarado (en el bolsillo, sobre la mesa, sujetando el codo contrario).
- Cuenta de dedos y manos: `five fingers on each hand`, solo si las manos están en primer plano.

## Cámara lenta y rampas de velocidad

Solo con desencadenante físico. Arquitectura:

```text
[Stage 2 | 3.00-5.50s]
Continue from the previous stage: the glass is already falling from her hand.
Primary event: at the exact instant the glass hits the tiled floor, playback drops to heavy slow motion. The glass bursts into large curved shards and a crown of water rises about 20 cm, each droplet catching the window light. The camera keeps its slow push-in without a cut or reset. At 5.00s playback returns to real time; the shards slide to a stop and the water spreads in a thin sheet toward screen-left.
Sound: <the crack of the glass stretched and lowered in pitch>, then <the shards skittering across the tiles> in real time.
End state: shards scattered across 1 m of floor, her right hand still open at waist height.
```

Reglas:

1. El tramo empieza con la acción en marcha.
2. Se nombra el instante exacto del cambio (contacto, rotura, salto, impacto).
3. Se describe lo que se vuelve visible al ralentizar: deformación, gotas, partículas, tela, polvo.
4. La cámara mantiene su trayectoria y su lado durante el cambio.
5. Se declara la vuelta a la velocidad real.
6. **Nada se reinicia** al volver: lo roto sigue roto, las manos vacías siguen vacías.
7. El sonido acompaña el cambio (se alarga, baja de tono, silencio suspendido).
8. Varios picos de cámara lenta: cada uno con su desencadenante y su función. Nunca toda la pieza a cámara lenta uniforme.

En cámara lenta, cada personaje y objeto fija mano, dirección de la fuerza, punto de contacto, estado antes, rotura y estado después. Sin duplicados, miembros de más ni reapariciones.

## Peleas y golpes

- Cada golpe: quién, con qué mano, hacia dónde, dónde impacta, qué cede y cómo reacciona el cuerpo que lo recibe (la cabeza gira en la dirección del golpe, el peso se va hacia atrás un paso).
- Una acción de combate por tramo de 1 a 2 s como mínimo. Tres golpes seguidos en 1 s se convierten en una masa de brazos.
- Las armas tienen dueño y mano en todo momento. Si caen, se dice dónde.

## Caminar

- El paso es un ciclo: apoya el talón, el peso pasa al pie de delante, las piernas se alternan y siempre hay un pie en el suelo. En cámara lenta o en primer plano de pies, se escribe así.
- Velocidad en km/h o en pasos (`a slow walk, about 3 km/h`, `long unhurried strides`). Dos personas que caminan juntas llevan su ritmo cada una y quién va un paso por delante.
- Si dos planos o dos prompts tienen que ir a la misma velocidad, se escribe el mismo valor en los dos, no "igual que antes".

## Vehículos y desplazamientos

- Velocidad en km/h, dirección respecto al cuadro, distancia a cámara.
- La cámara que sigue a un vehículo es otro vehículo con su propia velocidad y posición (`the camera car runs alongside at the same speed, 4 m to the car's left`).
- Las ruedas giran en el sentido de la marcha; el polvo o el agua salen hacia atrás.
