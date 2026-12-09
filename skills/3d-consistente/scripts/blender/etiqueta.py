# Pone una etiqueta, logo o gráfica REAL sobre un producto, en la posición y con los márgenes de la foto del producto.
# Sirve para cualquier producto: la etiqueta se coloca por medidas (mm) desde el origen del objeto (centro de su base),
# no por ojo. Necesita Cycles para verse (en el previs de Workbench solo se ve el color plano).
#
#   exec(open("<skill>/scripts/blender/etiqueta.py").read())
#   etiqueta(bote, "texturas/etiqueta_frontal.png", ancho_mm=34, alto_mm=48, centro_z_mm=35)             # cara plana
#   etiqueta(bote, "texturas/etiqueta_envolvente.png", ancho_mm=70, alto_mm=40, centro_z_mm=30,
#            forma="cilindrica", radio_mm=22)                                                           # bote redondo
#
# Cómo sacar las cuatro cifras de la foto del producto: ver references/flujos/03-etiqueta-fiel.md.
# La imagen de la etiqueta debe estar ENDEREZADA (de frente, sin perspectiva): scripts/etiqueta_desde_foto.py.
import bpy, math

MM = 0.001


def etiqueta(obj, imagen, ancho_mm, alto_mm, centro_z_mm, centro_x_mm=0.0, forma="plana", radio_mm=None,
             lado="frente", rugosidad=0.35):
    """Proyecta `imagen` sobre `obj` en un rectángulo de ancho x alto (mm) centrado en (centro_x, centro_z).
    forma="plana": proyección recta (cajas, tubos aplanados, frentes planos).
    forma="cilindrica": la etiqueta envuelve el bote; ancho_mm es el largo del arco y radio_mm el radio del cilindro.
    lado = la cara del producto que se ve, nombrada como se ve en pantalla con la cámara por defecto (que mira desde -Y):
    "frente" (la que mira a cámara), "atras", "izquierda" (la que queda a la izquierda de la pantalla) o "derecha".
    centro_x_mm: en forma plana, desplazamiento horizontal; en cilíndrica se convierte en un giro alrededor del bote."""
    if forma == "cilindrica":
        if not radio_mm: raise ValueError("forma='cilindrica' necesita radio_mm")
        if ancho_mm > math.pi * radio_mm * 0.98:
            raise ValueError(f"La etiqueta mide {ancho_mm} mm de arco y media vuelta del bote son {math.pi * radio_mm:.1f} mm: "
                             "no cabe en una sola cara. Parte la etiqueta o usa forma='plana' si es plana.")
    m = obj.active_material or obj.data.materials[0]
    m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    bs = next(n for n in N if n.type == "BSDF_PRINCIPLED")
    base_antes = [l for l in bs.inputs["Base Color"].links]
    color_base = bs.inputs["Base Color"].default_value[:]

    def nodo(tipo, **kw):
        n = N.new(tipo)
        for k, v in kw.items(): setattr(n, k, v)
        return n

    def mat_(op, a=None, b=None, clamp=False):
        n = nodo("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L.new(v, n.inputs[i])
        return n.outputs[0]

    tc = nodo("ShaderNodeTexCoord"); sep = nodo("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    x, y, z = sep.outputs[0], sep.outputs[1], sep.outputs[2]
    # lado: rota qué ejes forman "horizontal" y cuál es la profundidad (frente = -Y)
    if lado == "frente":   h, prof = x, mat_("MULTIPLY", y, -1.0)
    elif lado == "atras":  h, prof = mat_("MULTIPLY", x, -1.0), y
    elif lado == "izquierda": h, prof = mat_("MULTIPLY", y, -1.0), mat_("MULTIPLY", x, -1.0)   # cara de -X
    else:                     h, prof = y, x                                                   # "derecha": cara de +X
    cara = mat_("GREATER_THAN", prof, 0.0)                       # 1 solo en la mitad que mira a la cámara
    if forma == "cilindrica":
        theta = mat_("SUBTRACT", mat_("ARCTAN2", h, prof), centro_x_mm / radio_mm)   # 0 al frente, ± hacia los lados
        u = mat_("ADD", mat_("DIVIDE", mat_("MULTIPLY", theta, radio_mm * MM), ancho_mm * MM), 0.5)
    else:
        u = mat_("ADD", mat_("DIVIDE", mat_("SUBTRACT", h, centro_x_mm * MM), ancho_mm * MM), 0.5)
    v = mat_("ADD", mat_("DIVIDE", mat_("SUBTRACT", z, centro_z_mm * MM), alto_mm * MM), 0.5)
    dentro = mat_("MULTIPLY", mat_("MULTIPLY", mat_("GREATER_THAN", u, 0.0), mat_("LESS_THAN", u, 1.0)),
                  mat_("MULTIPLY", mat_("GREATER_THAN", v, 0.0), mat_("LESS_THAN", v, 1.0)))
    mascara = mat_("MULTIPLY", dentro, cara)
    comb = nodo("ShaderNodeCombineXYZ"); L.new(u, comb.inputs[0]); L.new(v, comb.inputs[1])
    tex = nodo("ShaderNodeTexImage", extension="CLIP", interpolation="Cubic")
    tex.image = bpy.data.images.load(imagen, check_existing=True); tex.image.colorspace_settings.name = "sRGB"
    L.new(comb.outputs[0], tex.inputs["Vector"])
    fac = mat_("MULTIPLY", mascara, tex.outputs["Alpha"])
    mix = nodo("ShaderNodeMixRGB"); mix.blend_type = "MIX"
    L.new(fac, mix.inputs[0])
    if base_antes: L.new(base_antes[0].from_socket, mix.inputs[1])
    else: mix.inputs[1].default_value = color_base
    L.new(tex.outputs["Color"], mix.inputs[2]); L.new(mix.outputs[0], bs.inputs["Base Color"])
    bs.inputs["Roughness"].default_value = rugosidad
    return mix


def quitar_etiquetas(obj):
    """Devuelve el color plano del objeto (borra los nodos de etiqueta)."""
    from bpy import data
    m = obj.active_material; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type not in ("BSDF_PRINCIPLED", "OUTPUT_MATERIAL"): nt.nodes.remove(n)
