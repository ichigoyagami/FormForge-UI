# FormForge UI v0.95.0 (preview)

FormForge UI is a Blender extension maintained by Rifat / FormForge Studio contributors. It provides switchable Maya-inspired, native Blender, and ZBrush-inspired workflows, FormForge modeling and retopology, and Maya Scene IO. This is the recovered FormForge 0.94.1 code updated to incorporate the open-source Maya Workflow Kit v0.35.1 by 5hyuns (ohnsk) and contributors.

This is an independent Blender extension, not Autodesk Maya or Maxon ZBrush and not affiliated with either company.

## Install

Use Blender **5.2 LTS or 5.3** (the latest upstream engine's supported versions).

1. Back up your Blender preferences and existing FormForge installation. If upgrading, export any existing kit settings/shelves first.
2. In Blender, open Edit > Preferences > Get Extensions, then use the top-right menu > Install from Disk.
3. Select `FormForge-UI-v0.95.0.zip`. The same extension ID is retained for updating.
4. Enable FormForge Studio - Multi-DCC Workflow in Preferences > Add-ons.
5. Use the FormForge profile selector to switch between Maya, Blender and ZBrush.

Do not enable the separate standalone Maya Workflow Kit simultaneously: both use the same `allset.*` operator namespace.

## What changed

- Replaced the v0.7.0 embedded engine with official v0.35.1, dated 27 December 2026 and pinned to commit `53b10085e6a4befc648c0d79d4dd69c39204a27b`.
- Kept recovered FormForge modeling tools, ZBrush sculpting, Maya Scene IO and the shared extension ID.
- Root preferences and extension user storage are owned by FormForge, not the nested engine package.
- Upstream mode controls now route through the three-profile FormForge switch.
- Quad Draw defaults to the recovered FormForge engine. Preferences > Add-ons > FormForge > Quad Draw Engine can select the upstream implementation separately. The Maya menu, Modeling Toolkit, shelf and hotkey share the launch route.
- Restored Maya Scene IO entries alongside the upstream interchange menu.

For upstream changes see [the v0.35.1 release](https://github.com/5hyuns/maya-workflow-kit-for-blender/releases/tag/v0.35.1). The upstream engine includes improvements to modeling tools, UV, animation, rigging and other workflows.

## Verification status

Preview build. Python source and source-fragment compilation, manifest checks, ZIP integrity, official upstream SHA-256, and source preservation checks pass. Import also succeeded on the locally available Blender 4.3.2, but that version is unsupported; full Maya mode failed on an API missing there. Blender 5.2/5.3 GUI and interactive retopology have not been run in this environment. Test a fresh profile and a copied scene before production use.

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
