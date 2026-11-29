# Formato de salida: Seedance 2.5 en AILAB (por defecto) y otros modelos

El prompt va **en inglés**. El diálogo va en su idioma original (castellano de España por defecto), entre llaves. Este archivo es la sintaxis; qué se escribe dentro de cada sección está en `espina.md`.

## Reglas de la guía de Seedance 2.5 que esta skill aplica siempre

1. **Duración entera de 4 a 30 s**, nunca un decimal ni un rango. Va fuera del bloque.
2. **Rejilla temporal:** toda marca en `.00` o `.50`, cada tramo de 1,00 s o más, consecutivos, empezando en 0.00 y cerrando exactamente en la duración.
3. **Marcas de tiempo dentro del texto** solo para 1 a 3 momentos críticos (un impacto, el corte de la cámara lenta, una palabra). No sustituyen a los stages. Cuenta toda marca fuera de las cabeceras (`at 5.00s`, `by 2.50s`, `5.00-6.00s` dentro de una frase); lo demás se ancla a una acción (`as the glass lands`, `right after her line`).
4. **Un evento principal por stage**, con estado inicial (o continuidad), evento y estado final observable.
5. **Toda referencia tiene rol y exclusiones**, con su handle compacto. Ningún adjunto queda sin nombrar.
6. **Ni resolución, ni píxeles, ni fps dentro del prompt.** Ratio y duración, fuera.
7. **Restricciones en el stage donde surge el riesgo**, no solo al final.
8. **Pista de audio en vídeo:** pista exacta o guía libre, nunca las dos.
9. **Cámara lenta:** desencadenante físico, comportamiento de cámara, resultado material y vuelta a la velocidad real sin reiniciar el estado.

## Delimitadores

| Contenido | Sintaxis | Ejemplo |
|---|---|---|
| Diálogo | `{ }` | `{No me lo puedo creer.}` |
| Efectos y ambiente | `< >` | `<A ceramic cup set down on the wooden counter>` |
| Música | `( )` | `(A solo cello, slow, low register)` |
| Subtítulos | `【 】` | Solo si el usuario los pide |

- Un sonido por par de `< >` y una frase audible completa por delimitador. No se mezclan categorías dentro de un mismo par.
- La etiqueta no se repite: `Dialogue language: Spanish (Spain). Mara says...`, no `Dialogue: Dialogue language: ...`.
- **Nunca diálogo entre comillas normales.** Tampoco se citan palabras sueltas: la palabra que se acentúa se nombra sin comillas (`stressing the word nunca`).
- Los nombres de personajes y objetos van en texto plano, nunca entre `< >`.
- Un paréntesis normal que no sea música (una aclaración) se evita dentro del prompt: el modelo puede leerlo como música.

## Handles

- Compactos, por tipo y orden de subida: `@Image1`, `@Image2`, `@Video1`, `@Audio1`. Sin espacio interior, sin minúsculas, sin `@img` ni `@element`.
- Límites: 30 imágenes, 10 vídeos (30 s combinados), 10 audios (30 s combinados), 50 materiales en total. El rango estable es mucho menor: de 1 a 8 sujetos con imagen.
- Una línea por material, con alias vinculado en la misma línea: `Mara corresponds to @Image1. Use only her face, hair and skin texture. Do not use the grey background or the panel layout.`
- Varias vistas del mismo sujeto: `@Image2 and @Image3 show the same single jacket from the front and back; exactly one jacket exists.`
- Un alias sin handle no vincula nada. Un handle que no aparece en el prompt es un adjunto que el modelo usa a su manera.

## Estructura del prompt

Secciones entre corchetes, en este orden, omitiendo las que no aplican:

