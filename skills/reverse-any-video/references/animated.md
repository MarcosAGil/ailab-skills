# Películas animadas o pintadas

En una animación pintada o 3D el personaje, el mundo y la cámara son una sola imagen: las capas no se separan. Decide plano a plano: construye lo que aguante el código y genera el resto.

Dilo antes de empezar, en el idioma de la persona. Por ejemplo:

> Este vídeo está pintado: reharé en código lo que pueda y el resto lo regeneraría con AILAB a partir de sus propios fotogramas, plano a plano. Lo de código sigue siendo editable; los planos generados son clips que puedes sustituir, no capas que puedas cambiar.

## Código o generado

- **Código:** texto y rótulos, logos, cierre, luces que van encima de la imagen (destellos, brillos, el anillo de un portal) y una cámara que se mueve sobre un mundo quieto: mide la cámara y rehaz el mundo en capas separadas desde placas limpias.
- **Generado:** un personaje actuando, una imagen que se transforma y detalle fino que fluye, que el código dibuja mal.
- **Mixto:** genera la actuación y pon el código encima.

## Receta de un plano generado

Como en `people.md`, un plano generado por plano original, con estos cambios:

1. **Lee los cortes a ojo.** Una luz repentina puede salir como corte; la misma imagen con otra luz es un plano.
2. **La placa es el primer fotograma** del plano sin texto ni logos.
3. **La guía es el plano entero**, sin los fotogramas mezclados de un fundido en los extremos, con el texto tapado.
4. **El prompt nombra el estilo** (técnica, trazo, color), qué se mueve y la cámara.
5. **Encuadra** comparando una forma estable al principio y al final (`diff <video> . --at t,t,…`) y ajusta escala y posición. `measure face` es para caras reales.
6. **Reajusta el tiempo:** si el movimiento generado va adelantado o atrasado, ajusta `data-media-start` y `data-playback-rate` plano a plano.

`REVERSE.md` dice qué planos son generados y qué capas son código.
