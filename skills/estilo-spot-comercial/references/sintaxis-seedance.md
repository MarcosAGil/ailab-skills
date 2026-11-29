# Sintaxis y óptica de Seedance 2.5 para spots

Contrato autónomo para escribir prompts de vídeo comercial en Seedance 2.5 sin depender de ninguna otra skill. El prompt va en inglés; el diálogo o voz en off, entre llaves en su idioma (castellano de España por defecto).

## Reglas base

1. **Duración entera de 4 a 30 s**, nunca decimal ni rango. Va fuera del bloque.
2. **Rejilla temporal:** toda marca cae en `.00` o `.50`. Mínimo `1.00s` por `[Stage N]` y `1.50s` en la práctica por `[Shot N]`. Tramos consecutivos desde `0.00` hasta la duración exacta.
3. **Toma continua vs cortes:** `[Stage N | a-bs]` = tramos de una toma continua; `[Shot N | a-bs]` = planos con corte duro (`Hard cut from Shot N.`). Nunca se mezclan en el mismo prompt.
4. **Timestamps internos:** solo para 1 a 3 momentos críticos fuera de las cabeceras.
5. **Nada de parámetros técnicos dentro:** sin resolución (`1080p`, `4K`), ni `fps`, ni ratio (`9:16`, `16:9`) dentro del bloque de código.
6. **Restricciones en su sitio:** en el tramo donde surge el riesgo (estado deseado primero, "no X" después). Nunca un bloque de negativas al final.

## Delimitadores y diálogo

| Contenido | Sintaxis | Regla clave |
|---|---|---|
| Diálogo o voz en off | `{ }` | Nunca entre comillas normales. Cada línea va una sola vez en su tramo |
| Efectos y ambiente | `< >` | Inline junto a su causa visible, un sonido por par |
| Música | `( )` | Por defecto ninguna en montaje (`No music.`). No usar paréntesis normales para aclaraciones |
| Subtítulos | `【 】` | Por defecto ninguno (`No on-screen text, no subtitles, no captions, no watermark.`) |

- **Contrato de palabras** en `[Critical]` cuando hay diálogo/locución:
  `SPOKEN WORDS: exactly N braced lines. [Speaker] says lines ... Nobody says anything else.`
- **Idioma antes de la primera línea:** `Dialogue language: Spanish (Spain).`
- **Voz en off (locución sobre el plano):**
  `Dialogue language: Spanish (Spain). A woman's voice-over, warm and close to the microphone, unhurried, heard over the scene with no on-screen source: {...}`
  Acompañado de: `Nobody on screen speaks; her lips stay relaxed and closed while the voice-over plays.`
- **Ritmo de voz:** entre `1,8` y `2,6` palabras/segundo para que quepa holgado; el comprobador avisa >`2,6` y da error >`3,0`.
- **Con pista exacta (`@Audio1` o `@Video1`):** declara `@Audio1 is the exact final soundtrack and timing master. Do not regenerate or alter.` La duración y los tramos salen de sus pausas medidas (`python3 scripts/medir_audio.py`).

## Handles y referencias

- Compactos por tipo y orden de subida: `@Image1`, `@Image2`, `@Video1`, `@Audio1`. Sin espacios ni minúsculas.
- Orden fijo en spots: **producto, personaje, primer frame**.
- Una línea por material con rol y exclusiones:
  `The serum bottle corresponds to @Image1. Exactly one bottle, 12 cm tall. Use its exact shape, glass colour, cap and label layout. Do not use the white studio background of @Image1.`
- Varias vistas del mismo objeto/persona: `@Image1 and @Image2 show the same single bottle from the front and side.`

## Looks base de anuncio (`[Visual Style]`)

Se elige uno por spot y se copia literal en todos los planos de la serie (con producto + modelo, fusionar el bloque de producto con la parte de piel y tela del bloque de moda en un solo `[Visual Style]`):

**Look Spot de producto premium**
```text
Product commercial look. Immaculate, controlled image: crisp edges, precise specular highlights shaped along the product's contours, smooth tonal gradients in the background with no banding, rich but accurate colour that matches the product reference exactly. Materials read physically: glass refracts, metal reflects its surroundings, liquids have weight and surface tension. Every surface is clean and intentional. Skin shows real pores and fine texture under soft flattering light, never plastic.
```

**Look Moda editorial**
```text
Fashion editorial look. Bold, deliberate composition with generous negative space. Fabrics read in full detail: weave, weight, sheen and how they fold and move. Hard light carves clean, defined shadows, or an even high-key light flattens the background to a pure tone. Strong, intentional colour palette. Skin keeps its real texture, pores and natural asymmetry under the polish.
```

## Óptica en grados, candados de deriva y vertical 9:16

Una óptica por plano continuo (cambiar de óptica exige corte duro).