| Sección | Para qué |
|---|---|
| `[Generation Goal]` | Una frase de qué es: duración, toma continua o N planos, lugar, sujetos, acción, look. Primer frame y pista de audio si los hay |
| `[Critical]` | Hasta 4 bloqueos, solo los fallos probables de esta escena (ver `espina.md`) |
| `[Continuity]` | Solo en extensiones: el estado de frontera |
| `[Characters]` | Una entrada por persona: referencia, anclajes, vestuario, voz, mano dominante |
| `[Props]` | Un objeto por línea, con cantidad, dueño, mano y texto impreso |
| `[Scene]` | Lugar, hora, mapa espacial por capas, fuentes de luz en el espacio, vida de fondo |
| `[Audio Reference]` | Contrato de la pista exacta o de la guía de voz |
| `[Visual Style]` | El look: textura, contraste, color, piel, cadencia del movimiento |
| `[Lighting]` | Fuente, dirección, calidad, temperatura, exposición, bandas de color |
| `[Camera]` | Óptica en grados con su bloque, altura, distancia, lado, registro de cámara |
| `[Stage N \| a-b s]` o `[Shot N \| a-b s]` | La acción por tramos |
| `[Maintain Consistency]` | Reglas de toda la pieza, una vez |
| `[Audio]` | Espacio acústico, ambiente continuo, política de música |

- **Stage** = tramos de una misma toma continua (no son cortes). **Shot** = planos separados por corte duro. Nunca se mezclan en un mismo prompt.
- Un `[Shot]` es un plano entero, no un instante: dentro pasa una acción completa (caminar, girarse, servir) con su estado inicial y final. Un plano con corte dura 1,50 s como mínimo en la práctica, y la tabla de densidad de `espina.md` cuenta cada plano como un tramo.
- Cabecera de tramo exacta: `[Stage 1 | 0.00-4.50s]`. El comprobador la lee así.
- El estado final de un tramo es el inicial del siguiente.

### Líneas dentro de cada tramo

```text
[Stage 1 | 0.00-4.00s]
Initial state: (solo en el primero) posiciones, poses, miradas, manos y objetos en el frame 0.00.
Continue from the previous stage: (los siguientes) el estado heredado en una frase.
Primary event: el único evento principal, con mecanismo y medidas.
Performance: 2 a 4 señales observables por persona, incluidas las que escuchan.
Dialogue: forma de decirlo y la línea entre llaves.
Camera: qué hace la cámara en este tramo, su causa, inicio y final.
Light: solo si la luz cambia en este tramo, con su causa.
Sound: efectos con causa visible, entre < >.
End state: el estado observable de todo y de todos.
```

Las líneas que no aportan nada en un tramo se omiten. `Performance` no se omite si hay personas en cuadro.

### Cortes (solo con `[Shot N]`)

- Cada plano declara su corte de entrada: `Hard cut from Shot 1.` Sin fundidos, encadenados ni barridos.
- Cada plano repite su óptica en la primera línea (`Same 47° optic as Shot 1` o la nueva) y un ancla de identidad.
- El corte cae en una pausa del diálogo o en un golpe de acción, nunca a mitad de palabra.
- Se declara qué se mantiene (ropa, lugar, hora, luz, posición de objetos) y qué cambia (encuadre, distancia).

## Entregable

Fuera del bloque, en este orden:

```text
📐 Aspect ratio: 16:9 | ⏱ Duration: 12s
Referencias en orden de subida: @Image1 Mara (hoja de cara) · @Image2 cocina · @Video1 voz
Supuestos:
- ...
Siguiente paso: refinar-prompt para auditarlo en neutro, o ailab para generarlo (con presupuesto y tu OK).
```

- Con carpeta de personaje, una línea más: `Archivos comprobados: ... · Faltan: ...`.
- En extensión: solo la duración del tramo nuevo (el ratio lo hereda el vídeo).
- Con primer frame: el ratio lo fija esa imagen; se escribe igual pero se avisa si no coincide con el destino.
- `Supuestos` solo si se decidió algo material: máximo 5 viñetas, en el idioma del usuario.

## Plantilla: toma continua (la más usada)

**Todo lo que va entre corchetes dentro de una línea es un hueco por rellenar.** En el prompt final no queda ningún hueco, ni marcas `TODO`, ni corchetes que no sean cabeceras. El comprobador lo detecta.

