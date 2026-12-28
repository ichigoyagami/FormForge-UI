# FormForge UI v0.95.1 (preview)

FormForge UI is a Blender extension maintained by Rifat / FormForge Studio contributors. It provides switchable Maya-inspired, native Blender, and ZBrush-inspired workflows, FormForge modeling and retopology, and Maya Scene IO. This is the recovered FormForge 0.94.1 code updated to incorporate the open-source Maya Workflow Kit v0.35.1 by 5hyuns (ohnsk) and contributors.

This is an independent Blender extension, not Autodesk Maya or Maxon ZBrush and not affiliated with either company.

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
- Maya Workflow Kit: 5hyuns (ohnsk) and contributors, GNU GPL v3 or later. Upstream asset licensing is included under `maya_workflow_kit/ASSETS_LICENSE.txt`; the kit's CC0 assets and GPL Blender UI icon credits remain intact.
- Maya Scene IO: embedded GPL-3.0-or-later source and original notice are included.

Complete corresponding source is in the installable ZIP. The Git repository also includes the original extension layer and explicit overlay files for the pinned upstream engine, to support reproducible updates.

## Build from Git source

Download the exact [official Maya Workflow Kit v0.35.1 ZIP](https://github.com/5hyuns/maya-workflow-kit-for-blender/releases/download/v0.35.1/maya-workflow-kit-0.35.1.zip) from its author. Run:

```sh
python scripts/build.py --upstream maya-workflow-kit-0.35.1.zip
```

The builder checks the archive SHA-256 before applying the tracked overlay and copying the FormForge source. It produces the installable extension without network access. All custom code is tracked under `extension/` and all modified upstream files under `overlay/`. The upstream originals are in the pinned, unmodified published release.

To run the Blender 5.3 headless test, extract the finished ZIP to a folder named `formforge_ui`, then run `blender -b --factory-startup --python-exit-code 1 --python scripts/smoke_blender.py -- /path/to/formforge_ui`. The optional `--append-layout` flag separately tests the bundled workspace append; background mode cannot activate it in the UI.
