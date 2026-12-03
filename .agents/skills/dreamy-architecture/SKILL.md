---
name: dreamy-architecture
description: Decide ownership, DI, MVP and package boundaries for non-trivial Unity design or refactoring.
---

# Dreamy Architecture

Use when ownership, dependency direction or lifecycle is changing. Follow nearby template code before adding a pattern.

## Decide

1. Identify static config, persistent state, runtime state, business logic, presentation and asset owners.
2. Keep game-specific rules/glue in `_Project`; reusable capability belongs in its package after dependencies are clean. Runtime remains independent of Editor and consumer project code.
3. Wire at GameInstaller/feature roots; pass constructor/Initialize/factory dependencies to leaves. Add interfaces where variation or a real test seam needs them.
4. Use View for input/render, Presenter for coordination, Service/Model for rules. Choose direct calls for commands and EventBus for appropriate notifications.
5. Prefer a small class and existing contract before a new abstraction or DI framework. State the actual force that justifies added structure.
6. Preserve serialized references and define cleanup/migration before moving owners.

Return the preferred design, owner, dependencies, lifecycle, rejected simpler alternative and smallest verification. If ownership is unresolved, finish the design decision before editing.

Read [coding conventions](../../../docs/agents/coding-conventions.md) for shared constraints. For an ambiguous decision use [ownership table](references/ownership-decision-table.md); for a substantial design use [ADR format](references/adr-mini-format.md). Pattern-specific detail is optional in [architecture patterns](../../../docs/agents/optional-skills/architecture-patterns/GUIDE.md).
