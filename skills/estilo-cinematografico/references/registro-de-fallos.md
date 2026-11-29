# Registro de fallos e hipótesis

Registro vivo. Lo que aquí aparece **no está validado** hasta que una generación real lo confirme. Se actualiza tras cada prueba o reparación.

Niveles: **[?]** hipótesis sin probar, **[C]** confirmada con generaciones, **[X]** descartada.

## Hipótesis abiertas

| # | Hipótesis | Por qué importa | Cómo se prueba | Estado |
|---|---|---|---|---|
| H1 | Repetir cada línea de diálogo tres veces (en un bloque crítico, en el tramo y en el audio) reduce palabras inventadas | Otras skills lo hacen; esta usa una sola vez más el contrato SPOKEN WORDS | Mismo prompt de 2 hablantes y 4 líneas, A: una vez + contrato; B: tres veces. 3 generaciones de cada en Draft. Contar palabras inventadas o perdidas | [?] |
| H2 | El campo de visión en grados con bloque observable controla la óptica mejor que los milímetros | La skill escribe grados y deja los mm como opcionales | Mismo plano con 18°+bloque, con "135mm" solo y con los dos. Medir compresión del fondo y deriva | [?] |
| H3 | Describir la cadencia por su resultado ("fast hand movements smear slightly") da look de cine sin pedir fps | Seedance no admite fps en el prompt | Plano con movimiento rápido, con y sin la frase de cadencia | [?] |
| H4 | Los alias cortos vinculados a handle (Mara corresponds to @Image1) mantienen mejor la identidad que no nombrar | Con varios personajes, el nombre ayuda a repartir acciones | Escena de 2 personas, con alias y con "the woman / the man" | [?] |
| H5 | Las marcas de tiempo dentro del texto solo en 1 a 3 momentos dan mejor ritmo que en cada frase | La guía lo pide; algunos ejemplos antiguos ponían marca en cada beat | Escena de 12 s con 2 marcas frente a 8 marcas | [?] |
| H6 | La sección `[Critical]` al principio con hasta 4 bloqueos reduce los fallos que bloquea | El modelo pesa más el principio | Prompt con los bloqueos en `[Critical]` frente a solo en sus tramos | [?] |
| H7 | La óptica 84° a menos de 1 m deforma caras en primer plano | Riesgo conocido en rodaje real | Primer plano de cara a 84° frente a 29° | [?] |
| H8 | El dial favorecedor de piel mantiene poros si se dice explícitamente | Los anuncios de cosmética tienden a la piel de plástico | Spot con y sin `real pores remain visible` | [?] |
| H10 | Una subida o un desplazamiento de cámara de más de unos 5 m/s tiende a resolverse con un salto | Propuesta de la revisión experta de las pruebas; en la segunda ronda, B8 escribe una subida de 18,5 m en 3,5 s (unos 5,3 m/s) sin que nada lo frene | Subida de dron de 40 m en 4 s frente a 10 m en 4 s | [?] |
| H9 | Por encima de unas 2.000 palabras el modelo empieza a ignorar instrucciones | La skill recomienda 800 a 1.500 para 12 s y el comprobador avisa a partir de 2.000 | Mismo prompt de 12 s en versión de 1.200 y de 2.400 palabras (la larga con detalle redundante). Contar instrucciones cumplidas | [?] |
| H11 | Una línea corta en un tramo largo hace que el audio rellene el silencio con medio habla inventada o repita la línea | Otra skill pública lo describe con medición incompleta (solo transcripciones) | Una línea de 4 palabras en un tramo de 6 s, A: silencio sin trabajo; B: silencio con acción, sonido y boca cerrada declarada. Contar sílabas inventadas | [?] |
| H12 | Escribir el estado de la boca en positivo (`lips stay closed and still`) reduce que mueva los labios quien no habla, más que solo `says nothing` | La misma fuente lo propone sin medirlo | Diálogo de 2 personas con y sin la frase en positivo para quien escucha | [?] |
| H13 | Para que la sincronía de labios aguante hace falta un ritmo más bajo que el de la tabla (unas 16 a 20 palabras en 15 s, en inglés) | Afecta a toda escena con diálogo; la cifra es de otra skill, para Seedance 2.0 y sin datos de castellano | Mismo diálogo en castellano a 1,3 y a 2,5 palabras por segundo. Contar sílabas que no casan con los labios | [?] |
| H14 | Una acción que termina antes que su tramo se reproduce al revés para llenar el tiempo | Descrito en otra skill pública a partir de un corpus de producción ajeno | Tramo de 5 s con una acción de 2 s, A: sola; B: encadenada con otra en la misma dirección | [?] |
| H15 | El orden de canales (ojos, boca, respiración, cuerpo) y el residuo dan una actuación más creíble que las mismas señales sin orden | Base de la parte facial de `actuacion.md`, tomada de otra skill pública sin pruebas de generación | Primer plano de 6 s con la misma emoción, A: señales sin orden y sin residuo; B: con orden y residuo. Valoración a ciegas | [?] |
| H16 | Las extensiones en cadena acumulan deriva de cara y luz a partir de la segunda o la tercera | Decide cuándo cortar en vez de extender | Tres extensiones seguidas del mismo plano; comparar la cara con la referencia en cada una | [?] |

## Cómo apuntar una prueba

```text
### AAAA-MM-DD · [hipótesis o fallo]
- Prompt: [ruta del .txt]
- Modelo y modo: Seedance 2.5 [Draft / Standard] en AILAB
- Variantes: A ..., B ...
- Generaciones por variante: N
- Resultado: [lo observado, con segundos]
- Conclusión: [C] / [X] / sigue [?], y qué se cambia en la skill
```

Nunca se apunta un resultado que no se haya visto. Si una prueba no se pudo hacer, se dice.

## Registro de pruebas

(Vacío hasta la primera generación de prueba.)

## Pruebas de escritura con subagentes

Las pruebas de la versión 1.0.0 (escritura de prompts con modelos pequeños siguiendo la skill, sin generar vídeo) están en `evals/resultados-v1.md`. Detectan errores de escritura, no de generación.
