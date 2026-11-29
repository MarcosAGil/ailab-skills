# Estilo spot comercial (método de prompting para anuncios)

> **Skill oficial de la comunidad de Ailendra Labs**, creada por Marcos Gil y parte del **sistema de producción audiovisual de AILAB**. Funciona con cualquier modelo de vídeo, y funciona mucho mejor con AILAB: los prompts están calibrados para Seedance 2.5 y se generan con la skill `ailab`.

Versión 1.0.0: **100 % autocontenida** (sintaxis Seedance 2.5, reglas de producto/materiales y comprobador mecánico incluidos dentro de la skill; carpeta de proyecto opcional). Si algo no encaja, díselo al usuario en una línea, propón cómo resolverlo y apúntalo en `Notas` del prompt afectado.

## Qué hace

**Lo principal es el método de prompting:** convertir una idea de anuncio en prompts de imagen y de vídeo que salgan bien, con una cámara elegida a propósito, auditados antes de entregar y corregidos mirando el resultado. Léelo entero antes de escribir cualquier prompt: `references/metodo-prompting.md`.

Alrededor ayuda con brief, concepto, dirección visual, arco, escaleta e imágenes, tanto como el usuario necesite.

No hace: el montaje, la publicación, la gestión de campañas ni la compra de medios. No inventa datos de la marca: lo que falta es `(pendiente)` y se pregunta.

## Primera pregunta: ¿con proyecto o sin él?

Se pregunta una sola vez, al empezar un trabajo nuevo, y no se asume:

- **Solo los prompts** (recomendada para una pieza o una prueba): no se crea ninguna carpeta. Los prompts se entregan en el chat; si el usuario quiere archivo, donde él diga. Brief, dirección y bloques fijos viven en la conversación.
- **Montar el proyecto**: estructura de carpetas, numeración, brief en archivo y finales. Se sigue `references/proyecto.md`.

Si ya está dentro de un proyecto (hay `brief/brief.md`), no se pregunta: se continúa. Si el usuario solo pide una cosa (un prompt, una cámara, un arco), se responde eso sin preguntar por el proyecto.

## Referencias

| Cuando toque | Lee |
|---|---|
| **Antes de escribir o corregir cualquier prompt** | `references/metodo-prompting.md` |
| **Sintaxis Seedance 2.5, looks, ópticas y plantillas** | `references/sintaxis-seedance.md` |
| **Producto, materiales, escala y seguridad de marca** | `references/producto-y-materiales.md` |
| Nombrar o escribir un movimiento de cámara | `references/catalogo-planos.md` |
| Estilo, luz, color o elegir cámara | `references/direccion-visual.md` |
| Concepto, piezas, duraciones o escaleta | `references/arco-del-anuncio.md` |
| Lecciones de rodaje y diferencias entre modelos | `references/rodaje-y-modelos.md` |
| Acompañar un trabajo largo de principio a fin | `references/acompanamiento.md` |
| El usuario quiere carpeta de proyecto | `references/proyecto.md` |

## Dependencias (todas opcionales)

La skill es **100 % autocontenida** para escribir y validar prompts de spot comercial (lleva dentro su sintaxis, catálogo y comprobador `scripts/comprobar_prompt.py`). Piezas opcionales del ecosistema:

- **`ailab`** (o `ailab-v2`) para generar y consultar modelos.
- **`refinar-prompt`** para auditoría crítica neutra profunda o para reparar generaciones complejas tras generar.
- **`personaje-consistente`** para crear hojas de personaje o producto reutilizables.

## Valores por defecto

| Campo | Por defecto | Se cambia si |
|---|---|---|
| Formato | 9:16 vertical | El usuario pide otro ratio |
| Duración total | 20 a 40 s | El usuario pide otra |
| Destino | Anuncios de Meta (Reels, Stories, feed) | El usuario dice otro |
| Look | L5 Spot de producto; L6 Moda editorial para moda | El brief pide otra cosa |
| Planos | Cortes duros entre planos, cada plano con una acción completa | El usuario pide toma continua |
| Sonido | Solo diegético | El usuario quiere voz o música generadas |
| Música y texto en pantalla | No se generan: van en el montaje | El usuario los pide dentro del vídeo |
| Último plano | Packshot del producto quieto con espacio libre para el texto del montaje | El brief cierra de otra forma |
| Idioma del diálogo | Castellano de España | El brief dice otro |

