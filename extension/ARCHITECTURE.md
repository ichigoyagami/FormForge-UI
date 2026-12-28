# FormForge Studio architecture

## 0.81 native-tool exposure

FormForge exposes Blender's existing interactive workspace tools directly when
their behaviour matches Maya. Geometry stays owned by Blender, including undo,
gizmos, Tool Settings, and Adjust Last Operation. Maya-facing labels are used
for equivalent workflows; Blender-specific modifiers retain Blender naming.

FormForge is one Blender extension with independent application drawers.

## Deferred source milestone: Multires colour grids

FormForge 0.63 uses Blender Color Attributes for UV-free PolyPaint on a dense
proxy generated from the currently displayed Multires level. The source
Multires hierarchy remains untouched. True colour samples stored directly on
Multires grid points require the FormForge Blender C/C++ fork and are
deliberately deferred. The future implementation must add per-grid RGBA
storage, PBVH brush painting, level interpolation, GPU display, `.blend`
persistence, projection, Color Attribute conversion, and optional UV baking.

## ZBrush input ownership

ZBrush-profile viewport gestures are resolved from the location where the
pointer is pressed.  A gesture that begins on the active sculpt mesh remains a
brush stroke; one that begins on the background remains navigation even when
the cursor later crosses the mesh.  Modifier priority is Ctrl+Alt reverse Mask,
Ctrl+Shift visibility, Ctrl Mask, Shift Smooth, then Alt inverse sculpt on the
mesh or background zoom.  Maya and Quad Draw modal handlers are not active in
this profile.

## Quad Draw face transactions

Dot placement and topology creation are deliberately separate. A normal
left-click creates a pending dot only. While Shift is held, Quad Draw searches
the hovered region for a valid cycle, preferring a four-sided face assembled
from pending dots and compatible committed boundary vertices. Shift+left-click
commits that preview. This supports four-dot first faces, two-dot border
extensions, and one-dot corner fills without connecting unrelated dots.
This is the return point for the source-code implementation.

Quad Draw also exposes two non-destructive stroke creation modes implemented
with Blender's public Python mesh and BVH APIs. Guide Strips resamples two
surface strokes, interpolates configurable intermediate rows, projects every
vertex to the Live surface, and commits a regular quad grid. Contours
intersects a stroke-defined plane with evaluated Live triangles, chooses the
nearest connected cross-section, resamples it, and optionally bridges
successive equal-count loops. These modes are intended for broad quad strips
and cylindrical forms such as fingers; they do not replace Blender's mesh
kernel or RetopoFlow.

## Compatibility contract

- Existing `formforge.*` operator identifiers are unchanged.
- Existing `Scene.formforge_*` properties are unchanged.
- Existing Blender mesh, Multires, UV, material, modifier, and object data stay
  in the `.blend` file; the extension does not replace the file format.
- Loading a project does not depend on which FormForge interface is active.
- Maya and ZBrush change presentation and contextual keymaps, not object data.

## Drawers

- `core/`: startup, preferences, docking, diagnostics, registration, and
  compatibility loading.
- `applications/maya/modeling/`: mesh tools, component modes, Multi-Cut,
  normals, edge display, and Quad Draw.
- `applications/maya/uv/`: UV projection, seams, checker, and editor actions.
- `applications/maya/ui/`: Maya menus, shelves, and panels.
- `applications/zbrush/sculpting/`: brushes, masks, Face Sets, symmetry, and
  sculpt mode.
- `applications/zbrush/multires/`: subdivision hierarchy and stable vertex-ID
  round-trip.
- `applications/zbrush/subtools/`: SubTool selection, ownership, visibility,
  duplication, solo, and deletion.
- `applications/zbrush/ui/`: ZBrush-context panels and shelves.

Rigging, animation, FX, rendering, Marvelous Designer, and Substance Painter
have independent package boundaries ready for their own implementations.

## Registration

The root `__init__.py` is intentionally a compatibility loader. Maya and ZBrush
feature implementations remain physically separate, while legacy operators
share one runtime namespace so old keymaps and saved property references do not
break during the refactor.
# Native-first integration rule

FormForge is a workflow and presentation layer over Blender. Maya and ZBrush
drawers must call Blender's existing operators, tools, modifiers and datablock
state whenever Blender already provides the required capability. They must not
reimplement Blender's mesh, sculpt, undo, tablet, animation, rigging, UV,
rendering, symmetry, Multires, Dyntopo, remesh, mask or Face Set engines.

Custom implementations are reserved for interaction models Blender does not
provide directly, including Quad Draw behaviour, DCC-specific contextual input
routing, application-state translation, and subdivision-level round-trip.

ZBrush navigation is profile-scoped: LMB on empty canvas rotates, Alt+RMB
pans, and Alt+LMB drag zooms. Surface LMB remains a native brush stroke, and
Ctrl+Alt+LMB remains available for reverse Mask painting.

Quad Draw loop insertion is a preview-and-commit interaction: Ctrl-hover traces
the full compatible quad strip, Ctrl+LMB drag inserts and slides the loop, and
release commits it. Ctrl+Shift hover resolves vertices, edges (including border
edges), and faces for component deletion.
