"""Headless API smoke test against the supplied AC9 and SculptForge sources."""
import sys
from pathlib import Path

import addon_utils
import bpy

args = sys.argv[sys.argv.index("--")+1:]
for folder in args:
    sys.path.insert(0, str(Path(folder).resolve().parent))

def enable(name):
    errors = []
    m = addon_utils.enable(name, default_set=True, handle_error=lambda exc: errors.append(str(exc)))
    assert m is not None, (name, errors)
    return m

formforge = enable("formforge_ui")
bridge = enable("sculptforge_bridge")
assert formforge._registered_operator("sculptforge.send") is not None
assert formforge._registered_operator("sculptforge.receive") is not None
assert formforge._bridge_preferences(bpy.context) is not None
print("SCULPTFORGE BRIDGE REGISTERED", flush=True)
ac9 = enable("ac9_cloth_sim")
for name in ("work_screen", "add_avatar", "new_pattern", "import_dxf", "export_dxf"):
    assert formforge._registered_operator("ac9_cloth_sim." + name) is not None, name
print("AC9 OPERATORS REGISTERED", flush=True)

# The background runtime cannot switch the displayed workspace, but the real
# upstream Work Screen can append its template in a disposable scene.
window = bpy.context.window
assert formforge._open_cloth_workspace(bpy.context, allow_create=False) == "Select Marvelous Designer to open the AC9 work screen"
assert formforge._open_cloth_workspace(bpy.context) is None
ws = formforge._cloth_workspace()
assert ws is not None and formforge._is_cloth_workspace(ws)
assert ws.get(formforge._CLOTH_PREVIOUS_KEY)
assert bpy.context.scene.ac9_cloth_sim.pattern_tools
print("AC9 REAL WORKSPACE APPENDED", ws.name, flush=True)
count = len(bpy.data.workspaces)
assert formforge._open_cloth_workspace(bpy.context) is None
assert len(bpy.data.workspaces) == count
print("AC9 WORKSPACE REUSED", flush=True)

for profile in ("MARVELOUS", "MAYA", "BLENDER", "ZBRUSH", "MARVELOUS"):
    bpy.context.scene.formforge_ui_profile = profile
    formforge._apply_profile_keymaps(profile)
    assert not formforge._set_maya_engine_enabled(profile == "MAYA", layout=False)
    assert formforge._maya_engine_ready() == (profile == "MAYA")
    assert formforge._registered_operator("sculptforge.send") is not None
    assert formforge._registered_operator("ac9_cloth_sim.work_screen") is not None
    print("COMPANION COEXISTENCE", profile, flush=True)
for name in ("formforge_ui", "ac9_cloth_sim", "sculptforge_bridge"):
    errors = []
    addon_utils.disable(name, default_set=True, handle_error=lambda exc: errors.append(str(exc)))
    assert not errors, (name, errors)
print("COMPANIONS DISABLED", flush=True)
