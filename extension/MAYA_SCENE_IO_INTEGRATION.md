# Maya Scene IO integration

FormForge 0.93.0 embeds Maya Scene IO 1.0.1 in the Maya profile.

- Native Maya ASCII (`.ma`) import and export works without Maya.
- Maya Binary (`.mb`) and the Maya Bridge require a local Autodesk Maya
  installation and use `mayapy` to make a temporary FBX or Maya ASCII file.
- Import/export operators, Maya File menu entries, and the Maya IO sidebar are
  registered by FormForge. The sidebar and menu additions are profile-scoped.
- The `mayapy` location is stored in FormForge's existing preferences. No
  second `AddonPreferences` class is registered.
- Blender and ZBrush profile implementations are otherwise unchanged.

Maya Scene IO is GPL-3.0-or-later. Its source, README, and licence are included.
