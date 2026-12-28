# FormForge 0.95.1 Maya engine integration

Recovered from FormForge 0.94.1. The embedded Maya Workflow Kit is now 0.35.1 (commit 53b10085e6a4befc648c0d79d4dd69c39204a27b), from the official GPL release archive.

- Root add-on preferences and user storage use the unchanged FormForge extension ID.
- Core registration is separated from mode registration; the FormForge profile is authoritative.
- The upstream two-way toggle and independent viewport/header/sidebar controls route through the deferred three-way FormForge profile selector.
- The kit owns the Maya workspace and native UI draw slots; the legacy shelf is not drawn while the kit is active. Workspace activation is verified asynchronously; failures are shown in Interface Profiles.
- Custom FormForge Quad Draw remains the default. The separate Workflow Kit engine can be selected in preferences. Both use the common launcher, with a 3D View override for dock and shelf entry points.
- Native Maya Scene IO and the ZBrush source are carried over from 0.94.1.
- Official upstream support: Blender 5.2 LTS and 5.3; this package restricts installation to these versions.

See README.md for test scope. This integration is a preview, not a claim of full interactive compatibility.