## Flujo de trabajo

Cada paso se usa en la medida en que haga falta. "Apuntar" significa en `brief/brief.md` si hay proyecto, y en la conversación si no.

### 1. Entender el encargo

Pregunta solo lo que falte: producto, objetivo, público, mensaje, tono, líneas rojas y guion si lo hay. Mira cada referencia y cada foto de producto antes de usarla. Para planos de producto, pide su tamaño real.

### 2. Concepto y guion (según el caso)

- **Si el usuario trae guion o idea cerrada**, se respeta literal. Si ves un problema serio (no se entiende el producto en los primeros segundos, un plano imposible, la duración no da), dilo con una propuesta, una vez, y sigue con lo que decida.
- **Si pide ideas o feedback**, actúa como director creativo con gusto editorial: propón de dos a tres conceptos distintos, cada uno con su gancho de los primeros 2 s, el recorrido del anuncio y el plano final. Di cuál elegirías y por qué en una frase. Nada de clichés de anuncio ni de frases de vendedor.
- Los diálogos y la voz en off se escriben palabra por palabra o se piden. No se inventan si el usuario no lo pide.

### 3. Dirección, arco y cámara

1. Familia de dirección, luz, color y registro de mano (`references/direccion-visual.md`).
2. Piezas y duraciones (`references/arco-del-anuncio.md`).
3. Para cada plano, dos o tres cámaras del catálogo en castellano llano, con una recomendada. Avisa si una ficha está `Sin probar` o `Con reservas`.
4. Escaleta, si el anuncio tiene varios planos. Se aprueba antes de escribir los vídeos.

### 4. Imágenes

Hojas de producto o personaje si hacen falta, imagen ancla cuando varios planos comparten producto, lugar o luz, y primeros frames. Mismo método y mismos bloques fijos en toda la serie.

### 5. Prompts de vídeo

Lee `references/metodo-prompting.md`, `references/sintaxis-seedance.md` y `references/producto-y-materiales.md` (o la guía del modelo si no es Seedance 2.5).

- La cámara parte de la ficha elegida en `references/catalogo-planos.md`, con todos los huecos rellenos.
- Con el primer prompt aprobado quedan fijos `[Visual Style]`, `[Lighting]`, las líneas de producto de `[Props]` y la entrada de `[Characters]`; los demás los copian literal.
- Referencias siempre en el mismo orden: producto, personaje, primer frame.
- Composición vertical con producto y cara en el centro y aire para textos.
- Antes de entregar: pasada de contradicciones, comprobador propio y (si está disponible) `refinar-prompt`. Di qué se ha hecho y qué no.

```bash
python3 scripts/comprobar_prompt.py <archivo-del-prompt>.txt --style spot --duration N
```

Sin proyecto, el archivo para el comprobador se escribe en una carpeta temporal.

### 6. Generar

Solo con el visto bueno del usuario, enseñando antes modelo, duración, salidas y coste.

### 7. Revisar y corregir

Mira el resultado antes de opinar, di qué funciona, qué falla y en qué segundo, y qué no se ha podido comprobar. Aplica el cambio mínimo sobre la línea que falló (o deriva a `refinar-prompt` en Modo Reparar si el fallo persiste) y explica el cambio.

### 8. Entrega para montaje

Cuando estén todos los planos: orden, duraciones y lo que falta poner en el montaje (música, textos, logo, subtítulos).

## Lo que no cambia nunca

- La carpeta de proyecto es opcional: no se crea sin que el usuario lo pida o lo acepte.
- No se crea, se borra ni se sobrescribe nada fuera de donde el usuario haya dicho. No se borra nada sin preguntar.
- No se gastan créditos sin enseñar el coste y tener un sí.
- No se inventan datos de la marca, cifras, testimonios ni ofertas.
- En los prompts no se escriben nombres de directores, películas ni marcas ajenas.
- La sintaxis de Seedance 2.5 es la de `references/sintaxis-seedance.md`: duración entera de 4 a 30 s, tramos en la rejilla de medio segundo, handles `@Image1`, `@Video1` y `@Audio1`, `{ }` para el diálogo, `< >` para los efectos y `( )` para la música. Sin fps, resolución ni ratio dentro del prompt.

Si tu agente no tiene herramienta de preguntas interactivas (por ejemplo `AskUserQuestion`), escribe las preguntas numeradas con opciones A, B y C y la recomendada marcada.
