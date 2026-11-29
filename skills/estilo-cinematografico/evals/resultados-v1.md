# Resultados de las pruebas · versión 1.0.0

Pruebas de **escritura**, no de generación: se mide si el prompt que sale de la skill está bien escrito para Seedance 2.5, no cómo se ve el vídeo. Ningún prompt de estas pruebas se ha generado en AILAB. Las hipótesis que solo se confirman generando están en `references/registro-de-fallos.md` con estado `[?]`.

## Cómo se hizo

1. **Ronda 1.** Nueve subagentes con un modelo pequeño y rápido (Haiku 5.5) usaron la skill, sin ayuda, con nueve encargos reales (B1 a B9). Cubren los modos Crear, Rápido, Convertir, Extender y Reparar, un personaje de `personaje-consistente`, producto, moda, acción y un "decide tú" con diálogo sin guion. Tres de esos encargos se hicieron también con shotcaller-v2 (S1 a S3), para comparar.
2. **Revisión experta.** Un revisor independiente juzgó los doce prompts por cómo generarían, contra la guía de Seedance 2.5, y propuso cambios a la skill.
3. **Correcciones.** Se aplicaron los ocho cambios propuestos y varios ajustes menores.
4. **Ronda 2.** Los cuatro encargos con peor nota o con la entrega mal resuelta (B2, B4, B8 y B9) se repitieron con la skill corregida.

## Ronda 1

### Comprobador

Los nueve prompts B pasan `comprobar_prompt.py` con 0 errores y 0 avisos (entre 1.204 y 1.536 palabras). Los tres de shotcaller-v2, pasados por el mismo comprobador, dan:

| Prueba | Palabras | Errores | Avisos | Lo más repetido |
|---|---:|---:|---:|---|
| S1 (bar) | 2.020 | 50 | 10 | Marcas fuera de la rejilla de medio segundo, handles en minúscula, diálogo entre comillas, fps dentro del prompt |
| S2 (bici) | 1.916 | 5 | 17 | Marcas fuera de rejilla, `8K`, bloques de negativas |
| S3 (sérum) | 1.859 | 29 | 17 | Marcas fuera de rejilla, handles en minúscula, comillas |

Parte de los avisos vienen del formato de la casa (secciones entre corchetes), que shotcaller no usa. Los errores de rejilla, handles, comillas y fps son reglas de la guía de Seedance 2.5, no de la casa.

### Revisión experta

| Prueba | Nota | Fallo principal |
|---|---:|---|
| B1 Personaje en un bar | 7 | Correcta pero rígida; no avisa de que falta el vídeo de voz |
| B2 Repartidor y taxi | 3 | Geometría imposible: el taxi sale por detrás del ciclista |
| B3 Sérum para Reels | 5 | Cuentagotas cerrado; aplica en la mejilla que la cámara no ve |
| B4 Lookbook de abrigo | 5 | 29° a 2,5 m en vertical no enseña la espalda entera |
| B5 Extensión en un andén | 6 | Alcance de `@Video1` que debilita la unión; tren demasiado rápido |
| B6 Reparación en una cocina | 7 | Buen cambio mínimo, pero deja el móvil a mano |
| B7 Anuncio de perfume | 5 | Contraluz que "ilumina" la espalda; 18° a 2,5 m llamado "chest up" |
| B8 Pescador en el puerto | 3 | Dron que sube casi sin inclinarse: el pescador sale de cuadro |
| B9 "Decide tú" con diálogo | 6, entrega incorrecta | Quita el habla en vez de parar y pedir el texto |

Patrones que venían de la skill, no del modelo:

1. Nadie hacía las cuentas del espacio (distancias, velocidades, sentido de marcha, ángulo de cámara) y la pasada 2 no lo preguntaba.
2. Las distancias de los bloques ópticos no daban el tamaño de plano que decían. El bloque de 18° de la propia skill estaba mal.
3. La orientación del cuerpo no se traducía a lados de cuadro, manos y luz.
4. La luz se escribía sin comprobar si llegaba a la cara que ve la cámara.
5. La regla de parar sin guion no cubría la ejecución sin nadie que conteste.
6. Objetos con mecánica imposible (cuentagotas cerrado, móvil a mano).
7. Actuación rígida: señales en milímetros y oyentes sin tarea.
8. Segundo personaje y hojas sin blindar, archivos citados sin comprobar.

