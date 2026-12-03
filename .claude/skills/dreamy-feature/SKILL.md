---
name: dreamy-feature
description: Find and integrate an existing Dreamy package for a feature before designing new project code.
---

# Dreamy Feature

Use for a feature spanning package, config, save, services and UI; a small local fix does not need the whole workflow.

## Package-first integration

1. Find the current implementation/owner, then search the [catalog](../../../docs/packages/catalog.json) by capability. Check organization registry/repositories if local sources do not answer the request.
2. Verify source version/commit, public API, asmdefs and runtime/sample dependencies. Network failure is unknown availability, not proof of absence.
3. Prefer the package plus minimal project glue; use extension points or an upstream patch for a missing reusable part. Record the concrete gap before creating a replacement feature.
4. Map config definitions, saved progress, runtime service, gateway/platform adapter, reward destination and presenter owners.
5. Register config and install through the existing composition root; let UI render state and send intent.
6. Keep grant/spend/claim authority in its transaction owner. Cancellation of presentation does not undo a committed purchase/reward.
7. Select verification for duplicate calls, restart/migration or cancellation only where the feature changes those paths.

For package discovery and consumer setup use [package-first](../../../docs/agents/package-first.md) and [quickstart](../../../docs/packages/quickstart.md). For daily/shop/tutorial/localization or another specific domain, find its guide in the [optional index](../../../docs/agents/optional-skills/README.md); read that guide only for the requested feature.
