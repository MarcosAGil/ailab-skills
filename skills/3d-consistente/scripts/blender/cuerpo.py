# Maniquí de bloques con medidas medias reales, para fijar la proporción producto-cuerpo (cabeza, cuello, torso, brazo, mano).
# No tiene que parecerse a nadie: da el TAMAÑO y la POSICIÓN. La cara, el pelo y la piel los pone la IA con la foto de la persona.
#
#   exec(open("<skill>/scripts/blender/producto.py").read()); exec(open("<skill>/scripts/blender/cuerpo.py").read())
#   c = col("Cuerpo")
#   m = busto_con_mano("Modelo", c, mano_en=(120, -140, 1330), altura_ojos=1560)
#
# Medidas medias usadas (mm): altura 1670, cabeza 230 x 150 x 190, mano 180 de largo y 80 de palma, brazo 300 + 250.
# Todas se pueden cambiar con los parámetros. Los colores planos son el código de colores del previs.
import bpy, math
from math import radians
from mathutils import Vector

MM = 0.001
COLORES = dict(piel=(0.95, 0.80, 0.15), pelo=(0.10, 0.15, 0.70), ropa=(0.15, 0.65, 0.25))


def miembro(nombre, a_mm, b_mm, r_a, r_b, rgb, coleccion):
    """Cápsula entre dos puntos (mm) con radios distintos en cada extremo: brazo, antebrazo, cuello, dedo."""
    a, b = Vector(a_mm), Vector(b_mm); largo = (b - a).length
    o = loft(nombre, [dict(z=0, w=r_a * 2, d=r_a * 2, n=2), dict(z=largo * 0.05, w=r_a * 2.1, d=r_a * 2.1, n=2),
                      dict(z=largo * 0.95, w=r_b * 2.1, d=r_b * 2.1, n=2), dict(z=largo, w=r_b * 2, d=r_b * 2, n=2)],
             rgb, coleccion, tuple(a), pasos=24)
    o.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    return o


def cabeza(nombre, centro_base_mm, coleccion, alto=230, ancho=150, fondo=190, rgb=None, pelo=True):
    """Cabeza ovalada con el origen en la barbilla. Lleva un bloque de pelo opcional (otro color)."""
    x, y, z = centro_base_mm
    h = loft(nombre, [dict(z=0, w=ancho * 0.45, d=fondo * 0.55, n=2), dict(z=alto * 0.15, w=ancho * 0.8, d=fondo * 0.85, n=2),
                      dict(z=alto * 0.5, w=ancho, d=fondo, n=2), dict(z=alto * 0.85, w=ancho * 0.85, d=fondo * 0.9, n=2),
                      dict(z=alto, w=ancho * 0.45, d=fondo * 0.5, n=2)], rgb or COLORES["piel"], coleccion, (x, y, z), pasos=32)
    objs = [h]
    if pelo:
        p = loft(nombre + "_pelo", [dict(z=alto * 0.55, w=ancho * 1.04, d=fondo * 1.04, n=2), dict(z=alto * 0.85, w=ancho * 0.9, d=fondo * 0.95, n=2),
                                    dict(z=alto * 1.03, w=ancho * 0.5, d=fondo * 0.55, n=2)], COLORES["pelo"], coleccion, (x, y + fondo * 0.04, z), pasos=32)
        objs.append(p)
    return objs


def brazo_dos_huesos(hombro_mm, muneca_mm, sup=300, inf=250, polo=(0, 0, -1)):
    """Codo de un brazo con dos tramos de longitud fija (cinemática de dos huesos). `polo` = hacia dónde apunta el codo."""
    S, W = Vector(hombro_mm), Vector(muneca_mm); d = (W - S).length
    d = min(d, sup + inf - 1.0); dirv = (W - S).normalized(); W = S + dirv * d
    a = (sup ** 2 - inf ** 2 + d ** 2) / (2 * d); h = math.sqrt(max(sup ** 2 - a ** 2, 0.0))
    p = Vector(polo); p = (p - dirv * p.dot(dirv)).normalized()
    return S + dirv * a + p * h, W


