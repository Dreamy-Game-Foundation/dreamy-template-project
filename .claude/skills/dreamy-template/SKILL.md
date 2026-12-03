---
name: dreamy-template
description: Extend Dreamy GameInstaller, bootstrap, scene loading or presenter/feature wiring using the current template.
---

# Dreamy Template

Use for template wiring; package signatures still come from the installed revision.

## Integration

- Inspect GameInstaller partials, bootstrap state and the affected scene/feature owner. Use the [bootstrap source guide](../../../Assets/_Project/Scripts/Bootstrap/README.md).
- Keep one application installer. Preserve initialization order: infrastructure/persistence, config/economy dependencies, feature and presentation installation, Ready/Failed handling.
- Register configuration before loading it. Install a feature only after its dependencies are ready.
- Use the existing registration/ownership tracking and reverse-order cleanup. Dispose only instances owned by this root; do not erase replacements owned elsewhere.
- Register presenters through the existing factory/feature installer. Views do not create a second presenter.
- Prefer project-local glue. Imported `_Feature` samples are host-owned adaptations: preserve their GUIDs, bindings and recorded customization instead of reimporting over them.

Verify bootstrap, failure handling, restart/duplicate installer and the changed registration path where applicable. See [bootstrap](../../../docs/bootstrap.md) and [UI integration](../../../docs/ui.md) only for the topic being changed.
