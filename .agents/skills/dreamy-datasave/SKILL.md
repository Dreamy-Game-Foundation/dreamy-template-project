---
name: dreamy-datasave
description: Change persistent player data, save/load transactions, schema migration or corruption recovery.
---

# Dreamy Datasave

Use for persistent state; inspect the existing save owner, schema/version, codecs and migration chain before changing data.

## Persistence rules

- Save player-owned balances, inventory, preferences and progress. Keep definitions/tuning in config and ephemeral state in its runtime owner.
- Mutate through the owning service/aggregate, not UI or a parallel cache. Save at meaningful transaction/pause boundaries, not every frame.
- Version schema changes and retain stable IDs. Preserve a future-version file rather than overwriting it with an older client's defaults.
- External purchase/reward delivery needs the package's transaction/idempotency contract and durable processed IDs; do not invent guarantees unsupported by the current implementation.
- Plan first-install, missing file, corrupt primary, backup, old schema and failed-write behavior. Preserve failing data for diagnosis without exposing player data.

Run a focused round-trip/migration or duplicate-transaction regression for the changed behavior; verify failure does not silently grant twice or discard recoverable state.

Read only the needed reference: [transactions](references/transactions.md), [migration](references/migration.md), [corruption recovery](references/corruption-recovery.md). See [data ownership](../../../docs/config-save-economy.md) for template integration.