def mano(nombre, pos_mm, rot_deg, coleccion, lado="derecha", curvatura=(25, 40, 30), pulgar=25, largo=180, ancho_palma=80,
         rgb=None):
    """Mano de bloques. Origen en la muñeca; los dedos apuntan a +Z local, la palma mira a -Y local, el pulgar a +X
    (derecha) o -X (izquierda). `curvatura` = grados que se doblan las tres falanges (0 = dedos estirados) y
    `pulgar` = grados que se cierra. rot_deg = (x, y, z) para colocarla en el espacio."""
    rgb = rgb or COLORES["piel"]
    raiz = bpy.data.objects.new(nombre, None); raiz.empty_display_size = 0.02; coleccion.objects.link(raiz)
    raiz.location = Vector(pos_mm) * MM; raiz.rotation_euler = [radians(a) for a in rot_deg]
    s = largo / 180.0
    palma = loft(nombre + "_palma", [dict(z=0, w=ancho_palma * 0.8, d=26, n=5), dict(z=90 * s, w=ancho_palma, d=22, n=5)],
                 rgb, coleccion, (0, 0, 0)); palma.parent = raiz
    signo = 1 if lado == "derecha" else -1
    largos = {"indice": (45, 26, 21), "medio": (50, 30, 22), "anular": (46, 28, 21), "menique": (36, 20, 18)}
    xs = {"indice": 30, "medio": 10, "anular": -10, "menique": -28}
    for nom, (l1, l2, l3) in largos.items():
        padre, z0, x = raiz, 90 * s, xs[nom] * signo * (ancho_palma / 80.0)
        for i, (lg, ang) in enumerate(zip((l1, l2, l3), curvatura)):
            piv = bpy.data.objects.new(f"{nombre}_{nom}_a{i}", None); piv.empty_display_size = 0.005
            coleccion.objects.link(piv); piv.parent = padre
            piv.location = Vector((x if i == 0 else 0, 0, z0)) * MM; piv.rotation_euler[0] = radians(ang)
            ancho = (16 if nom != "menique" else 13) * (1 - 0.08 * i)
            seg = loft(f"{nombre}_{nom}_{i}", [dict(z=0, w=ancho, d=ancho * 0.9, n=2), dict(z=lg * s, w=ancho * 0.9, d=ancho * 0.8, n=2)],
                       rgb, coleccion, (0, 0, 0), pasos=16); seg.parent = piv
            padre, z0 = piv, lg * s
    padre, z0 = raiz, 20 * s
    for i, (lg, ang) in enumerate(((38, pulgar), (30, pulgar * 0.6))):
        piv = bpy.data.objects.new(f"{nombre}_pulgar_a{i}", None); piv.empty_display_size = 0.005
        coleccion.objects.link(piv); piv.parent = padre
        piv.location = Vector((38 * signo * (ancho_palma / 80.0) if i == 0 else 0, -4 if i == 0 else 0, z0)) * MM
        piv.rotation_euler = (radians(-ang * 0.5), radians(-35 * signo if i == 0 else 0), radians(-20 * signo if i == 0 else 0))
        seg = loft(f"{nombre}_pulgar_{i}", [dict(z=0, w=19, d=18, n=2), dict(z=lg * s, w=17, d=16, n=2)], rgb, coleccion, (0, 0, 0), pasos=16)
        seg.parent = piv; padre, z0 = piv, lg * s
    return raiz


def busto_con_mano(nombre, coleccion, mano_en, altura_ojos=1560, hombros=(0, 0), ancho_hombros=400, lado="derecha",
                   rot_mano=(-80, 10, 150), curvatura=(25, 40, 30), polo=(0.4, -0.3, -1)):
    """Cabeza, cuello, torso, brazo y mano. `mano_en` = (x, y, z) mm donde queda la muñeca; el resto se calcula con las
    longitudes reales del brazo. Devuelve la lista de raíces para encuadrarlas y apoyarlas en la escena."""
    x0, y0 = hombros; piel = COLORES["piel"]; ropa = COLORES["ropa"]
    z_menton = altura_ojos - 120
    objs = cabeza(nombre + "_cabeza", (x0, y0, z_menton), coleccion)
    objs.append(miembro(nombre + "_cuello", (x0, y0 + 10, z_menton - 90), (x0, y0 + 10, z_menton + 10), 55, 50, piel, coleccion))
    torso = loft(nombre + "_torso", [dict(z=z_menton - 520, w=ancho_hombros * 0.8, d=210, n=4), dict(z=z_menton - 150, w=ancho_hombros, d=230, n=4),
                                     dict(z=z_menton - 80, w=ancho_hombros * 0.5, d=140, n=4)], ropa, coleccion, (x0, y0 + 20, 0), pasos=32)
    objs.append(torso)
    signo = 1 if lado == "derecha" else -1
    hombro = (x0 + signo * ancho_hombros / 2, y0 + 20, z_menton - 130)
    codo, muneca = brazo_dos_huesos(hombro, mano_en, polo=polo)
    objs.append(miembro(nombre + "_brazo", hombro, tuple(codo), 48, 40, ropa, coleccion))
    objs.append(miembro(nombre + "_antebrazo", tuple(codo), tuple(muneca), 38, 30, piel, coleccion))
    objs.append(mano(nombre + "_mano", tuple(muneca), rot_mano, coleccion, lado, curvatura))
    return objs


def sujetar(producto, mano_raiz, pos_local_mm=(0, -30, 55), rot_local_deg=(0, 0, 0)):
    """Cuelga el producto de la mano para que se mueva con ella. La posición se da en el sistema de la mano
    (X hacia el pulgar, -Y hacia donde mira la palma, Z hacia las puntas de los dedos). Ajusta hasta que los dedos
    abracen el lateral del producto y mira el render antes de seguir."""
    producto.parent = mano_raiz; producto.matrix_parent_inverse.identity()
    producto.location = Vector(pos_local_mm) * MM
    producto.rotation_euler = [radians(a) for a in rot_local_deg]
    return producto
