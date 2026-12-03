---
name: unity-testing
description: Choose and run the smallest Unity test layer needed to verify a changed behavior or serialization risk.
---

# Unity Testing

Use when choosing/executing verification. Inspect the changed owner, existing fixtures, package versions and current Editor state first.

## Select proof

- Pure deterministic logic: existing pure C#/EditMode fixtures with injectable dependencies.
- Serialization, prefab references or Editor tooling: representative EditMode/Editor-integration fixtures with GUIDs/overrides preserved.
- MonoBehaviour lifecycle, scene transitions, cancellation, pooling or input: PlayMode with explicit setup/cleanup; isolate synthetic input using the installed test framework.
- UI layout: real screenshots and the responsive/content/safe-area matrix relevant to changed consumers; see the [responsive guide](../../../docs/agents/optional-skills/unity-ui-responsive/GUIDE.md).
- Platform compilation/package changes: affected target build; native input, memory/thermal or SDK behavior requires suitable device evidence.

Add a regression only where it proves the risk; do not mirror implementation with assertions. A prose/config-discovery change needs structural checks, not unrelated gameplay tests.

After C# changes, refresh/compile and inspect Console. Never run batchmode against a project already open. Record command, source revision/fingerprint, outcome and gaps. Reuse evidence only while relevant inputs match; static checks do not prove PlayMode/device correctness.

See [verification](../../../docs/verification.md) for shared evidence rules and [proof selection matrix](references/proof-selection-matrix.md) for an ambiguous test layer.
