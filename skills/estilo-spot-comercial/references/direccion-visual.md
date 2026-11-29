# Dirección visual: elegir estilo, luz, color y cámara

Se decide una vez por anuncio, antes de la escaleta, y se apunta en `brief/brief.md`.

## 1. Familia de dirección

Se elige una familia principal. Se puede tomar de una segunda solo la técnica (luz o textura), nunca dos formas de mover la cámara.

| Familia | Se siente | Cámara habitual (fichas) | Luz y textura | Para |
|---|---|---|---|---|
| Observación editorial | Alguien mira desde lejos | 04, 05, 14, 15 | Natural, grano fino, tele | Moda urbana, accesorios |
| Verano pausado | Deseo, calma, memoria | 02, 09, 15, 21 | Sol bajo, halo suave | Bolsos, fragancia, moda |
| Intimidad silenciosa | Cerca, piel, quietud | 15, 16, 01 | Difusa y clara | Belleza, cuidado de la piel |
| Naturaleza pictórica | Aire, escala | 11, 06, 21 | Contraluz, exterior | Outdoor, moda natural |
| Control frío | Precisión, tensión | 02, 17, 12, 22 | Contraste alto, azules | Tecnología, motor, noche |
| Simetría gráfica | Juego, ingenio | 18, 22, travelling recto | Plana y de color | Streetwear pop, humor |
| Documento amateur | Real, sin producir | 05, 15, 13 | La que haya | Anuncios con aire de calle |

Si el usuario cita un director o una película, se traduce a conducta observable (cámara, luz, color, ritmo). **En el prompt no se escriben nombres de directores, películas ni marcas ajenas**: se describe lo que se ve.

## 2. Luz

Una sola para todo el anuncio.

| Luz | Cómo se escribe | Efecto |
|---|---|---|
| Sol bajo (hora dorada) | Dirección lateral rasante, cálida, sombras largas | Deseo, calidez |
| Mediodía | Cenital neutra, sombras cortas, blancos limpios | Energía urbana |
| Cielo cubierto | Difusa desde arriba, sombras suaves | Moda editorial, fidelidad de color |
| Estudio difuso | Fuente grande y suave, fondo limpio | Belleza, producto |
| Hora azul | Cielo frío y prácticos cálidos como principal | Noche, misterio |

## 3. Color

Una familia por anuncio, con el color del producto como protagonista.

| Familia | Tonos | Va con |
|---|---|---|
| Tierra y crema | Hueso, crema, coñac, chocolate | Moda y bolsos |
| Hueso y negro | Blanco, gris, carbón | Streetwear, tecnología |
| Rubor y melocotón | Marfil, melocotón, terracota | Belleza |
| Verde y oliva | Arena, salvia, oliva | Exterior, natural |
| Ácido | Magenta, cian, amarillo sobre negro | Público joven, noche |
| De marca | Los colores reales del brief | Cuando la marca ya los tiene |

## 4. Elegir la cámara de cada plano

No se pregunta "¿qué movimiento quieres?". Se pregunta qué tiene que sentir o ver el espectador y se ofrecen opciones del catálogo.

| Intención del plano | Primera opción | Alternativa | Tamaño y ángulo |
|---|---|---|---|
| Detener | 01 o 13 | 03 | Muy cerrado, o calle con algo que cruza |
| Presentar a alguien | 08 | 04 | De abajo arriba, o lateral lejano |
| Enseñar el producto puesto | 05 | 12 | Cuerpo entero a la altura del pecho |
| Enseñar un detalle | 01 | 16 | Primer plano de detalle |
| Emoción | 15 | 02 | Primer plano a la altura de los ojos |
| Subir energía | 07 | 14 | Medio, en movimiento |
| Dar contexto | 11 | 10 | General |
| Imponer | 17 | 12 | Contrapicado |
| Cerrar | 22 | 21 | Quieto, con aire para el texto |

**Cómo presentarlo al usuario**, por cada plano, en castellano llano y con una recomendación:

```text
Plano 2 · Presentar a la modelo (4 s)
A (recomendada) · Sube desde los zapatos hasta la cara (ficha 08). Crea expectativa.
B · Va de lado con ella, desde lejos (ficha 04). Parece que le graban sin saberlo.
C · Retrocede delante de ella con la cámara en mano (ficha 05). Más energía.
```

Con herramienta de preguntas, se usa; sin ella, letras. Si el usuario dice "decide tú", se elige la recomendada y se explica en una frase.

## 5. Candados de coherencia

- **Producto:** forma, color, etiqueta y tamaño por referencia.
- **Vestuario y personaje:** cada prenda con color, material, corte y detalle propio. Una sola frase de candado en `[Maintain Consistency]`, no repetida por todo el prompt.
- **Entorno y luz:** el mismo bloque literal en los planos que comparten lugar.
- **Imagen ancla:** antes de generar la serie, una imagen que fije producto, entorno y luz; las demás la adjuntan como referencia solo de eso.
