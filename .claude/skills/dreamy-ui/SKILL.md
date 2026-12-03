---
name: dreamy-ui
description: Build or change Dreamy panel/popup navigation, MVP binding, presenter lifetime or panel caching.
---

# Dreamy UI

Use for in-game UI ownership and integration. Inspect the current panel/presenter, manager/factory and imported prefab owner first.

## MVP and navigation

- View keeps serialized UI bindings, emits input intent and renders state. Presenter coordinates service/navigation; business mutation belongs to the service.
- Use the current panel manager and presenter factory; create one presenter per opening. Reopening a cached View gets the intended new presenter lifecycle.
- Closing/hiding/disable releases subscriptions and invalidates pending presentation work; destruction-only cancellation is insufficient for a cached panel.
- Keep Back, modal layering, interactability and transition failure at the navigation owner. Guard repeated input and avoid stacking tweens on reopen.
- Prefer authored prefabs and suitable imported samples; dynamic lists instantiate authored item prefabs. Preserve nested ownership, bindings and GUIDs.
- A presentation change also needs aspect/content/input verification: read the [responsive guide](../../../docs/agents/optional-skills/unity-ui-responsive/GUIDE.md). Use its SafeArea policy and affected-consumer checks. Screenshot-driven restyling routes to the [reskin guide](../../../docs/agents/optional-skills/unity-ui-reskin/GUIDE.md).

Read [panel lifecycle](references/panel-lifecycle.md) for cache/close races or [presenter boundary](references/presenter-boundary.md) for ownership questions. Use [Home MVP and UI integration](../../../docs/ui.md) as the template example.

Verify open/close/Back, cached reopen, duplicate clicks and cancellation according to the changed path. Layout claims require real visual evidence.
