"""Static checks for the installable FormForge extension. No Blender GUI needed."""
import argparse
import ast
from pathlib import Path
import tomllib
import zipfile

def verify(archive, upstream=None, baseline=None):
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        names=set(z.namelist())
        manifest=tomllib.loads(z.read("blender_manifest.toml").decode())
        assert manifest["id"]=="formforge_maya_ui"
        assert manifest["version"]=="0.95.0"
        assert manifest["blender_version_min"]=="5.2.0"
        assert manifest["blender_version_max"]=="5.4.0"
        assert tomllib.loads(z.read("maya_workflow_kit/blender_manifest.toml").decode())["version"]=="0.35.1"
        count=0
        for n in sorted(names):
            if n.endswith((".py",".pyfrag")):
                compile(z.read(n).decode("utf-8-sig"),n,"exec")
                count+=1
        prefs=z.read("maya_workflow_kit/preferences.py").decode()
        assert "bl_idname = FORMFORGE_ADDON_ID" in prefs
        assert "default='FORMFORGE'" in prefs
        quad=z.read("maya_workflow_kit/operators/quad_draw_commands.py").decode()
        assert "def _execute_formforge" in quad and "def _execute_upstream" in quad
        assert "bpy.ops.formforge.quad_draw('INVOKE_DEFAULT')" in quad
        assert '("v3d", "allset.quad_draw_start", {})' in z.read("maya_workflow_kit/ui/menu_map.py").decode()
        assert "FORGE_MT_ui_profile" in z.read("maya_workflow_kit/switch.py").decode()
        if upstream:
            with zipfile.ZipFile(upstream) as official:
                upstream_names={n for n in official.namelist() if not n.endswith('/')}
                assert all("maya_workflow_kit/"+n in names for n in upstream_names)
                changed=[n for n in upstream_names if official.read(n)!=z.read("maya_workflow_kit/"+n)]
                print("Upstream files kept:",len(upstream_names),"overlaid:",len(changed))
                assert len(changed)==18
        if baseline:
            with zipfile.ZipFile(baseline) as old:
                preserved=[n for n in old.namelist() if not n.endswith('/') and n.startswith(("applications/","maya_scene_io/"))]
                assert all(old.read(n)==z.read(n) for n in preserved)
                print("Recovered application and scene IO files unchanged:",len(preserved))
        print("Python files/fragments compiled:",count)
        print("Static verification passed:",archive)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive")
    p.add_argument("--upstream")
    p.add_argument("--baseline")
    a=p.parse_args()
    verify(a.archive,a.upstream,a.baseline)
