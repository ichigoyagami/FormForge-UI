"""Blender 5.3 headless checks for the original Sculpt Studio workspace.

The displayed workspace switch requires a graphical event loop; the test
appends the template and uses a disposable marked native workspace to verify
actual UI dispatchers and brush activation.
"""
import sys
from pathlib import Path
import bpy
import addon_utils
import tempfile
from types import SimpleNamespace

folder = Path(sys.argv[sys.argv.index("--")+1]).resolve()
sys.path.insert(0, str(folder.parent))
errors = []
mod = addon_utils.enable(folder.name, default_set=True, handle_error=lambda exc: errors.append(str(exc)))
assert mod, errors
assert mod.ADDON_VERSION == "0.97.0"
context = bpy.context
initial_scene = context.scene
initial_objects = set(bpy.data.objects)
initial_workspaces = len(bpy.data.workspaces)
native = context.window.workspace
ws = mod._open_sculpt_workspace(context)
assert ws is not None and mod._is_sculpt_workspace(ws)
assert ws.get(mod._SCULPT_PREVIOUS_KEY) == native.name
assert not mod._native_workspace(ws)
assert len(bpy.data.workspaces) == initial_workspaces + 1
assert context.scene == initial_scene and set(bpy.data.objects) == initial_objects
assert mod._open_sculpt_workspace(context) == ws
assert len(bpy.data.workspaces) == initial_workspaces + 1
areas = {a.type: a for a in ws.screens[0].areas}
assert {"VIEW_3D", "PROPERTIES", "OUTLINER"} <= set(areas)
view = areas["VIEW_3D"].spaces.active
assert view.show_region_toolbar and view.show_region_tool_header and view.show_region_ui
assert view.show_region_asset_shelf
assert view.shading.light == "MATCAP" and view.shading.studio_light == "clay_warm.exr"
assert areas["PROPERTIES"].spaces.active.context == "TOOL"
print("SCULPT TEMPLATE APPENDED, REUSED, SCENE AND OBJECTS UNCHANGED", flush=True)

# Background Blender cannot activate an appended workspace. Mark only the
# currently displayed disposable workspace for real operator/poll testing.
native[mod._SCULPT_WS_MARK] = 1
context.scene.formforge_ui_profile = "ZBRUSH"
mod._apply_profile_keymaps("ZBRUSH")
a = next(a for a in context.screen.areas if a.type == "VIEW_3D")
r = next(r for r in a.regions if r.type == "WINDOW")
p = next(a for a in context.screen.areas if a.type == "PROPERTIES")
pr = next(r for r in p.regions if r.type == "WINDOW")
with context.temp_override(area=a, region=r):
    assert mod.FORGE_PT_sculpt_brush_deck.poll(context)
    assert bpy.ops.formforge.sculpt_enter() == {"FINISHED"}
    assert context.mode == "SCULPT"
    for identifier, name in mod.sculpt.SCULPT_BRUSH_ASSETS.items():
        assert bpy.ops.formforge.sculpt_brush(tool=identifier) == {"FINISHED"}, identifier
        assert context.tool_settings.sculpt.brush.name == name, (identifier, context.tool_settings.sculpt.brush.name)
    assert bpy.ops.formforge.sculpt_brush(tool="builtin_brush.Clay Strips") == {"FINISHED"}
    previous = mod.sculpt._capture_sculpt_asset(context)
    tool = mod.sculpt._active_sculpt_tool_id(context)
    assert mod.sculpt._set_native_zbrush_tool("SMOOTH", context)
    assert context.tool_settings.sculpt.brush.name == "Smooth"
    assert mod.sculpt._restore_sculpt_selection(tool, previous, context)
    assert context.tool_settings.sculpt.brush.name == "Clay Strips"
    assert mod.sculpt._set_native_zbrush_tool("MASK", context)
    assert context.tool_settings.sculpt.brush.name == "Mask"
    assert mod.sculpt._restore_sculpt_selection(tool, previous, context)
    assert context.tool_settings.sculpt.brush.name == "Clay Strips"
print("ALL 18 BRUSH ASSETS, MASK AND SMOOTH RESTORATION PASSED", flush=True)

