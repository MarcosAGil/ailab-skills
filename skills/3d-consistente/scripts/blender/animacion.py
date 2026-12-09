# Previs animado para vídeo: ruta de cámara con velocidad constante, temblor de mano y render de la secuencia.
#   exec(open("<skill>/scripts/blender/producto.py").read()); exec(open("<skill>/scripts/blender/camaras.py").read())
#   exec(open("<skill>/scripts/blender/animacion.py").read())
#   cam = ruta_camara("Cam_ruta", [(1, (0, -400, 150), (0, 0, 60)), (73, (300, -250, 120), (0, 0, 60)), (144, (400, 0, 200), (0, 0, 60))], lente=50)
#   temblor(cam, fuerza=1.0)
#   render_secuencia("//renders/previs_video/f_", 1, 144)     # y después ffmpeg (ver references/flujos/05-...)
# Posiciones y puntos de mira en MILÍMETROS. 24 fps. Los fotogramas de cada punto son los tramos del prompt de vídeo.
import bpy, math
from mathutils import Vector

MM = 0.001


def _fcurves(obj):
    """Curvas de animación del objeto en Blender 4.x y 5.x (acciones por capas)."""
    ad = obj.animation_data
    if not ad or not ad.action: return []
    act = ad.action
    if hasattr(act, "fcurves") and len(act.fcurves): return list(act.fcurves)
    out = []
    for capa in getattr(act, "layers", []):
        for tira in capa.strips:
            for cb in getattr(tira, "channelbags", []): out += list(cb.fcurves)
    return out


def lineal(obj):
    """Velocidad constante: con interpolación Bézier la cámara acelera y frena y atraviesa lo que sigue."""
    for fc in _fcurves(obj):
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"


def ruta_camara(nombre, puntos, lente=35, fps=24):
    """Cámara que pasa por `puntos` = [(fotograma, (x, y, z) mm de la cámara, (x, y, z) mm del punto al que mira), ...].
    La mira se anima con un vacío al que la cámara apunta (Track To)."""
    sc = bpy.context.scene; sc.render.fps = fps
    cam = bpy.data.objects.get(nombre)
    if not cam:
        cam = bpy.data.objects.new(nombre, bpy.data.cameras.new(nombre)); sc.collection.objects.link(cam)
    cam.data.sensor_width = 36; cam.data.lens = lente
    objetivo = bpy.data.objects.get(nombre + "_mira")
    if not objetivo:
        objetivo = bpy.data.objects.new(nombre + "_mira", None); sc.collection.objects.link(objetivo)
    for c in [c for c in cam.constraints if c.type == "TRACK_TO"]: cam.constraints.remove(c)
    t = cam.constraints.new("TRACK_TO"); t.target = objetivo; t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
    for f, pos, mira in puntos:
        cam.location = Vector(pos) * MM; cam.keyframe_insert("location", frame=f)
        objetivo.location = Vector(mira) * MM; objetivo.keyframe_insert("location", frame=f)
    lineal(cam); lineal(objetivo)
    sc.frame_start, sc.frame_end = puntos[0][0], puntos[-1][0]; sc.camera = cam
    return cam


def _ruido(obj, fuerza_m, escala, fase=0.0):
    for fc in _fcurves(obj):
        if fc.data_path != "location": continue
        for m in [m for m in fc.modifiers if m.type == "NOISE"]: fc.modifiers.remove(m)
        n = fc.modifiers.new("NOISE"); n.scale = escala; n.phase = fase + fc.array_index * 7.3; n.strength = fuerza_m


def temblor(cam, fuerza=1.0, escala=12.0, pos_mm=0.8, mira_mm=6.0):
    """Temblor de cámara en mano. Como la cámara apunta con Track To, el giro tiembla moviendo el punto de mira
    (mira_mm) y la posición tiembla un poco (pos_mm). fuerza 0 = nada, 1 = suave, 2 = el doble. Para reforzarlo en
    un tramo, activa 'Restrict Frame Range' en el modificador de ruido de esa curva."""
    _ruido(cam, fuerza * pos_mm * MM, escala)
    objetivo = bpy.data.objects.get(cam.name + "_mira")
    if objetivo: _ruido(objetivo, fuerza * mira_mm * MM, escala, fase=3.1)
    return cam


def render_secuencia(prefijo, inicio=None, fin=None):
    """Renderiza los fotogramas a PNG (<prefijo>0001.png...). Lanza el vídeo con ffmpeg después (-framerate 24)."""
    import os
    sc = bpy.context.scene; d = bpy.path.abspath(prefijo); os.makedirs(os.path.dirname(d), exist_ok=True)
    if inicio is not None: sc.frame_start = inicio
    if fin is not None: sc.frame_end = fin
    sc.render.filepath = d; sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
    return d
