---
name: dreamy-assets
description: Load, cache, instantiate or release runtime assets with the installed Dreamy loader and explicit ownership.
---

# Dreamy Assets

Use when a load/instantiate/cache/release path changes. Inspect installed loader APIs and the current Addressables/Resources policy first.

## Loading decisions

- A simple scene-owned reference can stay serialized. Use the existing verified loader for dynamic content; avoid introducing a second loading/cache layer.
- Name the owner of each in-flight load, retained handle, cache entry and instance. Keep shared deduplication and cancellation policy at the loader/service.
- Keep the asset alive while any intended consumer uses it. A loaded result must not be returned after releasing its underlying handle.
- Load frequent pooled prefab assets at the pool/service owner; distinguish instance destruction, pool return and asset-handle release.
- Handle load failure, owner cancellation and stale UI binding. A cancelled consumer must not leak a newly completed handle or unload a shared asset still in use.
- Project owns Addressables groups, profiles, labels and content builds; reusable loader policy belongs in the package.

Read [load ownership](references/load-ownership.md) for shared loads or [Addressables policy](references/addressables-policy.md) for handles/content ownership. Use [template Addressables](../../../docs/addressables.md) for project wiring.

Verify the affected success/failure/cancellation/release paths. Profile when claiming load or memory improvements.
