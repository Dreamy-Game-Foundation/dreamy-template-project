---
name: production-code-review
description: Review a concrete change for correctness, ownership, serialization, lifecycle and missing verification.
---

# Production Code Review

Use for a requested review or a substantive change that needs a focused review pass. Inspect the actual diff and affected callers/fixtures; a style-only edit does not require a release audit.

## Review passes

1. Trace a concrete trigger through the changed code: result, failure, duplicate request and relevant restart/cancellation behavior.
2. Check service/data/UI/asset ownership and package dependency direction against the template. Watch for hidden global lookup or duplicate save/wallet authority.
3. Check GUIDs, serialized field/type moves, prefab nesting/overrides and migration impact. Runtime must remain independent of Editor.
4. Trace async continuations, subscriptions, pool reset, tweens and handle release to their lifecycle boundary.
5. Inspect manifest/lock/asmdef and package source when API/dependency changes. Distinguish observed source support from unverified runtime compatibility.
6. Evaluate relevant tests and new Console/build evidence. Report missing checks precisely; inspect data/log output for unintended sensitive information.

Return actionable findings first, ordered by severity, with file/location, trigger and impact. Separate confirmed defects from uncertainty. Avoid speculative or cosmetic findings without practical impact; when no defect is found, state that and retain material verification gaps.

Read [coding conventions](../../../docs/agents/coding-conventions.md), [lifecycle](../../../docs/agents/lifecycle-and-async.md) or [verification](../../../docs/verification.md) only for the review area that needs them.
