# FormForge UI v0.95.1 (preview)

FormForge UI is a Blender extension maintained by Rifat / FormForge Studio contributors. It integrates the upstream Maya workflow, native Blender, and a dedicated sculpting profile with selected ZBrush-style features, alongside FormForge modelling and retopology and Maya Scene IO. This is the recovered FormForge 0.94.1 code updated to incorporate the open-source Maya Workflow Kit v0.35.1 by 5hyuns (ohnsk) and contributors.

This is an independent Blender extension, not Autodesk Maya or Maxon ZBrush and not affiliated with either company.

## Workflows and features

### Maya — upstream integration and FormForge additions

The Maya workflow is based on the open-source [Maya Workflow Kit for Blender](https://github.com/5hyuns/maya-workflow-kit-for-blender) by **5hyuns (ohnsk) and contributors**. The Maya workspace, menus, shelves and core hotkeys come from that upstream project.

FormForge's own modelling work has focused on refining Quad Draw and Multi-Cut, with additional retopology and polygon modelling tools. The FormForge and upstream Quad Draw implementations can be selected separately in the add-on preferences.

### ZBrush — sculpting and mesh exchange features

The ZBrush profile is not a recreation of the ZBrush interface. It brings selected useful sculpting workflows into Blender using Blender's native tools and FormForge's own operators.

| Feature | What FormForge provides |
| --- | --- |
| **Multiresolution / Divide** | Add a Multires modifier, subdivide the mesh, move up or down subdivision levels and delete higher levels. |
| **Subdivision-level export and reimport** | Export an individual subdivision level as a Wavefront OBJ and reimport edited vertex positions into that level of the existing Multires mesh. The base cage (level 0) can also be updated. |
| **SubTool management** | A mesh-object list with active SubTool selection, duplicate, solo, visibility, reveal and delete controls. |
| **Sculpt brushes and symmetry** | Quick access to Blender's native brushes, including Standard/Draw, Move, Smooth, Clay Buildup/Clay Strips, Crease, Inflate and Pinch; X/Y/Z mirror and radial symmetry controls. |
| **Masking and visibility** | Mask, reverse mask and selection/hide gestures; clear, fill, invert, soften, sharpen, grow and shrink masks; hide, isolate, invert and reveal sculpt regions. |
| **Polygroups / Face Sets** | Create Blender Face Sets from masks, visible geometry, loose parts or materials. |
| **Geometry tools** | Blender's native Dynamic Topology and adjustable voxel remeshing. |
| **PolyPaint workflow** | UV-free point-color painting on a dense mesh proxy of the current sculpt level, returning to the original Multires object for sculpting and optionally baking the painted color to a UV texture. UVs are required for baking, not for painting. Color is stored on the separate proxy, not directly on the Multires grids. |
| **Sculpt navigation** | Empty-canvas rotation, background zoom, panning and sculpt modifier-key controls that are isolated to this profile. |

#### How to exchange a subdivision level

1. Select **ZBrush** from the profile selector and open **N > FormForge > FormForge Sculpt**. Select a mesh and enter Sculpt mode.
2. Under **Multiresolution**, add Multires and use **Subdivide** to divide the mesh. Use **Down** and **Up** to choose a sculpt level.
3. Use **Export Level** to save the desired level as a Wavefront OBJ. FormForge produces a companion `.obj.ffsub.json` record containing the original level and topology information. Keep both files together.
4. Edit the exported mesh in a compatible external 3D application. Preserve its original vertex count, vertex order and topology; do not remesh, weld, divide or decimate the transfer mesh.
5. With the original Multires mesh active in Blender, use **Reimport Level** and select the edited OBJ with its matching companion record. FormForge uses the recorded vertex order to update the base cage (level 0) or reshape the recorded higher level using Blender's Multires tools.

The exchange is designed to retain the existing subdivision stack. It is an **OBJ-based mesh round trip**, not native ZBrush ZTL/ZPR import/export, GoZ integration, or an import of an entire external subdivision stack in one operation. A matching vertex count alone does not prove that vertex IDs have survived external editing, so always test with a copy.

**Verification:** On Blender 5.3.0 in a headless test, a cube was divided twice, and export/reimport after editing the OBJ vertex positions succeeded at levels 0, 1 and 2. The two-level Multires stack remained present. This is a limited smoke test, not a test of complex sculpt detail, an external ZBrush round trip, or interactive sculpting.

## Install

Use Blender **5.2 LTS or 5.3** (the latest upstream engine's supported versions).

1. Back up your Blender preferences and existing FormForge installation. If upgrading, export any existing kit settings/shelves first.
2. In Blender, open Edit > Preferences > Get Extensions, then use the top-right menu > Install from Disk.
3. Select `FormForge-UI-v0.95.1.zip`. The same extension ID is retained for updating.
4. Enable FormForge Studio - Multi-DCC Workflow in Preferences > Add-ons.
5. Restart Blender after updating the old build. Use the profile selector at the left of the 3D View header; it also remains accessible using N > FormForge > Interface Profiles, Ctrl+Alt+Shift+F, or F3 > Choose FormForge Interface.
6. Choose Maya to load the kit workspace. If it does not open, use Open Maya Kit Workspace in Interface Profiles and check the Developer Log. Switching workspaces from a maximized viewport restores the normal screen first.

Do not enable the separate standalone Maya Workflow Kit simultaneously: both use the same `allset.*` operator namespace.

## What changed in 0.95.1

- Profile selector is independent of the embedded engine, even in a maximized viewport. A fully hidden header can be bypassed with Ctrl+Alt+Shift+F.
- Deferred activation opens the actual upstream Maya workspace, checks the active workspace and reports failures without silently switching profile.
- Removed legacy FormForge Maya header/topbar replacements while the kit is active. The upstream menus, shelves, docking controls and shortcuts are allowed to draw and run independently.
- Blender and ZBrush disable the Maya engine. FormForge custom modeling tools remain in the FormForge sidebar, and ZBrush menus/brushes remain available in ZBrush. Marvelous Designer and Substance Painter are still reserved options.
- Startup no longer resets a user theme, renames workspaces, or saves preferences automatically.

## Earlier 0.95.0 integration

- Replaced the v0.7.0 embedded engine with official v0.35.1, dated 27 December 2026 and pinned to commit `53b10085e6a4befc648c0d79d4dd69c39204a27b`.
- Kept recovered FormForge modeling tools, ZBrush sculpting, Maya Scene IO and the shared extension ID.
- Root preferences and extension user storage are owned by FormForge, not the nested engine package.
- Upstream mode controls now route through the three-profile FormForge switch.
- Quad Draw defaults to the recovered FormForge engine. Preferences > Add-ons > FormForge > Quad Draw Engine can select the upstream implementation separately. The Maya menu, Modeling Toolkit, shelf and hotkey share the launch route.
- Restored Maya Scene IO entries alongside the upstream interchange menu.

For upstream changes see [the v0.35.1 release](https://github.com/5hyuns/maya-workflow-kit-for-blender/releases/tag/v0.35.1). The upstream engine includes improvements to modeling tools, UV, animation, rigging and other workflows.

## Verification status

Preview build. Blender 5.3.0 Linux background runtime passed extension-core registration, multiple Maya-engine enable/disable cycles, persistence of the viewport selector and profile panel, and clean disable. The actual bundled General Maya workspace was appended and marked successfully in a separate background test. Blender 5.3 requires the graphical event loop to activate the appended workspace; interactive UI switching, full-screen behavior and retopology have not been tested in a GUI here. Test a copied scene before production use. ZIP, compilation, manifest and preserved-source checks also pass.

Native Maya ASCII import/export uses the existing scene I/O implementation; Maya Binary conversion requires local Maya/mayapy. Neither conversion nor interactive sculpting has been newly runtime-tested.

## Credits / licences

- FormForge Studio / Rifat and contributors: FormForge interface layer and custom tools.
- [Maya Workflow Kit for Blender](https://github.com/5hyuns/maya-workflow-kit-for-blender): 5hyuns (ohnsk) and contributors, GNU GPL v3 or later. Upstream asset licensing is included under `maya_workflow_kit/ASSETS_LICENSE.txt`; the kit's CC0 assets and GPL Blender UI icon credits remain intact.
- Maya Scene IO: embedded GPL-3.0-or-later source and original notice are included.

Complete corresponding source is in the installable ZIP. The Git repository also includes the original extension layer and explicit overlay files for the pinned upstream engine, to support reproducible updates.

## Build from Git source

Download the exact [official Maya Workflow Kit v0.35.1 ZIP](https://github.com/5hyuns/maya-workflow-kit-for-blender/releases/download/v0.35.1/maya-workflow-kit-0.35.1.zip) from its author. Run:

```sh
python scripts/build.py --upstream maya-workflow-kit-0.35.1.zip
```

The builder checks the archive SHA-256 before applying the tracked overlay and copying the FormForge source. It produces the installable extension without network access. All custom code is tracked under `extension/` and all modified upstream files under `overlay/`. The upstream originals are in the pinned, unmodified published release.

To run the Blender 5.3 headless test, extract the finished ZIP to a folder named `formforge_ui`, then run `blender -b --factory-startup --python-exit-code 1 --python scripts/smoke_blender.py -- /path/to/formforge_ui`. The optional `--append-layout` flag separately tests the bundled workspace append; background mode cannot activate it in the UI.
