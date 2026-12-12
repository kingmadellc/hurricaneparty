"""Run inside Blender with --factory-startup, using a disposable output directory."""
import bpy
import json
from pathlib import Path
import sys

out = Path(sys.argv[sys.argv.index("--") + 1])
bpy.ops.wm.read_factory_settings(use_empty=True)
for name, size in [("Marker", 1), ("Marker_LOD1", 1), ("UCX_Marker_00", 1)]:
    bpy.ops.mesh.primitive_cube_add(size=size)
    bpy.context.object.name = name
bpy.ops.wm.save_as_mainfile(filepath=str(out / "marker.blend"))
path = str(out / "marker.fbx")
bpy.ops.export_scene.fbx(filepath=path, axis_forward="-Y", axis_up="Z", bake_anim=False)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=path)
report = {}
for name in ("Marker", "Marker_LOD1", "UCX_Marker_00"):
    obj = bpy.data.objects[name]
    if (max(abs(v-1) for v in obj.dimensions) > .001 or obj.location.length > .001
            or len(obj.data.polygons) != 6 or not obj.data.uv_layers
            or any(p.normal.dot(p.center) <= 0 for p in obj.data.polygons)):
        raise ValueError(name)
    report[name] = list(obj.dimensions)
(out / "marker.json").write_text(json.dumps(report))
