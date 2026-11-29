# Replicar el lenguaje de un vídeo de referencia

El usuario trae un vídeo (un anuncio, una escena, un clip viral) y quiere "algo así" con sus personajes o su producto. Se hace **ingeniería inversa del lenguaje**: estructura, ritmo, cámara, óptica, luz y sonido. **Nunca se copia la identidad**: ni las personas, ni la marca, ni los logos, ni los personajes con derechos.

## 1. Desglosar

Con terminal:

```bash
ffprobe -v error -show_entries format=duration -of csv=p=0 referencia.mp4
ffmpeg -i referencia.mp4 -vf "select='gt(scene,0.1)',showinfo" -f null - 2>&1 | grep pts_time
```

El primero da la duración; el segundo, los tiempos de los cortes. Para mirar cada plano, extraer un frame de su mitad. Para la descripción detallada (cámara, luz, sonido), `vervideo` en modo completo.

Sin terminal ni `vervideo`, se pide al usuario que describa los planos o pase capturas. Si la referencia llega descrita y no adjunta, es modo Replicar igual: la tabla se hace con la descripción y no hay `@Video` para ella.

## 2. Tabla de planos

Una fila por plano, en el idioma del usuario:

| # | Tiempo | Tamaño | Óptica aparente | Cámara | Qué pasa | Luz | Sonido | Corte de salida |
|---|---|---|---|---|---|---|---|---|
| 1 | 0,00-1,80 | Detalle | Tele (18°) | Fija | La mano gira el tapón | Lateral dura, cálida | Clic del tapón | Duro, en el clic |
| 2 | 1,80-4,20 | Plano medio | Normal (47°) | Empuje lento 40 cm | ... | ... | ... | ... |

Se apunta también lo que define el estilo: paleta y su fuente, densidad del aire, registro de cámara, cadencia del movimiento, ritmo de montaje (planos largos o cortos) y si hay música y cómo se corta con ella.

## 3. Separar lenguaje de identidad

| Se toma | No se toma |
|---|---|
| Número y orden de planos, ritmo, duración relativa | Las personas, sus caras y voces |
| Tamaños de plano, ópticas, alturas, movimientos | La marca, el logo, el producto ajeno |
| Diseño de luz (dirección, calidad, paleta con fuentes) | Personajes, mascotas o diseños con derechos |
| Tipo de acción (servir, girar, caminar) | Textos, eslóganes y rótulos |
| Diseño sonoro por categorías | La música concreta |

Las personas y el producto los pone el usuario con sus referencias. Si no hay, se describen en texto nuevo.

## 4. Reajustar el tiempo

- La duración del nuevo vídeo es un entero de 4 a 30 s, **redondeando hacia arriba**: si la referencia dura 10,63 s o 9,40 s, se usan 11 s o 10 s, y los planos se reparten sobre la rejilla de medio segundo moviendo cada corte al medio segundo más cercano (1,60 pasa a 1,50; 4,10 a 4,00).
- Los planos de menos de 1,00 s se fusionan con el siguiente o se convierten en un momento con marca de tiempo dentro de un tramo.
- Si la referencia dura más de 30 s, se divide en varios prompts por bloques narrativos.
- Con cortes: tramos `[Shot N]`. Si la referencia es un plano secuencia: tramos `[Stage N]`.

## Cuando la referencia choca con lo del usuario

Manda siempre lo del usuario: su producto, su modelo, sus decisiones. Si la referencia tiene un tapón dorado y el producto del usuario uno negro, es negro. Si la referencia lleva música y el usuario no la quiere, no hay música. Se apunta en `Supuestos` en una línea.

## 5. Escribir

Con el flujo normal de la skill (ficha de rodaje, comprobación previa, prompt). La tabla de planos se enseña en la comprobación previa para que el usuario confirme qué se toma.

Entregable de este modo: la tabla de planos (breve), el prompt y la línea de parámetros. En `Supuestos`, lo que se cambió respecto a la referencia (planos fusionados, duración redondeada).

## Límites

- Un plano de menos de medio segundo o un montaje muy rápido no se reproduce fiel en una generación: se avisa.
- Los efectos de posproducción de la referencia (rótulos, transiciones gráficas, etalonaje extremo) no se generan: se apuntan como trabajo de montaje.
- No se reproduce plano a plano un anuncio o una escena identificable con otra marca o con otros personajes: se toma el lenguaje y se hace una pieza propia.
