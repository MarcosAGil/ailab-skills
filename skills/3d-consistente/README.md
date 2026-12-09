<p align="center"><img src="assets/AILL.png" alt="Ailendra Labs" width="120"></p>

# 3d-consistente

> **Skill oficial de la comunidad de Ailendra Labs**, parte del sistema de producción audiovisual de AILAB.

Versión 0.1.0, en pruebas. Hace que la IA respete un producto real: Blender fija escala, disposición, forma general, cámara y luz; la IA, con las fotos reales del producto, pone el realismo. Genera con AILAB (Seedream 5.5, Nano Banana 2.1 u otro modelo) y siempre enseña el coste antes de gastar.

```text
pon estos tres productos a escala real en un bodegón
la etiqueta sale mal: quiero el logo exacto
la misma mesa desde cuatro ángulos para una campaña
quiero que la cámara baje, rodee el coche y suba
la luz tiene que venir del atardecer, desde la izquierda
```

## Flujos

| Flujo | Qué resuelve |
|---|---|
| Escala real | Productos con tamaños inventados |
| Producto en mano | Proporción entre producto y mano, cara o cuerpo |
| Etiqueta fiel | Textos y logos reescritos o mal colocados |
| Campaña multicámara | Cada foto desde un ángulo distinto, siempre en el mismo entorno |
| Movimiento de cámara personalizado | Un recorrido de cámara que no se puede pedir con texto |
| Despiece animado | Beta, no usar por ahora |
| Dirección de luz | De dónde viene la luz y cómo caen las sombras |

La regla que vale en todos: **el render es una referencia** de disposición, tamaño y forma general; los detalles salen de las fotos reales.

## Requisitos

Blender 4.2 o superior, Python 3 con Pillow, Node.js 18 o superior, el plugin `ailab` con sesión iniciada y, opcionalmente, ffmpeg y el MCP de Blender. `bash scripts/comprobar_entorno.sh` lo comprueba todo sin instalar ni gastar.

No escribe guiones, no publica y no genera a una persona real sin su permiso.