with context.temp_override(area=p, region=pr):
    for cls in (mod.FORGE_PT_sculpt_dock_subtools, mod.FORGE_PT_sculpt_dock_geometry,
                mod.FORGE_PT_sculpt_dock_mask, mod.FORGE_PT_sculpt_dock_display,
                mod.FORGE_PT_sculpt_dock_exchange):
        assert cls.poll(context), cls
    assert not mod.FORGE_PT_sculpt_brush_deck.poll(context)
    # Validate all draw-time operator identifiers, icons and RNA property names
    # without pretending to render the actual native UI in background mode.
    icons = set(bpy.types.UILayout.bl_rna.functions["operator"].parameters["icon"].enum_items.keys())
    class CheckedLayout:
        def row(self, **kw): return CheckedLayout()
        def column(self, **kw): return CheckedLayout()
        def box(self, **kw): return CheckedLayout()
        def grid_flow(self, **kw): return CheckedLayout()
        def separator(self, **kw): pass
        def label(self, **kw):
            assert kw.get("icon", "NONE") in icons
        def prop(self, data, prop, **kw):
            assert prop in data.bl_rna.properties, (data, prop)
        def template_icon_view(self, data, prop, **kw):
            assert prop in data.bl_rna.properties
        def operator(self, identifier, **kw):
            assert mod._registered_operator(identifier) is not None, identifier
            assert kw.get("icon", "NONE") in icons
            return SimpleNamespace()
    for cls in (mod.FORGE_PT_sculpt_dock_subtools, mod.FORGE_PT_sculpt_dock_geometry,
                mod.FORGE_PT_sculpt_dock_mask, mod.FORGE_PT_sculpt_dock_display,
                mod.FORGE_PT_sculpt_dock_exchange):
        cls.draw(SimpleNamespace(layout=CheckedLayout()), context)
    print("DOCK PANEL RNA/OPERATOR/ICON CHECK PASSED", flush=True)
    assert bpy.ops.formforge.sculpt_dock_action(command="MULTI_ADD") == {"FINISHED"}
    assert bpy.ops.formforge.sculpt_dock_action(command="DIVIDE") == {"FINISHED"}
    modifier = mod.sculpt._multires_modifier(context.active_object)
    assert modifier.total_levels == 1
    assert bpy.ops.formforge.sculpt_dock_action(command="LOWER") == {"FINISHED"}
    assert modifier.sculpt_levels == 0
    assert bpy.ops.formforge.sculpt_dock_action(command="HIGHER") == {"FINISHED"}
    assert modifier.sculpt_levels == 1
    # Blender 5.3's native mask flood-fill crashes in factory-startup
    # background mode; ensure our viewport-only guard prevents that crash.
    assert bpy.ops.formforge.sculpt_dock_action(command="MASK_CLEAR") == {"CANCELLED"}
    print("RIGHT DOCK OPERATOR DISPATCH, MULTIRES AND HEADLESS MASK GUARD PASSED", flush=True)

with tempfile.TemporaryDirectory() as tmp:
    # A tiny generated image only for exercising Blender's reference import.
    file = Path(tmp) / "test_reference.png"
    image = bpy.data.images.new("TestReferenceImage", 8, 8)
    image.filepath_raw = str(file)
    image.file_format = "PNG"
    image.save()
    source = context.active_object
    with context.temp_override(area=a, region=r):
        assert bpy.ops.formforge.sculpt_reference_image(filepath=str(file)) == {"FINISHED"}
        ref = context.scene.formforge_sculpt_reference
        assert ref.type == "EMPTY" and ref.empty_display_type == "IMAGE"
        assert ref.data is not None and abs(ref.color[3] - 0.5) < 0.001
        assert context.active_object == source
        assert context.mode == "SCULPT"
    print("REFERENCE IMAGE IMPORT PASSED", flush=True)

# Restore the disposable workspace marker and verify panels do not leak into
# other profiles, and all original profile IDs remain registered.
del native[mod._SCULPT_WS_MARK]
for profile in ("BLENDER", "MAYA", "MARVELOUS"):
    context.scene.formforge_ui_profile = profile
    with context.temp_override(area=p, region=pr):
        assert not mod.FORGE_PT_sculpt_dock_geometry.poll(context)
    mod._apply_profile_keymaps(profile)
    assert not mod._set_maya_engine_enabled(profile == "MAYA", layout=False)
    assert mod._maya_engine_ready() == (profile == "MAYA")
    assert all(not item.active for _,item in mod.sculpt._SCULPT_KEYMAPS)
    print("SCULPT DOCK ISOLATED FROM", profile, flush=True)

addon_utils.disable(folder.name, default_set=True, handle_error=lambda exc: errors.append(str(exc)))
assert not errors, errors
assert not hasattr(bpy.types.Scene, "formforge_sculpt_reference")
print("SCULPT WORKSPACE TEST PASSED", flush=True)
