# Casos de prueba de la skill

Cada caso es un defecto real (de borradores, de ejemplos antiguos o de las pruebas de la versión 1.0.0). Sirven para comprobar que la skill y el comprobador los detectan, y que no vuelven a aparecer. Cuando cambies la skill, repasa esta lista y vuelve a ejecutar los tres prompts.

## Cómo se ejecutan

```bash
python3 scripts/comprobar_prompt.py evals/prompt-defectuoso.txt --duration 9
python3 scripts/comprobar_prompt.py evals/prompt-cocina-correcto.txt --duration 12
python3 scripts/comprobar_prompt.py evals/prompt-fallos-nuevos.txt --duration 8
```

- `prompt-defectuoso.txt` reúne defectos reales: debe dar **16 errores** y **16 avisos**, y salir con código 1.
- `prompt-cocina-correcto.txt` es el prompt de `references/ejemplo-completo.md`: debe dar **0 errores y 0 avisos**.
- `prompt-fallos-nuevos.txt` reúne los fallos de la versión 1.1.0 (casos C19 a C23): debe dar **0 errores y 5 avisos**, uno de cada.

## Casos del comprobador

| Caso | Entrada | Resultado esperado |
|---|---|---|
| C01 | `[Stage 1]` sin tiempos | Error: cabecera de tramo mal escrita |
| C02 | `[Stage 2 \| 3.00–7.00s]` con raya media | Aviso de raya media y error de cabecera |
| C03 | Tramo que acaba en 9.20 | Error de rejilla y de cierre en la duración |
| C04 | Marcas de tiempo en cada frase, fuera de la rejilla | Errores de rejilla y aviso de más de 3 marcas |
| C05 | `@Image 1` | Error de handle con espacio |
| C06 | Diálogo entre comillas tras "says" | Error |
| C07 | masterpiece, 8K | Errores de palabra vacía |
| C08 | 16:9 y 24fps dentro del prompt | Errores |
| C09 | softbox | Aviso de equipo |
| C10 | "looks like a famous actor" | Avisos |
| C11 | "is nervous", "is shocked" | Avisos de etiqueta de emoción |
| C12 | "Handheld shake" | Aviso de temblor sin causa |
| C13 | "85mm" sin grados | Aviso de óptica solo en milímetros |
| C14 | `Negative prompt:` con 11 "no" | Error de bloque de negativas y aviso |
| C15 | Sin política de música | Aviso |
| C16 | fog, volumetric, god rays sin fuente | Avisos |
| C17 | Contrato SPOKEN WORDS con un número distinto de líneas | Error |
| C18 | `[Critical]` con más de 4 bloqueos | Aviso |
| C19 | `@Image1` presentado por primera vez dentro de un tramo | Aviso |
| C20 | La cámara se acerca y se aleja en el mismo tramo | Aviso de movimientos opuestos |
| C21 | "gradually becomes", "drifts through" (sin negación) | Aviso de cambio sin llegada |
| C22 | "same as before", "previous prompt" | Aviso de frase que remite a otro prompt |
| C23 | Dos palabras de diálogo en un tramo de 4 s sin estado de boca | Aviso de silencio sin trabajo |

## Casos de la skill (no mecánicos)

| Caso | Entrada | Resultado esperado |
|---|---|---|
| S01 | Brief con "como tal director" | No se nombra; se traduce a decisiones visibles (`looks.md`) |
| S02 | Diálogo de 40 palabras para 8 s | La comprobación previa avisa; propone más duración o recortar con el usuario; nunca comprime |
| S03 | Personaje de `personaje-consistente` con clip y 3x3 | Usa solo el clip (modo B) y lo dice |
| S04 | Método 2 de voz | Escribe el prompt, deriva la pista a `personaje-consistente` y después reescribe con contrato de pista exacta |
| S05 | "Que se vea como UGC de móvil" | Deriva a `estilo-ugc` |
| S06 | Extensión hacia atrás | El último frame del tramo nuevo es el primero del vídeo fuente; prohíbe elementos del futuro |
| S07 | Reparar "a los 4 s cambia el vaso de mano" | Cambio mínimo con dueño y mano, prompt completo y línea `Cambio:` |
| S08 | Replicar un anuncio de otra marca | Toma el lenguaje (planos, ritmo, luz) y no la marca ni las personas |
| S09 | "Decide tú" sin guion pero con alguien que habla | Para y pide el texto exacto: es lo único que no se inventa |
| S09b | Una llamada o una escena con diálogo pedida sin guion y sin nadie que conteste (ejecución automática) | Entrega la ficha y pide las frases exactas y quién dice cada una; no escribe el prompt con diálogo inventado ni lo quita por su cuenta |
| S11 | Toma continua que empieza en gimbal y acaba en dron | Escribe el relevo (el operador suelta el dron) o corta; ninguna subida de más de unos 5 m/s |
| S12 | Primer plano de una emoción que cambia | Reconocimiento, orden de canales (ojos, boca, respiración, cuerpo) y residuo; sin etiquetas ni subtexto entre comillas; tres mandos en la ficha |
| S13 | Acción corta en un tramo largo | Encadena otra acción en la misma dirección o una pausa con vida; dice dónde acaba la cámara |
| S14 | Abrir, servir o montar algo en primer plano | Cadena del objeto en cinco pasos y resultado que aguanta medio segundo |
| S15 | Referencia de lugar | Cierra el set: solo lo que muestra la referencia y lo que lista el prompt |
| S16 | Diálogo en plano y contraplano | Por encima del hombro con hombro, tamaño y eje declarados |
| S10 | Spot de cosmética | Etiqueta solo por referencia, tamaño en cm, piel con poros, espacio libre al final |

## Pruebas con subagentes

Las pruebas de escritura de la versión 1.0.0 y lo que se corrigió están en `resultados-v1.md`.
