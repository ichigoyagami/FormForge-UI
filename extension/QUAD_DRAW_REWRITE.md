# Quad Draw rewrite (0.94.1)

The Maya Workflow Kit entry point now launches the FormForge Quad Draw engine.
The Maya command id remains `allset.quad_draw_start`, so the existing Maya menu,
shelf button, Ctrl+Shift+Q shortcut and Make Live workflow remain connected.

## Behaviour

- The first Maya Make Live mesh becomes the stable projection surface.
- A selected non-live mesh is reused as the retopology output. Otherwise a new
  `Retopo_<surface>` mesh is created.
- The FormForge viewport overlay remains visible throughout the modal session.
- Tab+LMB uses the selected Edge/Loop setting, defaulting to one hovered edge.
- Tab+MMB explicitly extends a directional boundary loop.
- Directional loops stop at corners, poles and branches. They do not flood the
  complete connected open border.
- The FormForge Border option is still available when a complete border is
  intentionally required.

The older `allset.quad_draw_tool` workspace registration remains loadable for
saved Blender workspaces, but new Maya UI launches no longer use its faulty
modal implementation.

## 0.94.1

The Maya Modeling Toolkit's Quad Draw button now dispatches its action into the
main 3D View before starting the modal tool. This connects the dock button to
the same rewritten Quad Draw bridge used by Ctrl+Shift+Q.
