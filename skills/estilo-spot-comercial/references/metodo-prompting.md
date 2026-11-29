# Método de prompting

Es el corazón de la skill. Se aplica siempre, con proyecto o sin él.

## Los siete pasos

1. **Mirar antes de escribir.** Cada referencia se abre y se anota qué se ve de verdad: encuadre, óptica, luz, color, qué lado de la cara, qué manos, qué no aparece. Lo que no está en la imagen lo inventará el modelo.
2. **Decidir la intención del plano.** Una frase: qué tiene que ver o sentir el espectador y en cuántos segundos.
3. **Elegir la cámara.** Una ficha de `catalogo-planos.md`, ofrecida en castellano llano si el usuario no la ha pedido (`direccion-visual.md`).
4. **Elegir modelo y modo.** Texto, primer frame o referencias, según qué importe más: arrancar exacto (primer frame) o mantener la identidad (referencias).
5. **Escribir** con la estructura de abajo.
6. **Auditar** antes de entregar: pasada de contradicciones, comprobador y `refinar-prompt`.
7. **Mirar el resultado** y corregir lo mínimo.

## Qué lleva un prompt de vídeo

En este orden. En Seedance con la sintaxis de `references/sintaxis-seedance.md` (y reglas de producto de `references/producto-y-materiales.md`); en otros modelos, el mismo contenido en su formato.

| Bloque | Qué fija | Error típico que evita |
|---|---|---|
| Objetivo | Duración, una toma o cortes, quién hace qué, desde dónde se graba, primer frame | Que el modelo decida la estructura |
| Crítico | Hasta cuatro candados: los fallos más probables de esta escena | Repartir la atención entre veinte reglas |
| Personajes | Qué se toma de cada referencia y qué no | Fondos de estudio, rejillas o caras ajenas coladas |
| Producto | Forma, color, material, logotipo, cantidad | Redibujos y duplicados |
| Escena | Mapa desde la cámara: primer término, medio, fondo, lados y distancias | Geografía que cambia |
| Estética y luz | Evidencias visibles, una luz con dirección | Adjetivos vacíos |
| Cámara | Óptica, altura, distancia, soporte, movimiento y llegada | Zoom por travelling, deriva de óptica |
| Tramos | Estado inicial, un evento, actuación, cámara, sonido, estado final | Acciones comprimidas u omitidas |
| Consistencia | Reglas de toda la pieza, una vez | Cambios de identidad |
| Sonido | Qué suena y qué no | Voz o música inventadas |

## Reglas de redacción

- **Primero lo que se quiere, después el "no".** "El encuadre no cambia: de cintura a suelas. Sin zoom ni apertura."
- **Evidencia, no adjetivo.** No "dinámico": qué se mueve, hacia dónde, a qué velocidad y cómo acaba.
- **Cifras que el modelo entiende.** Velocidad en km/h y pasos por segundo; movimientos con distancia o grados; duración de cada cruce.
- **Un evento principal por tramo**, y el final de un tramo es el inicio del siguiente.
- **La mirada siempre tiene destino.** Y si no puede mirar a cámara, se dice por dónde pasa.
- **Las manos tienen dueño.** Qué mano, qué sostiene, si cambia o no.
- **Geometría comprobada.** Antes de entregar, imaginar la escena desde la cámara: con esta distancia y esta óptica, ¿cabe lo que pido ver?
- **Referencias con rol y exclusión**, en el mismo orden en que se suben.
- **El prompt en inglés**; el diálogo en el idioma que se pida.
- **Nada de nombres propios de estilo** (directores, películas, marcas ajenas): se describe lo que se ve.

## Movimiento compuesto

Cada capa extra baja la probabilidad de que salga todo. Orden de prioridad: acción del sujeto, un movimiento de cámara, textura de mano, interrupciones. Si hay que pedir tres movimientos a la vez, se parte en dos planos.

## Prompts de imagen

| Para qué | Cómo |
|---|---|
| Descubrir una estética | Solo texto: óptica, distancia, qué cruza, luz, textura. Adjuntar imágenes generadas suele arrastrar su aspecto digital |
| Unificar una serie | Primero la imagen ancla (producto, lugar, luz). Después, edición con referencias: "Keep Image 1 exactly... change only..." y un rol por imagen |
| Vestir o cambiar a un personaje | Imagen base más hojas de cara y de outfit; se enumera qué cambia y qué se conserva |
| Retratos realistas | Describir piel, luz y actitud; decir qué hay, no qué no debe haber |
| Carteles y texto | Líneas exactas, una por una, y revisar la ortografía |

**Bloques fijos.** Para una serie se escriben una vez, en inglés, los bloques de estética, entorno, producto y persona, y se copian literal en todos los prompts.

## Pasada de contradicciones

Antes del comprobador, buscar parejas que no pueden cumplirse a la vez:

- Escala fija y cuerpo entero al final de un ascenso.
- "Claramente visible" y "de pocos milímetros".
- Primer frame y una acción que ese frame no permite (un auricular que no se ve, una oreja oculta).
- Un giro hacia un lado y una imagen final con el entorno en el lado contrario.
- Absolutos ("nunca", "solo", "exactamente") que otra frase incumple.

## Formato de entrega

1. El prompt completo en un bloque (o en un archivo, si hay proyecto).
2. Modelo, modo, ratio y duración.
3. Referencias en orden de subida.
4. Qué se decidió por el usuario.
5. Riesgo principal y qué cambiar si falla.
6. Qué comprobaciones se han hecho y cuáles no.
