# Piezas para construir cualquier producto a escala real en Blender: botes, tubos, cajas, tarros, bolsas.
# No hay productos ni medidas escritos aquí: tú das las medidas de cada producto y esto lo construye.
#
# Uso dentro de Blender (o con mcp__blender__execute_blender_code):
#   exec(open("<skill>/scripts/blender/producto.py").read())
#   limpiar(); escena_previs((1600, 2000))
#   c = col("Productos")
#   frasco = loft("Frasco", [dict(z=0, w=40, d=40, n=2), dict(z=70, w=40, d=40, n=2),
#                            dict(z=82, w=18, d=18, n=2), dict(z=86, w=18, d=18, n=2)], (1.0, 0.5, 0.05), c)
#
# UNIDADES: producto, etiqueta, luz, cuerpo y animación usan MILÍMETROS; camaras.py (camara, plano, encuadrar con
# mira_desplazada) y estado_vista.py (mover) usan METROS. Cada firma lo dice.
# Convenciones: medidas en MILÍMETROS, el origen de cada objeto en el centro de su base (z = 0 es la mesa),
# X a lo ancho, Y hacia el fondo, Z arriba. Un color plano y distinto por elemento (código de colores).
import bpy, bmesh, math
from math import radians, sin, cos, pi
from mathutils import Vector

MM = 0.001


# ------------------------------------------------------------------ escena
def limpiar():
    """Borra objetos, colecciones, mallas, cámaras, luces y materiales: reenviar el script rehace todo."""
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    for c in list(bpy.data.collections): bpy.data.collections.remove(c)
    for blq in (bpy.data.meshes, bpy.data.cameras, bpy.data.lights, bpy.data.materials):
        for x in list(blq): blq.remove(x)


def col(nombre):
    c = bpy.data.collections.get(nombre) or bpy.data.collections.new(nombre)
    if c.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(c)
    return c


def escena_previs(resolucion=(1600, 1200), fondo=(0.80, 0.80, 0.80)):
    """Previs de colores planos: motor Workbench, color de objeto, vista Standard y sombras suaves.
    Sin 'Standard' los colores salen apagados y la IA los confunde."""
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"; sc.unit_settings.length_unit = "MILLIMETERS"
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x, sc.render.resolution_y = resolucion; sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = "PNG"
    sh = sc.display.shading
    sh.light = "STUDIO"; sh.color_type = "OBJECT"; sh.show_shadows = True; sh.shadow_intensity = 0.25; sh.show_cavity = True
    sc.display.render_aa = "16"
    if sc.world is None: sc.world = bpy.data.worlds.new("Mundo")
    sc.world.color = fondo
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"
    return sc


