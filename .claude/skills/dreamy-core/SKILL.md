---
name: dreamy-core
description: Use installed Dreamy service registration, EventBus or state machines with explicit owner and cleanup.
---

# Dreamy Core

Use for Core integration; inspect the installed package's actual public contracts before choosing methods.

## Service ownership

Register at GameInstaller or an existing feature/composition root. Resolve once at a high-level owner and pass dependencies down. Keep registration order, replacement ownership and disposal explicit. Tests should inject fakes where practical.

## Events and state

- Use EventBus for notifications with a defined publisher/listener lifetime. Keep commands needing results or ordering as direct contract calls.
- Subscribe/unsubscribe symmetrically. Disabled or cached objects can still receive ordinary C# events until unsubscribed.
- State machines own transition guards, entry/exit effects and cleanup. Handle duplicate requests and re-entry intentionally.
- App lifecycle/tick integration stays at its owning service. Avoid service lookup in per-frame leaf code.

Read only the relevant reference: [service locator](references/service-locator.md), [event bus](references/event-bus.md), [state machine](references/state-machine.md), [app lifecycle](references/app-lifecycle.md), or [tick service](references/tick-service.md). These references require source/version comparison, not assumed signatures.

Verify duplicate registration, reopen/re-enable subscriptions or transition failure according to the changed path. Shared cleanup rules are in [lifecycle](../../../docs/agents/lifecycle-and-async.md).
