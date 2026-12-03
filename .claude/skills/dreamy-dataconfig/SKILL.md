---
name: dreamy-dataconfig
description: Add or change typed static JSON configuration, validation, table registration or config loading.
---

# Dreamy DataConfig

Use for designer-owned static data. Confirm the installed package API and current config registration path before editing.

## Data decisions

- Keep typed definitions immutable for consumers. Use stable IDs, explicit schema fields and validation for duplicate/missing IDs and invalid references.
- Register tables before initializing/loading config at the composition root. Keep load/reload ownership and failure reporting in a service.
- Missing production config must fail clearly or use an explicitly chosen fallback; do not hide it behind silent defaults.
- Player balances, progress and claims belong in the save/runtime owner, not a shared config table.
- A ScriptableObject is appropriate for simple authored assets; Remote Config is for actual rollout/live-tuning requirements.
- JSON/input from an external source needs parsing/validation at that boundary. Use the package's verified serializer/async dependencies.

Verify representative valid and malformed data, stable-ID references and the changed registration/load path. Preserve authored assets and existing config filenames/IDs unless migration is intended.

Read [config/save/economy](../../../docs/config-save-economy.md) and the [package API map](../../../docs/packages/com.dreamy.dataconfig.md) as needed.
For schema/validation changes read [schema validation](references/schema-validation.md); for renamed or shared IDs read [key stability](references/key-stability.md).
