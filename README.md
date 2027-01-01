# FormForge UI v0.97.0 (preview)

FormForge UI is a Blender extension maintained by Rifat / FormForge Studio contributors. It integrates the upstream Maya workflow, native Blender, a dedicated sculpting profile with selected ZBrush-style features and SculptForge exchange, and an AC9 garment profile, alongside FormForge modelling and retopology and Maya Scene IO. This is the recovered FormForge 0.94.1 code updated to incorporate the open-source Maya Workflow Kit v0.35.1 by 5hyuns (ohnsk) and contributors.

This is an independent Blender extension, not Autodesk Maya, Maxon ZBrush or CLO Virtual Fashion's Marvelous Designer, and not affiliated with those companies. The profile names identify familiar workflows; they do not embed the proprietary applications.

## Workflows and features

### Maya — upstream integration and FormForge additions

The Maya workflow is based on the open-source [Maya Workflow Kit for Blender](https://github.com/5hyuns/maya-workflow-kit-for-blender) by **5hyuns (ohnsk) and contributors**. The Maya workspace, menus, shelves and core hotkeys come from that upstream project.

FormForge's own modelling work has focused on refining Quad Draw and Multi-Cut, with additional retopology and polygon modelling tools. The FormForge and upstream Quad Draw implementations can be selected separately in the add-on preferences.

### ZBrush — sculpting and mesh exchange features

The ZBrush profile opens a dedicated **FormForge Sculpt** workspace. It is an original layout using Blender's public API and native sculpting engine, not a reproduction of the proprietary ZBrush UI or an embedding of the SculptForge engine.

- **Left:** a Sculpt Brushes sidebar with 18 working native Essentials brush shortcuts and radius, strength, front-face and falloff controls. The regular native brush asset shelf is accessible along the bottom.
- **Centre:** a large sculpting viewport, warm clay MatCap, uncluttered grid/axis settings, mesh statistics and native sculpt tool header.
- **Right:** Blender's Outliner and the Tool Properties dock with Sculpt Objects, Geometry & Multires, Symmetry/Mask/Face Sets, Display & Reference, and optional SculptForge Exchange.
- **Reference:** import a user-supplied image as a view-aligned Blender Image Empty, with opacity and size controls. It remains an editable scene object.
- **Workflow:** choose ZBrush in the shared profile selector. The workspace appends once and is reused, retaining layout customizations. Selecting another profile restores a native workspace, exits Sculpt/Vertex Paint mode, and activates the chosen workflow. No global theme or other workspace is overwritten; selecting a mesh or explicitly creating a new sphere is the artist's choice.

The dock uses Blender's native Tool Properties panel mechanism; if it is hidden, click the Tool tab (wrench/tool icon) in the Properties editor. If the left palette is not selected, press N and choose **Sculpt Brushes**. Existing FormForge N-panel tools remain accessible.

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

1. Select **ZBrush** from the profile selector. Select a mesh and enter Sculpt mode. Use **Tool Properties > Geometry & Multires** in the dedicated workspace (the existing N > FormForge > FormForge Sculpt panel remains available).
2. Under **Multiresolution**, add Multires and use **Subdivide** to divide the mesh. Use **Down** and **Up** to choose a sculpt level.
3. Use **Export Level** to save the desired level as a Wavefront OBJ. FormForge produces a companion `.obj.ffsub.json` record containing the original level and topology information. Keep both files together.
4. Edit the exported mesh in a compatible external 3D application. Preserve its original vertex count, vertex order and topology; do not remesh, weld, divide or decimate the transfer mesh.
5. With the original Multires mesh active in Blender, use **Reimport Level** and select the edited OBJ with its matching companion record. FormForge uses the recorded vertex order to update the base cage (level 0) or reshape the recorded higher level using Blender's Multires tools.

The exchange is designed to retain the existing subdivision stack. It is an **OBJ-based mesh round trip**, not native ZBrush ZTL/ZPR import/export, GoZ integration, or an import of an entire external subdivision stack in one operation. A matching vertex count alone does not prove that vertex IDs have survived external editing, so always test with a copy.

**Verification:** On Blender 5.3.0 in a headless test, a cube was divided twice, and export/reimport after editing the OBJ vertex positions succeeded at levels 0, 1 and 2. The two-level Multires stack remained present. This is a limited smoke test, not a test of complex sculpt detail, an external ZBrush round trip, or interactive sculpting.

### SculptForge companion (ZBrush profile)

The supplied SculptForge source snapshot (v0.16.27, commit `3e1e164676f034a0f8ffb294e79bab1eeb41542a`) includes Blender Bridge 1.3.1. FormForge now detects this separate Blender extension and exposes its actual Send and Receive operators under N > FormForge > SculptForge Exchange. Configure the desktop executable if it is not found automatically. The bridge can exchange meshes, UVs, paint, masks, shape keys and supported Multires data; topology changes have the limitations described in the bridge's own documentation. FormForge's existing sculpt tools and OBJ-based level exchange remain unchanged. Leave the bridge's optional classic keys off to avoid conflicting with FormForge sculpt shortcuts.

SculptForge is a separate native desktop application, not an in-process Blender sculpt engine. Install a compatible desktop build from the [SculptForge fork](https://github.com/ichigoyagami/SculptForge/releases) or [upstream releases](https://github.com/islandmed/SculptForge/releases). The bridge can start it when explicitly sending a mesh.

### Marvelous Designer — garment workflow powered by AC9 Cloth Sim

The fourth profile now invokes the real [AC9 Cloth Sim](https://github.com/openfashion-labs/ac9_cloth_sim) Work Screen, with a 3D garment viewport, 2D pattern drafting, sewing, draping, avatars and DXF import/export. It keeps AC9's own controls and does not reproduce the Marvelous Designer interface. FormForge leaves Maya mode, opens or reuses AC9's workspace, and returns to your prior native workspace when you switch away. Its FormForge panel provides AC9 shortcuts and installation status.

The provided AC9 archive is source for exactly the tagged v0.8.0 (commit `5e0281df9363a9f6f03ecd22a203b83af08ea71e`). The source alone does not contain its required GPU runtime wheels. Install the [official Windows NVIDIA full package](https://github.com/openfashion-labs/ac9_cloth_sim/releases/download/v0.8.0/ac9_cloth_sim-0.8.0-full.zip) separately. See [AC9 releases](https://github.com/openfashion-labs/ac9_cloth_sim/releases/tag/v0.8.0) for other GPU/platform variants and requirements. AC9's first Work Screen invocation can organize scene-root objects into a collection for the split views. Save a copy of your scene first, and stop any active draping simulation before switching profiles. The FormForge selector does not install drivers, start a simulation, or launch SculptForge automatically.

## Install

Use Blender **5.2 LTS or 5.3** (the latest upstream engine's supported versions).

1. Back up your Blender preferences and existing FormForge installation. If upgrading, export any existing kit settings/shelves first.
2. In Blender, open Edit > Preferences > Get Extensions, then use the top-right menu > Install from Disk.
3. Select `FormForge-UI-v0.97.0.zip`. The same extension ID is retained for updating.
4. Enable FormForge Studio - Multi-DCC Workflow in Preferences > Add-ons. If upgrading from v0.96.0, install only the new FormForge ZIP; keep existing AC9 and SculptForge Bridge installations enabled.
5. Restart Blender after updating the old build. Use the profile selector at the left of the 3D View header; it also remains accessible using N > FormForge > Interface Profiles, Ctrl+Alt+Shift+F, or F3 > Choose FormForge Interface.
6. Choose ZBrush to open the new Sculpt workspace, or choose Maya to load the kit workspace. If it does not open, use Open Maya Kit Workspace in Interface Profiles and check the Developer Log. Switching workspaces from a maximized viewport restores the normal screen first.

7. For the garment profile, install the official AC9 Cloth Sim v0.8.0 package from disk and enable it. Select Marvelous Designer in the FormForge dropdown. If the package is missing, the profile displays setup instructions.
8. For SculptForge exchange, install the separate `sculptforge_bridge-1.3.1.zip` extension and enable it; install the SculptForge desktop application separately. Select ZBrush and open **SculptForge Exchange** in the right Tool Properties dock or N > FormForge.

Do not enable the separate standalone Maya Workflow Kit simultaneously: both use the same `allset.*` operator namespace.

## What changed in 0.97.0

- Added the independent FormForge Sculpt workspace, its real Blender workspace template, left brush palette, right native Tool Properties dock and bottom native brush asset shelf.
- Native Blender 5.3 Essentials brush activation now resolves all 18 palette entries; temporary Mask/Smooth changes restore the selected brush asset.
- Added viewport-aligned image reference import and display controls.
- Corrected mask, face-set and visibility operator arguments for Blender 5.x; viewport-only sculpt editing is guarded in background mode because Blender 5.3's native mask flood-fill can crash without a graphical viewport.
- The 0.96.0 Maya and AC9 integrations and optional SculptForge Bridge remain separate and unchanged. Existing sculpting, Multires-transfer and PolyPaint tools remain available.
- The original ZBrush-style workflow, not an exact copy of proprietary UI, uses Blender's native sculpting engine. SculptForge's separate desktop app is still optional for exchange.

## Previous 0.96.0 changes

- Enabled the Marvelous Designer profile across the viewport, top bar, F3 and sidebar selectors.
- Added AC9 workspace activation with independent dependency detection, reuse and a return path to native Blender workspaces.
- Added a SculptForge Bridge panel in ZBrush without replacing any of the existing sculpt tools.
- Kept Maya Workflow Kit v0.35.1 and all custom modelling operators intact. Substance Painter remains reserved.
- Kept AC9 and SculptForge Bridge as separate extensions so their own registration, preferences and dependencies work as designed.

## Previous 0.95.1 changes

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

Preview build. For v0.97.0, Blender 5.3.0 Linux background tests passed workspace append and reuse (scene/object counts unchanged), all 18 genuine Essentials brush activations, Mask/Smooth brush restoration, right-dock operator dispatch, Multires add/divide/up/down, reference-image import, visibility/poll isolation and clean disable. GUI panel placement, interactive sculpt strokes, masking, face-set edits, tablet input and actual graphical workspace activation still need a desktop test. The native mask flood-fill crashed in an unmodified Blender 5.3 factory-startup background test; the add-on now prevents running those interactive edits headlessly. Earlier tests: in Blender 5.3.0 Linux background mode, all four profile IDs, engine/keymap isolation, the real AC9 and SculptForge Bridge operator registrations, AC9's actual workspace append and reuse, co-registration through repeated Maya engine changes, and clean disable passed. GPU draping, GUI workspace activation and an actual desktop SculptForge round trip have not been tested. Earlier Blender 5.3.0 tests passed extension-core registration, multiple Maya-engine enable/disable cycles, persistence of the viewport selector and profile panel, and clean disable. The actual bundled General Maya workspace was appended and marked successfully in a separate background test. Blender 5.3 requires the graphical event loop to activate the appended workspace; interactive UI switching, full-screen behavior and retopology have not been tested in a GUI here. Test a copied scene before production use. ZIP, compilation, manifest and preserved-source checks also pass.

Native Maya ASCII import/export uses the existing scene I/O implementation; Maya Binary conversion requires local Maya/mayapy. Neither conversion nor interactive sculpting has been newly runtime-tested.

## Credits / licences

- FormForge Studio / Rifat and contributors: FormForge interface layer and custom tools.
- [Maya Workflow Kit for Blender](https://github.com/5hyuns/maya-workflow-kit-for-blender): 5hyuns (ohnsk) and contributors, GNU GPL v3 or later. Upstream asset licensing is included under `maya_workflow_kit/ASSETS_LICENSE.txt`; the kit's CC0 assets and GPL Blender UI icon credits remain intact.
- [AC9 Cloth Sim](https://github.com/openfashion-labs/ac9_cloth_sim): OpenFashion (AC9) and contributors, GPL-3.0-or-later; Newton and NVIDIA Warp runtime notices are in AC9's original distribution.
- [SculptForge](https://github.com/islandmed/SculptForge): islandmed and contributors, GPL-3.0-or-later. The supplied fork's Blender Bridge 1.3.1 is tracked unchanged apart from shortening the manifest file-permission description for Blender 5.3 validation. The native desktop application remains independently installed.
- Maya Scene IO: embedded GPL-3.0-or-later source and original notice are included.

Complete corresponding source is in the installable ZIP. The Git repository also includes the original extension layer and explicit overlay files for the pinned upstream engine, to support reproducible updates.

## Build from Git source

Download the exact [official Maya Workflow Kit v0.35.1 ZIP](https://github.com/5hyuns/maya-workflow-kit-for-blender/releases/download/v0.35.1/maya-workflow-kit-0.35.1.zip) from its author. Run:

```sh
python scripts/build.py --upstream maya-workflow-kit-0.35.1.zip
```

The builder checks the archive SHA-256 before applying the tracked overlay and copying the FormForge source. It produces the installable extension without network access. All custom code is tracked under `extension/` and all modified upstream files under `overlay/`. The upstream originals are in the pinned, unmodified published release.

To run the Blender 5.3 headless test, extract the finished ZIP to a folder named `formforge_ui`, then run `blender -b --factory-startup --python-exit-code 1 --python scripts/smoke_blender.py -- /path/to/formforge_ui`. The optional `--append-layout` flag separately tests the bundled workspace append; background mode cannot activate it in the UI.

Build the separate bridge with `python scripts/build_bridge.py`. Its corresponding source and GPL license are under `companions/sculptforge_bridge/`. AC9 is the official, unmodified v0.8.0 distribution linked above.

### Rebuild the sculpt workspace template

The source-controlled `extension/applications/zbrush/ui/sculpt_workspace.blend` contains only the FormForge workspace and screen. To regenerate it from Blender's factory Sculpting layout, run `blender -b --factory-startup --python scripts/build_sculpt_workspace.py`. The generator and subject-specific UI source are included. Run `blender -b --factory-startup --python-exit-code 1 --python scripts/smoke_sculpt_workspace.py -- /path/to/formforge_ui` for the workspace and brush regression test.
