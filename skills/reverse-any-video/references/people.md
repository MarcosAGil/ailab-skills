# Personas en pantalla

## Quién aparece

Se decide antes de preparar nada:

- **Un personaje de IA propio** (recomendado). Si no existe, la skill `personaje-consistente` crea su ficha, hojas y voz.
- **La propia persona**, con sus fotos.
- **La persona del original**, solo si hay permiso suyo para generar su imagen, o recortando su metraje real si hay derechos sobre el vídeo.

Sin permiso no se genera la cara ni la voz de nadie real. Los textos incrustados sobre la persona nunca pasan al resultado.

La identidad del plano generado sale de las imágenes de referencia, así que son del personaje elegido, no del original.

## Receta

1. **Un plano generado por cada plano original** (según `measure cuts`). Una guía que cruza un corte hace que el modelo corte donde quiera. Más largo que el máximo del modelo: se parte donde el original reencuadra o se encadena usando el último fotograma como referencia.
2. **La guía** es el plano original recortado en sus tiempos. El modelo puede copiar texto y logos incrustados: tápalos antes en local, solo su caja y sus segundos (`ffmpeg` con `delogo` o `drawbox` y `enable='between(t,a,b)'`). Nunca una banda de lado a lado: se pierde el gesto.
3. **La placa**, si el modelo usa fondo de imagen: un fotograma real del plano a su proporción, sin texto ni otras caras, con la habitación nítida y fiel.
4. **El personaje:** de 1 a pocas imágenes de su hoja, con el encuadre del plano.
5. **Genera** según `ailab.md`, primero un plano. El prompt dice quién, dónde, qué hace y qué hace la cámara.
6. **Revisa cada plano:** sin cortes dentro (`measure cuts`), sin texto del original, identidad correcta, y la cara a menos de un 5 % de la caja original (`npx hyperframes measure face <plano> --against <video> --from a --to b` imprime `scale`, `x`, `y`).
7. **Encuadra** con esos valores al principio y al final del plano; interpola solo donde se mueve la cámara original. El encuadre salta en los cortes y en ningún otro sitio.
8. **Labios:** comprueba con `npx hyperframes measure sync <plano>`. Si no cuadran, `lipsync-veed-v2`.
9. **Texto por detrás de la persona:** recórtala (`remove-background`) y apila plano, texto y recorte.

La banda sonora sigue siendo una sola pista; los planos van silenciados.
