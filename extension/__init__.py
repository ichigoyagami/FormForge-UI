"""FormForge Studio modular extension loader.

Feature implementations live in application-specific drawers.  They are
executed into one compatibility namespace so all existing Blender operator
identifiers, saved Scene properties, keymaps, and load handlers remain stable.
This preserves existing .blend files while allowing each drawer to be evolved
independently.
"""

from __future__ import annotations

from pathlib import Path


_PACKAGE_ROOT = Path(__file__).resolve().parent
_DRAWERS = (
    "core/bootstrap.pyfrag",
    "applications/maya/modeling/mesh_tools.pyfrag",
    "applications/maya/uv/tools.pyfrag",
    "applications/maya/modeling/components.pyfrag",
    "applications/maya/modeling/multi_cut.pyfrag",
    "applications/maya/modeling/axis_point_snap.pyfrag",
    "applications/maya/modeling/pivot_component_snap.pyfrag",
    "applications/maya/modeling/curve_tools.pyfrag",
    "applications/maya/modeling/quad_draw/runtime.pyfrag",
    "core/diagnostics.pyfrag",
    "core/companions.pyfrag",
    "applications/zbrush/ui/workspace.pyfrag",
    "applications/maya/ui/interface.pyfrag",
    "core/lifecycle.pyfrag",
)


def _load_drawer(relative_path: str) -> None:
    source_path = _PACKAGE_ROOT / relative_path
    source = source_path.read_text(encoding="utf-8")
    exec(compile(source, str(source_path), "exec"), globals(), globals())


for _drawer in _DRAWERS:
    _load_drawer(_drawer)

del _drawer
