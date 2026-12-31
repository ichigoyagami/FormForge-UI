"""Blender 5.3 headless regression test, run in a disposable factory-startup session."""
import sys
from pathlib import Path
import bpy
import addon_utils

args=sys.argv[sys.argv.index("--")+1:]
folder=Path(args[0]).resolve()
sys.path.insert(0,str(folder.parent))
assert bpy.app.version[:2] == (5,3), bpy.app.version
errors=[]
mod=addon_utils.enable(folder.name, default_set=True, handle_error=lambda e: errors.append(str(e)))
assert mod, errors
print("CORE REGISTERED",mod.ADDON_VERSION, flush=True)
engine=mod.maya_workflow_kit.switch
if "--append-layout" in args:
    assert not mod._set_maya_engine_enabled(True,layout=False)
    window=bpy.context.window
    with bpy.data.libraries.load(engine._template_blend()) as (source,destination):
        assert "General" in source.workspaces
    workspace=engine.enter_layout(window)
    assert workspace is not None and engine.is_maya_workspace(workspace)
    print("MAYA WORKSPACE APPENDED AND MARKED",workspace.name,flush=True)
    # Workspace activation is deferred to a graphical event loop, which this
    # background test cannot exercise.
else:
    assert mod.draw_profile_selector in bpy.types.VIEW3D_HT_header._dyn_ui_initialize()
    assert mod.draw_shelf in bpy.types.VIEW3D_HT_tool_header._dyn_ui_initialize()
    assert mod.draw_zbrush_menus in bpy.types.VIEW3D_MT_editor_menus._dyn_ui_initialize()
    assert bpy.types.FORGE_PT_profiles.is_registered
    assert len(mod._PROFILE_KEYMAPS)==1
    assert mod.maya_workflow_kit.ui.own_draw.own_index("VIEW3D_HT_header") is not None
    print("SELECTOR AND NATIVE HEADER OK", flush=True)
    for profile in ("MAYA","BLENDER","ZBRUSH","MARVELOUS","MAYA","BLENDER","MARVELOUS","ZBRUSH","BLENDER"):
        bpy.context.scene.formforge_ui_profile=profile
        mod._apply_profile_keymaps(profile)
        assert not mod._set_maya_engine_enabled(profile=="MAYA",layout=False)
        assert mod._maya_engine_ready() == (profile=="MAYA")
        assert mod.draw_profile_selector in bpy.types.VIEW3D_HT_header._dyn_ui_initialize()
        assert bpy.types.FORGE_PT_profiles.is_registered
        assert all(item.active==(profile=="ZBRUSH") for _,item in mod.sculpt._SCULPT_KEYMAPS)
        assert mod.FORGE_PT_cloth_workflow.poll(bpy.context) == (profile == "MARVELOUS")
        assert mod.FORGE_PT_sculptforge_bridge.poll(bpy.context) == (profile == "ZBRUSH")
        print("PROFILE",profile,"ENGINE",mod._maya_engine_ready(),"SELECTOR",True,flush=True)
    assert mod._registered_operator("ac9_cloth_sim.work_screen") is None
    assert mod._registered_operator("sculptforge.send") is None
    assert bpy.ops.formforge.switch_ui_profile(profile="MARVELOUS") == {"FINISHED"}
    assert mod._profile_request[0] == "MARVELOUS"
    assert bpy.ops.formforge.switch_ui_profile(profile="MAYA") == {"FINISHED"}
    assert bpy.app.timers.is_registered(mod._sync_profile_engine)
    assert mod._profile_request[0]=="MAYA"
    assert bpy.ops.formforge.switch_ui_profile(profile="ZBRUSH") == {"FINISHED"}
    assert mod._profile_request[0]=="ZBRUSH"
    addon_utils.disable(folder.name,default_set=True,handle_error=lambda e: errors.append(str(e)))
    assert not errors,errors
    assert mod.draw_profile_selector not in bpy.types.VIEW3D_HT_header._dyn_ui_initialize()
    assert not bpy.app.timers.is_registered(mod._sync_profile_engine)
    assert not mod._PROFILE_KEYMAPS
    print("DISABLED CLEANLY",flush=True)