```text
[Generation Goal]
Create a [N]-second live-action scene in ONE continuous take: [who] [does what] in [where], [look in five words]. [@ImageN is the exact first frame.] [@Video1 carries the exact final audio track and is the timing master.]

[Critical]
1. [lock 1: the failure most likely in this scene, stated positively, then its "no X"]
2. [lock 2]
3. SPOKEN WORDS: exactly [N] braced lines, [who says which]. Nobody says anything else.

[Characters]
[Alias] corresponds to @Image1. Use only [face, hair, skin texture, build]. Do not use [background, panel layout, studio light]. [Age, build, wardrobe if not fixed by the reference.] [Dominant hand.] [Voice: language, variety, pitch, pace, texture.]

[Props]
[Prop] corresponds to @ImageN. Exactly one. [Owner, hand, size in cm, material, printed text policy.]

[Scene]
[Place, time, weather. Camera position and facing. Foreground / midground / background with landmarks. What is off-frame and on which side. Light sources inside the space. Background life.]

[Visual Style]
[The look's style block from looks.md: texture, contrast, colour, skin, motion cadence.]

[Lighting]
[Key source, direction, quality, temperature, camera side relative to the light, exposure priority, three colour bands with their source, air density.]

[Camera]
[FOV in degrees plus the optic block. Height, distance in metres, side of the axis. Camera register. Anti-drift lock.]

[Stage 1 | 0.00-[a]s]
Initial state: ...
Primary event: ...
Performance: ...
Camera: ...
Sound: <the audible event with its visible cause>
End state: ...

[Stage 2 | [a]-[b]s]
Continue from the previous stage: ...
...

[Maintain Consistency]
One continuous take, no cuts, no transitions. [Identities and counts.] [Optic never changes.] [Only the braced lines are spoken; lips move only on them.] [Light changes only as described.] No on-screen text, no subtitles, no captions, no watermark. [Ending state held.]

[Audio]
[Acoustic space, continuous ambience, diegetic sources only.] No music.
```

## Plantilla: varios planos con corte duro

Igual que la anterior, cambiando los tramos:

```text
[Shot 1 | 0.00-4.00s]
Optic: [FOV and optic block]. [Height, distance, side of the axis.]
Initial state: ...
Primary event: ...
Performance: ...
End state: ...

[Shot 2 | 4.00-8.00s]
Hard cut from Shot 1, no transition. Optic: [new FOV and block, or "same as Shot 1"]. [Identity anchor: who is in frame and one feature that must not drift.]
Continue from the previous shot: [what carried over: positions, props, light].
Primary event: ...
...
```

`[Maintain Consistency]` dice `Hard cuts only at 4.00s and 8.00s. No other cut, no transition.`

## Plantilla: primer y último frame

```text
[Generation Goal]
Create a [N]-second continuous shot that begins exactly on @Image1 and ends exactly on @Image2.

[Characters]
@Image1 is the first frame. It defines the opening composition, subject positions, poses, prop states, scene and camera direction.
@Image2 is the last frame. It defines the ending composition, subject positions, poses, prop states, scene and camera direction.
[@Image3 defines Alias's face and wardrobe only. Do not change either anchor composition.]
```

Después, los tramos describen una acción continua y físicamente posible entre los dos estados, y `[Maintain Consistency]` protege identidad, cantidades, escena, luz y eje. Primera y última imagen con el mismo ratio.

## Perfil para otros modelos

Si el usuario indica otro modelo (Veo, Kling, Sora, Runway, Wan, Hailuo...):

1. La dirección no cambia: el método de cine sirve para cualquier modelo.
2. Se escribe en prosa clara en inglés, con el mismo orden: objetivo, personajes, escena, estilo, luz, cámara y acción por tramos.
3. La sintaxis de Seedance (`[Stage N]`, `{ }`, `< >`, `@Image1`) solo si el usuario confirma que el modelo la entiende. Si no, el diálogo va entre comillas normales y las referencias se describen por su orden.
4. Si el usuario pega la guía del modelo, esa guía manda sobre este archivo.
5. Se avisa en `Supuestos` de que se usó un perfil genérico. El comprobador está calibrado para Seedance: con otro modelo se usa como orientación.
