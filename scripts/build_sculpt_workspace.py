"""Generate an original FormForge sculpt workspace from Blender's factory layout.

Run: blender -b --factory-startup --python scripts/build_sculpt_workspace.py
Only a workspace/screen is written. No objects, scenes, brushes or external
assets are included.
"""
from pathlib import Path
import bpy

OUTPUT = Path(__file__).resolve().parents[1] / "extension" / "applications" / "zbrush" / "ui" / "sculpt_workspace.blend"

assert bpy.app.version >= (5, 2, 0)
workspace = bpy.data.workspaces["Sculpting"]
workspace.name = "FormForge Sculpt"
workspace["formforge_sculpt_workspace_version"] = 1
# The profile controller enters Sculpt mode only when a mesh is selected.
workspace.object_mode = "OBJECT"
for screen in workspace.screens:
    screen.name = "FormForge Sculpt"
    for area in screen.areas:
        if area.type == "VIEW_3D":
            view = area.spaces.active
            view.show_region_toolbar = True
            view.show_region_tool_header = True
            view.show_region_ui = True
            # The factory Sculpting layout already has the native brush asset shelf.
            view.shading.type = "SOLID"
            view.shading.light = "MATCAP"
            view.shading.studio_light = "clay_warm.exr"
            view.shading.background_type = "WORLD"
            view.overlay.show_floor = False
            view.overlay.show_axis_x = False
            view.overlay.show_axis_y = False
            view.overlay.show_extras = False
            view.overlay.show_stats = True
        elif area.type == "PROPERTIES":
            area.spaces.active.context = "TOOL"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
bpy.data.libraries.write(str(OUTPUT), {workspace}, compress=True)
print("WORKSPACE TEMPLATE:", OUTPUT, OUTPUT.stat().st_size)
