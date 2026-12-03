---
name: unity-project-analysis
description: Inspect an unfamiliar Unity project or changed package/platform setup before planning or integration.
---

# Unity Project Analysis

Use for unfamiliar projects, migrations or package/platform changes; reuse a current profile when its inputs are unchanged.

## Inspect

- Record commit and dirty paths. Read ProjectVersion, manifest and lock separately; distinguish declared versions, resolved versions, source and hashes.
- Trace relevant Runtime/Editor/test asmdefs and the actual bootstrap/feature owner.
- Inspect active render-pipeline assets, input mode, scenes, Addressables or platform settings only when they affect the task. Package presence alone does not prove configuration.
- Compare installed source with the package catalog and historical compatibility snapshot. Label a mismatch as drift, not support.
- Keep analysis read-only: no package upgrade, refresh, reimport or asset rewrite.

## Return

Report observed, inferred, unknown, drift or unsupported facts with source paths. Identify missing runtime evidence, the smallest relevant skills and the next verification operation. Do not emit full asset inventories.

For a structured profile, read [capability-profile](references/capability-profile.md). Use the [package catalog](../../../docs/packages/catalog.json) for discovery, then verify source at the resolved revision.
