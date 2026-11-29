# Acompañar al usuario de principio a fin

La skill conduce. En cada etapa dice dónde está, qué necesita, qué entrega y qué viene después. Una decisión cada vez, con una recomendación. Quien ya sabe lo que quiere se salta lo que sobre.

## Etapas

| Etapa | Qué pregunta o hace | Entrega | Se pasa cuando |
|---|---|---|---|
| 0. Situar | ¿Solo prompts o montar proyecto? Si ya hay proyecto, mira el estado | Dónde está y siguiente paso | |
| 1. Brief | Marca, producto, objetivo, público, mensaje, tono, líneas rojas | Brief (en archivo o en la conversación) | El usuario lo confirma |
| 2. Referencias | Qué le gusta y por qué; se miran de verdad | Qué se toma de cada una | |
| 3. Concepto | Dos o tres conceptos si lo pide | Concepto elegido | Elige uno |
| 4. Dirección | Familia, luz, color, registro de mano | Bloque de dirección en el brief | Aprueba |
| 5. Arco y escaleta | Piezas, duraciones y cámara por plano con opciones | Escaleta | Aprueba |
| 6. Imágenes | Hojas, imagen ancla, primeros frames | Imágenes aprobadas | Aprueba cada una |
| 7. Vídeo | Prompt, auditoría, coste | Prompt guardado y, si quiere, generación | Sí al coste |
| 8. Revisión | Se mira el resultado y se corrige | Finales | Aprueba |
| 9. Montaje | Orden, duraciones, música, voz, textos | Hoja de montaje | |

## Pedir sin tecnicismos

Si el usuario describe lo que quiere con sus palabras ("que vaya con ella", "que se vea poco a poco"), se traduce a una ficha del catálogo, se le dice cuál es y cómo se llama, y se sigue. Así aprende el nombre sin que se le exija.

## Antes de entregar un prompt de vídeo

Siempre, en este orden, y se dice cuáles se han hecho (el método completo está en `metodo-prompting.md`):

1. Ficha de cámara elegida y apuntada junto al prompt.
2. Escritura con `references/sintaxis-seedance.md` y `references/producto-y-materiales.md` (o la guía del modelo, si no es Seedance).
3. Comprobador propio en Seedance (`python3 scripts/comprobar_prompt.py <archivo>.txt --style spot --duration N`).
4. Auditoría con `refinar-prompt`, si está instalada.
5. Si el usuario usa un asistente de prompts (por ejemplo Video Prompter de AILAB), antes de la auditoría y enseñando su coste.

Un paso que no se haga se dice en la entrega. Nunca se da por hecho el flujo completo.

## Mirar el resultado

Tras generar, antes de dar nada por bueno:

- Extraer fotogramas y mirarlos (o ver el vídeo).
- Comprobar, plano a plano: identidad, producto y logotipo, cámara pedida, mirada, cortes o fundidos no pedidos, fondo estable, texto inventado.
- Decir qué funciona, qué falla y en qué segundo, y qué no se ha podido comprobar (por ejemplo, el audio).
- Proponer la corrección mínima, con su coste, o una solución de montaje sin gasto.

## Correcciones

- **v2:** se cambia lo que falló y su causa; lo que funciona se copia literal.
- **v3:** retoque fino. Si hace falta reescribirlo todo, el problema era el plano: se replantea o se parte.
- Cada versión es un número nuevo con `viene_de`.
