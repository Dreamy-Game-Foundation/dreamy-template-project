---
name: unity-async
description: Fix or implement UniTask, callback or coroutine cancellation, failure handling and owner lifetime.
---

# Unity Async

Use when async behavior or lifecycle changes, including panel-close and scene-unload races.

## Ownership

Identify who starts the operation, who consumes its result and what ends each lifetime. GameObject work uses destruction cancellation; per-opening panel work uses hide/close cancellation; shared preload belongs to its service. One caller cancelling must not unintentionally invalidate other consumers.

## Continuations and failure

- Prefer the project's verified UniTask contract. Propagate the appropriate token and distinguish expected cancellation from real failure.
- After await/callback, validate the owner/request generation before changing a Unity object or binding a result to a reopened View.
- Observe failures from Tasks, UniTask, coroutines and callbacks. Use async void only where a callback signature requires it; provide an error path there.
- Fire-and-forget needs a bounded owner and explicit exception handling. Dispose owned cancellation sources, subscriptions, tweens and handles at the correct boundary.
- A cancelled animation/request does not roll back an already committed business transaction. Recover/retry through the transaction owner's contract.

Read [lifecycle and async](../../../docs/agents/lifecycle-and-async.md) for shared cleanup invariants and [UniTask integration](../../../docs/async-lifecycle.md) for template examples.

Verify the relevant destroy/close/reopen/cancel/failure race with deterministic setup and teardown. Do not infer a race is fixed from compile alone.
