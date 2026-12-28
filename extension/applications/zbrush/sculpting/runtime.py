"""Compatibility namespace for the independent ZBrush feature drawers."""

from __future__ import annotations

from pathlib import Path


_ZBRUSH_ROOT = Path(__file__).resolve().parents[1]
_DRAWERS = (
    "sculpting/bootstrap.pyfrag",
    "sculpting/brushes.pyfrag",
    "sculpting/paint.pyfrag",
    "visibility/runtime.pyfrag",
    "subtools/runtime.pyfrag",
    "ui/panels.pyfrag",
)


def _load_drawer(relative_path: str) -> None:
    source_path = _ZBRUSH_ROOT / relative_path
    source = source_path.read_text(encoding="utf-8")
    exec(compile(source, str(source_path), "exec"), globals(), globals())


for _drawer in _DRAWERS:
    _load_drawer(_drawer)

from ..multires.roundtrip import (
    FORGE_OT_multires_roundtrip_export,
    FORGE_OT_multires_roundtrip_import,
)

_load_drawer("sculpting/lifecycle.pyfrag")

del _drawer