def escena_cycles(resolucion=(2400, 3000), muestras=96, fondo=0.35, exposicion=0.0):
    """Render con materiales y luz reales (etiquetas, sombras). Vista Standard: con Filmic/AgX se quema o se lava."""
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.samples = muestras; sc.cycles.use_denoising = True
    sc.render.resolution_x, sc.render.resolution_y = resolucion; sc.render.resolution_percentage = 100
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = exposicion
    if sc.world is None: sc.world = bpy.data.worlds.new("Mundo")
    sc.world.use_nodes = True
    bg = next(n for n in sc.world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[1].default_value = fondo
    sc.cycles.device = "CPU"
    try:   # GPU si hay: Metal (Mac), OptiX o CUDA (NVIDIA) o HIP (AMD); si no, CPU
        pref = bpy.context.preferences.addons["cycles"].preferences
        for tipo in ("METAL", "OPTIX", "CUDA", "HIP"):
            try:
                pref.compute_device_type = tipo; pref.get_devices()
                if [d for d in pref.devices if d.type == tipo]:
                    for d in pref.devices: d.use = d.type == tipo
                    sc.cycles.device = "GPU"; break
            except Exception:
                continue
    except Exception:
        pass
    return sc


# ------------------------------------------------------------------ materiales y colores
def material(nombre, rgb, rugosidad=0.5, metal=0.0):
    m = bpy.data.materials.get(nombre) or bpy.data.materials.new(nombre); m.use_nodes = True
    bs = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    bs.inputs["Base Color"].default_value = (*rgb, 1); bs.inputs["Roughness"].default_value = rugosidad
    bs.inputs["Metallic"].default_value = metal
    m.diffuse_color = (*rgb, 1)
    return m


def pintar(o, rgb, rugosidad=0.5):
    """Color plano para el previs (Workbench lee o.color) y material con ese color para Cycles."""
    o.color = (*rgb, 1)
    m = material("M_" + o.name, rgb, rugosidad)
    if o.data.materials: o.data.materials[0] = m
    else: o.data.materials.append(m)
    return o


def oscurecer(rgb, f=0.5):
    """Tapas y piezas secundarias: el mismo color del producto, más oscuro."""
    return tuple(c * f for c in rgb)


# ------------------------------------------------------------------ formas
def _superelipse(w, d, n, pasos=48):
    """Sección entre elipse (n=2) y rectángulo de esquinas redondeadas (n alto). w, d en mm."""
    pts = []
    for i in range(pasos):
        t = 2 * pi * i / pasos; c, s = cos(t), sin(t)
        pts.append((w / 2 * math.copysign(abs(c) ** (2 / n), c), d / 2 * math.copysign(abs(s) ** (2 / n), s)))
    return pts


def loft(nombre, secciones, rgb, coleccion, pos=(0, 0, 0), pasos=48, bisel=0.0, rotz=0.0):
    """Cuerpo construido uniendo secciones. Cada sección: dict(z, w, d, n [, dx, dy]) en mm.
      n = 2: elipse o círculo (w = d para un cilindro) · n = 4: cuadrado de esquinas redondeadas ·
      n = 8 o más: casi un rectángulo. Con z, w y d variables salen cuellos, hombros, tubos aplanados.
    Sirve para botes, tarros, tubos, cajas, bolsas, tapones. Cierra base y tapa."""
    bm = bmesh.new(); anillos = []
    for s in secciones:
        pts = _superelipse(s["w"], s["d"], s.get("n", 2), pasos)
        z = s["z"] * MM; dx, dy = s.get("dx", 0) * MM, s.get("dy", 0) * MM
        anillos.append([bm.verts.new((x * MM + dx, y * MM + dy, z)) for x, y in pts])
    for a, b in zip(anillos, anillos[1:]):
        for i in range(pasos):
            bm.faces.new((a[i], a[(i + 1) % pasos], b[(i + 1) % pasos], b[i]))
    bm.faces.new(list(reversed(anillos[0]))); bm.faces.new(anillos[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nombre); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(nombre, me)
    o.location = Vector(pos) * MM; o.rotation_euler[2] = radians(rotz)
    coleccion.objects.link(o); pintar(o, rgb)
    if bisel:
        b = o.modifiers.new("Bisel", "BEVEL"); b.width = bisel * MM; b.segments = 3
        b.limit_method = "ANGLE"; b.angle_limit = radians(40)
    return o


def cilindro(nombre, diametro, alto, rgb, coleccion, pos=(0, 0, 0), bisel=0.0):
    return loft(nombre, [dict(z=0, w=diametro, d=diametro, n=2), dict(z=alto, w=diametro, d=diametro, n=2)],
                rgb, coleccion, pos, bisel=bisel)


def caja(nombre, ancho, fondo, alto, rgb, coleccion, pos=(0, 0, 0), esquina=2.0, bisel=0.0, rotz=0.0):
    """Caja de esquinas redondeadas (esquina en mm, aproximada): cajas, neceseres rígidos, estuches."""
    n = max(4, min(12, 2 + 2 * min(ancho, fondo) / max(esquina, 0.5) / 2))
    return loft(nombre, [dict(z=0, w=ancho, d=fondo, n=n), dict(z=alto, w=ancho, d=fondo, n=n)],
                rgb, coleccion, pos, bisel=bisel, rotz=rotz)


def tumbar(o, grados=90, eje=0, apoyar=True):
    """Gira un producto sobre un eje (0 = X: lo tumba hacia delante, 1 = Y, 2 = Z) y lo apoya en la mesa."""
    o.rotation_euler[eje] += radians(grados)
    if apoyar: apoyar_en_mesa(o)
    return o


def apoyar_en_mesa(o, z=0.0):
    """Baja o sube el objeto hasta que su punto más bajo toque la mesa."""
    bpy.context.view_layer.update()
    minz = min((o.matrix_world @ Vector(c)).z for c in o.bound_box)
    o.location.z += z - minz
    return o


def medidas_mm(o):
    """Ancho, fondo y alto reales del objeto en mm (comprueba que coinciden con las medidas del producto)."""
    bpy.context.view_layer.update()
    cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
    return tuple(round((max(c[i] for c in cs) - min(c[i] for c in cs)) / MM, 1) for i in range(3))


def agrupar(nombre, objetos, coleccion, pos=(0, 0, 0), rotz=0.0):
    """Une las piezas de un producto (cuerpo + tapa) bajo un vacío para moverlo y girarlo de una vez."""
    e = bpy.data.objects.new(nombre, None); e.empty_display_type = "PLAIN_AXES"; e.empty_display_size = 0.01
    e.location = Vector(pos) * MM; e.rotation_euler[2] = radians(rotz); coleccion.objects.link(e)
    for o in objetos:
        o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted()
    return e


def hijos_mallas(raiz):
    return [raiz] + list(raiz.children_recursive) if raiz.type == "MESH" else list(raiz.children_recursive)


def solapes(objetos, margen_mm=1.0):
    """Parejas de objetos cuyas cajas se atraviesan (productos que se cruzan al acercarlos). Vacía = bien."""
    bpy.context.view_layer.update(); r = []
    def caja_(o):
        cs = [o.matrix_world @ Vector(c) for c in o.bound_box]
        return [(min(c[i] for c in cs), max(c[i] for c in cs)) for i in range(3)]
    cajas = [(o.name, caja_(o)) for o in objetos if o.type == "MESH"]
    m = margen_mm * MM
    for i in range(len(cajas)):
        for j in range(i + 1, len(cajas)):
            if all(a0 - m < b1 and b0 - m < a1 for (a0, a1), (b0, b1) in zip(cajas[i][1], cajas[j][1])):
                r.append((cajas[i][0], cajas[j][0]))
    return r


# ------------------------------------------------------------------ regla y mesa
def mesa(rgb=(0.86, 0.86, 0.86), ancho=1200, fondo=800, coleccion="Mesa"):
    c = col(coleccion)
    return loft("Mesa", [dict(z=-10, w=ancho, d=fondo, n=40), dict(z=0, w=ancho, d=fondo, n=40)], rgb, c, (0, fondo * 0.25, 0))


def regla(largo_mm=300, y_mm=-90, paso_mm=10, rgb=(0.25, 0.25, 0.25), coleccion="Regla"):
    """Regla en el suelo, delante de los productos, con marcas cada centímetro (más largas cada 5).
    Va en su propia colección para apagarla en el render limpio: mostrar('Regla', False)."""
    c = col(coleccion); objs = []
    base = loft("Regla_base", [dict(z=0, w=largo_mm, d=12, n=40), dict(z=0.6, w=largo_mm, d=12, n=40)],
                (0.62, 0.62, 0.62), c, (largo_mm / 2 - largo_mm * 0.15, y_mm, 0)); objs.append(base)
    x0 = -largo_mm * 0.15
    for i in range(int(largo_mm / paso_mm) + 1):
        largo = 9 if i % 5 == 0 else 5
        t = loft(f"Regla_{i:03d}", [dict(z=0.5, w=0.8, d=largo, n=40), dict(z=1.2, w=0.8, d=largo, n=40)],
                 rgb if i % 5 else oscurecer(rgb, 0.4), c, (x0 + i * paso_mm, y_mm - 3 + largo / 2 - 0.0, 0)); objs.append(t)
    return objs


def mostrar(nombre_coleccion, visible=True):
    for o in list(bpy.data.collections[nombre_coleccion].all_objects):   # list(): cambiar la visibilidad corta la iteración
        o.hide_render = not visible; o.hide_viewport = not visible


def guardar_version(carpeta_blend, nombre, n):
    """Guarda <nombre>-v<n>.blend en versiones/ sin sobrescribir lo que ya generó imágenes aprobadas."""
    import os
    os.makedirs(carpeta_blend + "/versiones", exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=f"{carpeta_blend}/versiones/{nombre}-v{n}.blend", copy=True)


def renderizar(ruta, camara=None):
    """Renderiza la cámara activa (o `camara`) a `ruta` (PNG). Crea la carpeta si no existe. Usa rutas absolutas
    o '//' (relativas al .blend): dentro de Blender la carpeta de trabajo no es la tuya."""
    import os
    sc = bpy.context.scene
    if camara is not None: sc.camera = bpy.data.objects[camara] if isinstance(camara, str) else camara
    destino = bpy.path.abspath(ruta); os.makedirs(os.path.dirname(destino), exist_ok=True)
    sc.render.filepath = destino; bpy.ops.render.render(write_still=True)
    return destino


def fondo_transparente(mesa_obj=None, activar=True):
    """Render solo de los productos con fondo transparente (para componer sobre la imagen de la IA). La mesa deja de verse
    para la cámara pero sigue rebotando luz y haciendo sombra."""
    bpy.context.scene.render.film_transparent = activar
    bpy.context.scene.render.image_settings.color_mode = "RGBA" if activar else "RGB"
    if mesa_obj is not None:
        mesa_obj.visible_camera = not activar


def renderizar_id(ruta, camara=None):
    """Pase de identificación: un color plano distinto por objeto, sin luz ni sombras ni suavizado. De aquí salen los
    contornos del control de calidad (scripts/control_contornos.py espera <clave>_id.png). Funciona con cualquier motor."""
    sc = bpy.context.scene; sh = sc.display.shading
    guard = (sc.render.engine, sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sc.display.render_aa,
             sc.view_settings.view_transform, sc.render.film_transparent, sc.world.color[:] if sc.world else None)
    try:
        sc.render.engine = "BLENDER_WORKBENCH"; sh.light = "FLAT"; sh.color_type = "RANDOM"
        sh.show_shadows = False; sh.show_cavity = False; sc.display.render_aa = "OFF"
        sc.view_settings.view_transform = "Standard"; sc.render.film_transparent = False
        if sc.world: sc.world.color = (0, 0, 0)
        return renderizar(ruta, camara)
    finally:
        (sc.render.engine, sh.light, sh.color_type, sh.show_shadows, sh.show_cavity, sc.display.render_aa,
         sc.view_settings.view_transform, sc.render.film_transparent, wc) = guard
        if sc.world and wc: sc.world.color = wc
