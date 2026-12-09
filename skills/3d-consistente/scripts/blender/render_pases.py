# Renderiza cada cámara de la escena: el render limpio (la "Image 1" que se manda a la IA) y su pase de identificación (un color
# plano por objeto, para el control de contornos). Aplica los estados por vista de estado_vista.py solo mientras renderiza esa vista.
#
#   exec(open("<skill>/scripts/blender/producto.py").read()); exec(open("<skill>/scripts/blender/estado_vista.py").read())
#   CARPETA = "/ruta/absoluta/proyecto/renders"                       # donde se guardan <clave>_color.png y <clave>_id.png
#   CAMS = [("01", "Cam_01_general"), ("02", "Cam_02_tres_cuartos")]   # (clave, nombre de la cámara). Vacío = todas
#   exec(open("<skill>/scripts/blender/render_pases.py").read())
#
# Usa la resolución y el motor que tenga la escena (ponla en la proporción que pedirás al modelo). Si hay una colección "Regla",
# se oculta en el render limpio. Si tarda más que el límite del MCP, renderiza por tandas (CAMS más corto) o en segundo plano.
import bpy, os, json

try: CARPETA
except NameError: CARPETA = "//renders"
try: CAMS
except NameError: CAMS = []
try: PASES
except NameError: PASES = ["color", "id"]

sc = bpy.context.scene
if not CAMS:
    CAMS = [(o.name, o.name) for o in sorted(bpy.data.objects, key=lambda o: o.name) if o.type == "CAMERA" and not o.name.endswith("_mira")]
destino = bpy.path.abspath(CARPETA); os.makedirs(destino, exist_ok=True)
regla = bpy.data.collections.get("Regla")
regla_antes = {o.name: o.hide_render for o in regla.all_objects} if regla else {}
try:
    if regla:
        for o in list(regla.all_objects): o.hide_render = True
    for clave, cam in CAMS:
        tok = aplicar_estado(clave) if "aplicar_estado" in globals() else None
        try:
            if "color" in PASES: renderizar(f"{destino}/{clave}_color.png", cam)
            if "id" in PASES: renderizar_id(f"{destino}/{clave}_id.png", cam)
        finally:
            if tok: restaurar(tok)
finally:
    if regla:
        for n, h in regla_antes.items(): bpy.data.objects[n].hide_render = h
print("Pases guardados en", destino, "·", [k for k, _ in CAMS])
