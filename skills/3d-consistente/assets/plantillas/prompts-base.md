# Prompts base (reserva)

Esqueletos para cuando no se use Image Prompter. Sustituye lo que va entre `<>`. Siempre en inglés, un solo bloque, y revísalos con la lista de `references/03-reglas-de-prompting.md`. Son estructuras, no recetas: la escena, la luz y las referencias las decide el caso.

## 1. Previs a fotografía (escala real, campaña, luz)

```
Edit Image 1 into a real photograph. The photograph must lie exactly on top of Image 1: do not zoom out, do not crop, and keep every object exactly where it is, with the same size and silhouette.

REFERENCES
Image 1 is the layout and size reference only: positions, relative sizes, silhouettes and framing. Ignore its flat colors, its shading and its 3D look.
Image 2 is the real photo of <product A>: take its <label, logo, cap, material, color> from it. Ignore <swatches, dust, background>.
Image 3 is the real photo of <product B>: ...

COLOR CODE
The <COLOR> object in Image 1 is <product A> (Image 2). The <COLOR> object is <product B> (Image 3). ...

SCENE
<Surface and material>. <Time of day and light direction>. Shot as a <camera body> with a <focal length> lens at <aperture>, <camera height and angle>.

REALISM
Photorealistic product photography with real materials, true reflections and shadows and fine surface detail. It looks like a real photograph, not a render and not plastic.

LOCKS
Exactly <count and kinds of objects>. Do not add, remove, move or resize anything. No new text, logos or watermarks: any printed text comes only from the real product photos.
```

## 2. Producto en mano o sobre una persona

```
Edit Image 1 into a real photograph. Keep the pose, the framing, the position and the size of everything in Image 1.

REFERENCES
Image 1 is the layout, pose and scale reference. Ignore its flat colors and its mannequin look.
Image 2 is the real person: take the face, hair, skin and clothes from it. Do not take her pose.
Image 3 is the real product: take its appearance and label from it. Ignore <swatches, marks>.

SCALE
The <product> is <real size>. Next to the <hand/head> it is <equivalence in words>. Keep exactly this proportion.
The <left/right> hand holds it; <how the fingers rest>.

SCENE, REALISM and LOCKS as in the base prompt.
```

## 3. Etiqueta fiel en plano detalle

```
Edit Image 1 into a real close-up photograph. Image 1 is the layout reference: it shows where the label sits on the product, its size and the product silhouette. Image 2 is the real label art: copy its text, logo and layout EXACTLY, placed as in Image 1, without redrawing or rewording anything. Change only the surface, the light, the shadows and the background. Keep the framing.
<Scene, light, camera.>
No new text anywhere.
```

## 4. Corrección de una imagen

```
Edit Image 1. Change only <what>. Keep everything else identical: composition, positions, sizes, text, light and colors. <Reference for the change, if any: Image 2 shows ...>.
```

## 5. Vídeo con previs (flujo de movimiento de cámara)

La estructura la escribe `video-prompter` o la skill de estilo; esta skill solo aporta: referencias con función («Video 1 is the previs and rules camera path, timing and the position of every element»), traducción del código de colores, línea de tiempo por tramos de segundos idéntica al previs, look, y lo que no debe aparecer.