| Campo | Equivale aprox. | Carácter | Factor alto 9:16 | Factor alto 16:9 | Distancias 9:16 (entero / cintura / pecho / primer plano) | Distancias 16:9 (entero / cintura / pecho / primer plano) |
|---:|---|---|---|---|---|---|
| `107°` | 16 mm | Muy angular | - | - | Inmersión muy cercana, líneas rectas | Geografía amplia cercana |
| `84°` | 24 mm | Angular clásico | 1,57 | 0,88 | 1,3 / 0,6 / no / no | 2,3 / 1,0 / 0,7 / no |
| `47°` | 50 mm | Normal | 0,76 | 0,43 | 2,6 / 1,2 / 0,8 / 0,5 m | 4,7 / 2,1 / 1,4 / 0,8 m |
| `29°` | 85 mm | Tele corto | 0,45 | 0,25 | 4,4 / 2,0 / 1,3 / 0,8 m | 7,9 / 3,6 / 2,4 / 1,4 m |
| `18°` | 135 mm | Teleobjetivo | 0,28 | 0,16 | 7,2 / 3,3 / 2,2 / 1,3 m | 12,9 / 5,8 / 3,9 / 2,3 m |
| `12°` / `8°` | 200-300 mm | Supertele | - | - | Observación editorial muy lejana, fondo comprimido | Fondo aplanado en masa de color |

**Candados contra la deriva óptica (incluir uno en `[Camera]`):**
- **Larga (`29°`, `18°`, `12°`, `8°`):** `The camera stays physically distant. A wider view comes from repositioning with the same long-lens character, never from switching to a wide lens. Compression and separation stay constant.`
- **Angular (`84°`, `107°`):** `The camera stays physically close. The space stays visible around the subject and the wide expansion stays constant; it never drifts into compressed portrait coverage.`
- **Normal (`47°`):** `The perspective stays natural and grounded, with no wide-angle distortion and no telephoto compression.`

**Registros de soporte:**
- Fija: `Locked-off on a tripod. The frame does not move at all.`
- Gimbal / cabezal de estudio: `Gimbal-stabilised: the camera glides evenly with no jitter.`
- Al hombro suave: `Soft shoulder-mounted handheld: the operator's breathing gives a slow drift of a few centimetres, reframes arrive half a second late, no jitter.`
- Al hombro brusca: `Rough handheld: the operator steps and plants, the frame jolts on each step and settles, quick reframes overshoot slightly and correct.`

**Composición vertical `9:16` (por defecto en Meta):**
1. Componer para el móvil (no recortar un `16:9`): sujeto en el centro vertical, ojos en el tercio superior.
2. Planos más cerrados: el plano medio de `16:9` equivale a un medio corto en vertical.
3. Profundidad en lugar de anchura: capas hacia el fondo.
4. Dos personas: una en primer término y otra detrás, no lado a lado.
5. Empujes hacia delante y ascensos/descensos funcionan mejor que barridos laterales largos.
6. Dejar libres el 15 % superior e inferior (y el aire pedido en el último plano) para textos de montaje.

## Plantillas listas para rellenar

### A · Plano único o toma continua (`[Stage N]`)

```text
[Generation Goal]
Create a [N]-second commercial spot shot in ONE continuous take: [subject/product action] in [place]. [@ImageN is the exact first frame.]

[Critical]
1. [Lock 1: most probable failure stated positively, then "no X"]
2. [Lock 2: optic lock or brand/label protection]
3. [SPOKEN WORDS if applicable]

[Characters]
[Alias] corresponds to @ImageN. Use only [face, hair, skin texture, build]. Do not use [studio grey background, grid]. [Wardrobe, dominant hand, lens policy.]

[Props]
[Product] corresponds to @ImageN. Exactly one, [size in cm]. [Material behaviour, label never redrawn.]

[Scene]
[Place, time, camera position and facing. Foreground / midground / background. Light sources in space. Background life.]

[Visual Style]
[Product commercial look or Fashion editorial look block, adapted.]

[Lighting]
[Key source, direction, quality, colour, camera side, exposure priority, three colour bands with source, air density.]

[Camera]
[FOV in degrees + optic block + height + distance in m + anti-drift lock + camera register from catalogo-planos.md.]

[Stage 1 | 0.00-4.00s]
Initial state: ...
Primary event: ...
Performance: ...
Camera: ...
Sound: <audible event with visible cause>
End state: ...

[Maintain Consistency]
One continuous take, no transitions. [Identities, product count, optic never changes, light changes only as described.] No on-screen text, no subtitles, no captions, no watermark. [Ending state held.]

[Audio]
[Acoustic space, room ambience, diegetic sources only.] No music.
```

### B · Varios planos con corte duro (`[Shot N]`)

Igual estructura arriba; sustituye los tramos por `[Shot 1 | 0.00-3.00s]`, `[Shot 2 | 3.00-6.00s]`..., declarando en cada uno `Optic:`, `Hard cut from Shot 1, no transition.`, `Identity anchor:` y `Continue from the previous shot:`. En `[Maintain Consistency]` indicar `Hard cuts only at 3.00s... No other cut, no transition.`

**Entrega fuera del bloque:**
`📐 Aspect ratio: 9:16 | ⏱ Duration: Ns`
`Referencias en orden de subida: @Image1 ...`
`Supuestos:` (solo si hubo decisiones asumidas)
