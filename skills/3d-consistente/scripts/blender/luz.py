# Luz para producto: un sol con dirección y longitud de sombra controladas, o una caja de luz suave.
#   exec(open("<skill>/scripts/blender/luz.py").read())
#   sol(altura=20, desde=270)            # atardecer desde la izquierda: sombras largas hacia la derecha
#   caja_luz(posicion_mm=(-400, -300, 500), tam_mm=400, energia=300)   # luz suave de ventana
# `altura` = grados sobre el horizonte (la sombra mide: alto del objeto / tan(altura)).
# `desde`  = de dónde viene la luz, vista desde arriba: 0 = del fondo, 90 = de la derecha, 180 = de la cámara,
#            270 = de la izquierda.
import bpy, math
from mathutils import Vector

MM = 0.001


def sol(altura=45, desde=270, fuerza=None, color=(1, 0.97, 0.92), nombre="Sol", angulo=1.5):
    """`fuerza` por defecto compensa la altura (1,5 / sin(altura)) para que un sol alto no queme la mesa.
    `angulo` en grados: más grande = sombra con borde más suave."""
    for o in [o for o in bpy.data.objects if o.name == nombre]: bpy.data.objects.remove(o)
    ld = bpy.data.lights.new(nombre, "SUN"); a = math.radians(max(altura, 3))
    ld.energy = fuerza if fuerza is not None else 1.5 / math.sin(a)
    ld.color = color; ld.angle = math.radians(angulo)
    o = bpy.data.objects.new(nombre, ld); bpy.context.scene.collection.objects.link(o)
    d = math.radians(desde)
    # 0 = del fondo (+Y): los rayos van hacia -Y; 90 = de la derecha (+X): hacia -X
    hacia = Vector((-math.sin(d) * math.cos(a), -math.cos(d) * math.cos(a), -math.sin(a)))
    o.rotation_euler = hacia.to_track_quat("-Z", "Y").to_euler()
    return o


def caja_luz(posicion_mm, tam_mm=400, energia=300, mira_mm=(0, 0, 40), color=(1, 1, 1), nombre="CajaLuz"):
    for o in [o for o in bpy.data.objects if o.name == nombre]: bpy.data.objects.remove(o)
    ld = bpy.data.lights.new(nombre, "AREA"); ld.shape = "SQUARE"; ld.size = tam_mm * MM
    ld.energy = energia; ld.color = color
    o = bpy.data.objects.new(nombre, ld); bpy.context.scene.collection.objects.link(o)
    o.location = Vector(posicion_mm) * MM
    o.rotation_euler = (Vector(mira_mm) * MM - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


def fondo_mundo(fuerza=0.3, color=(1, 1, 1)):
    """Relleno suave del mundo: bajo, para que las sombras se lean."""
    w = bpy.context.scene.world; w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (*color, 1); bg.inputs[1].default_value = fuerza
