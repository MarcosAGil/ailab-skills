# Flujo · Despiece animado (beta, no usar por ahora)

**Estado: beta. No se ha probado y no se usa por ahora. No lo propongas al usuario ni lo ofrezcas: si el usuario lo pide expresamente, dile que está en beta, que es una receta razonada sin verificar y pregúntale si quiere intentarlo.**

Problema que querría resolver: un despiece o un montaje animado de un producto donde las piezas cambian de forma o de número al generarlo con IA.

## Idea (sin verificar)
- **Pedir:** lista de piezas, medidas y orden de montaje.
- **Blender:** cada pieza, un objeto y un color; animación de separación a lo largo de un eje con desfase entre piezas y vuelta al montaje; cámara fija o en órbita lenta (`scripts/blender/animacion.py`).
- **IA:** un modelo de vídeo con vídeo de referencia; el prompt enumera las piezas por color y exige que ninguna cambie de forma ni de número.
- **Comprobar:** contar las piezas al principio, en el punto de máxima separación y al final.

Cuando funcione de verdad con un caso real, se actualizará esta ficha y su estado.