### Frente a shotcaller-v2

- **Formato de Seedance:** gana la skill en las tres comparativas. Shotcaller mete marcas fuera de rejilla, handles en minúscula, diálogo entre comillas o repetido, `8K` y `24fps`, y bloques de negativas largos.
- **Geometría:** gana shotcaller en la bici (S2). Usa cortes donde una sola posición de cámara no basta y su taxi sale por un sitio posible.
- **Gramática de spot:** gana shotcaller en el sérum (S3), con un inserto macro de la gota y un plano final de producto. La skill protege mejor la fidelidad del frasco.
- **Vida en la escena:** shotcaller da tarea física al personaje que escucha (S1).

Lo que shotcaller hacía mejor se ha incorporado con palabras propias: cuentas de espacio, corte cuando la geometría lo pide, tarea física por personaje y blindaje del segundo personaje.

## Correcciones aplicadas

| Cambio | Dónde |
|---|---|
| "Cuentas que tienen que cuadrar" (velocidad por distancia y tiempo, delante y detrás en la marcha, cámara que sube y no pierde al sujeto) | `accion-y-fisica.md`, pregunta 10 de la pasada 2, código F6 |
| Tabla de tamaño de plano por óptica, distancia y ratio; bloques ópticos corregidos; candado de campo de visión cuando la cámara se aleja a propósito | `optica-y-camara.md`, pregunta 5, código C8 |
| Orientación del cuerpo, lados de cuadro y manos en el lado visible | `accion-y-fisica.md`, código F7 |
| La luz se comprueba contra la cara que ve la cámara | `luz-y-atmosfera.md`, pregunta 7, código L7 |
| Parar sin texto hablado también sin nadie que conteste | `references/maestra.md` y `SKILL.md` |
| Mecánica de objetos y manos; cuentagotas | `accion-y-fisica.md`, `producto-y-marca.md`, `reparacion.md` |
| Señales sin milímetros en la cara; una tarea física por personaje | `actuacion.md` |
| Segundo personaje, hojas y archivos citados comprobados | `referencias-y-continuidad.md`, paso 0 de `references/maestra.md` |
| Densidad unificada (800 a 1.500 palabras de guía, aviso a partir de 2.000) | `espina.md`, comprobador, código X5, hipótesis H9 |
| Handle `@Video1` que el comprobador daba por mal escrito | `comprobar_prompt.py` |

## Ronda 2

| Prueba | Comprobador | Qué cambió | Lo que quedó |
|---|---|---|---|
| B9 | No aplica | Para, entrega la ficha y pide las frases exactas y quién dice cada una | Nada |
| B4 | 0 / 0 tras corregir 2 errores | Las distancias salen de la tabla de ópticas | Faltaba la fila de plano general en vertical: añadida |
| B2 | 0 / 0 | El derrape se atribuye a la bici y la geometría cierra | Unas 1.700 palabras, dentro del aviso |
| B8 | 0 / 0 tras corregir 1 error y 2 avisos | El candado fija el campo de visión; la inclinación (unos 48°) y el tamaño final (un 5 %) cuadran | Pasa de un operador a pie a un dron sin relevo; subida de unos 5,3 m/s |

Lo que B8 y B4 sacaron a la luz y se corrigió después de la ronda 2:

- Fila de plano general (3,5 m de alto de cuadro) en la tabla de ópticas, y una regla para calcular cuánto se ve desde lejos.
- Un solo soporte de cámara por toma continua, salvo relevo escrito, y techo de unos 5 m/s para las subidas (pregunta 6 de la pasada 2, H10).
- Qué no suma un evento: una frase dicha mientras la cámara se mueve, o un movimiento compuesto en una sola trayectoria (`espina.md`).

**Después de las pruebas**, el cuerpo de la skill pasó de `SKILL.md` a `references/maestra.md` sin cambiar su contenido, con el mismo patrón que `refinar-prompt`. La guía web de AILAB empaqueta el `SKILL.md` de cada skill con un tope de 131.072 bytes, y el `SKILL.md` completo lo superaba. Una prueba de humo con el mismo modelo pequeño comprobó que la entrada corta lleva a leer la maestra.

Las notas de la ronda 2 son una revisión propia, no del revisor experto de la ronda 1.

## Lo que estas pruebas no dicen

- Si los prompts generan bien. Eso solo se sabe generando, y las hipótesis H1 a H10 siguen abiertas.
- Cómo se comporta la skill con un modelo más grande. Se probó con uno pequeño a propósito, para que los fallos de la skill no los tapara el modelo.
- El comprobador no ve los fallos semánticos (geometría, óptica, luz, mecánica): los caza la pasada 2.

## Versión 1.1.0 · ideas de tres skills públicas

El 2026-11-26 se revisaron tres skills públicas de prompts de vídeo (todas con licencia MIT; se tomaron ideas, no texto). Ninguna aporta pruebas de generación visibles, así que lo que cambia reglas centrales entra como hipótesis (H11 a H16).

| Fuente | Qué se incorporó |
|---|---|
| Una skill de actuación facial | Curva de una emoción con residuo, tres mandos de intensidad (presión, amplitud, control), orden de los canales, la cara por zonas, combinaciones que se leen bien y choques, cámara al servicio de la cara, fallos faciales en `reparacion.md` (`actuacion.md`) |
| Una skill amplia de Higgsfield (sobre todo Seedance 2.0) | Acción que llena su tramo, resultado que aguanta en cuadro, manipulación en cinco pasos, manos con dueño y recuento, alturas y ancla de escala, caminar, set cerrado con referencia de lugar, silencio con trabajo tras una línea corta, boca en positivo, guía de voz acotada en tres partes, extensiones en cadena, color con dueño. Cinco comprobaciones nuevas en el comprobador |
| Un catálogo de vocabulario de cine | Horizonte, composición (aire, marco, masa en primer término, por encima del hombro, subjetivo), paralaje, delante o detrás de quien camina, subir frente a inclinar, sombras con color, clima y materiales frente a la luz |

Se descartó lo que choca con la guía de Seedance 2.5 o con las reglas de la casa: marcas de cámara y película, nombres de estudios y artistas, fps y ratio dentro del prompt, bloques de negativas, códigos de músculos y tiempos fuera de la rejilla.

### Comprobador

`prompt-fallos-nuevos.txt` da los 5 avisos esperados. Los prompts buenos de las rondas 1 y 2 siguen en 0 errores y 0 avisos tras corregir un falso positivo: el candado de deriva de la propia skill dice "never drifts into", y ahora se excluyen los movimientos negados. El bloque del look L5 decía "Premium", que el comprobador marca ahora como adjetivo de prestigio, y se quitó.

### Ronda 3 (tres encargos nuevos con el mismo modelo pequeño)

| Prueba | Comprobador | Lo que salió bien | Lo que destapó |
|---|---|---|---|
| C1 Primer plano de una mujer que lee una carta | 0 / 0 | Curva completa con residuo, canales en orden, sin etiquetas, mandos en la ficha | Primer plano de cara a 18° con las manos sacando la carta sobre la mesa: fuera de cuadro. Añadido a la pregunta 5 de la pasada 2 y a `actuacion.md` |
| C2 Tarro de crema para Reels | 0 / 0 tras corregir 5 errores | Cadena de la tapa y de la crema, pico que aguanta, dos manos con dueño, materiales de la tabla | Tarro de 6 cm en un cuadro de unos 58 cm de alto (un 10 %). Añadido el cálculo del tamaño del producto en cuadro a `producto-y-marca.md` |
| C3 Plano y contraplano en un bar | 0 / 0 | Hombro, lado y tamaño declarados, eje respetado, pausa con trabajo y bocas en positivo | Detalles que debía cazar la pasada 2: un hielo que suena sin estar en `[Props]` y luz frontal con la cámara "en el lado de sombra" |

Las notas de la ronda 3 son una revisión propia.
