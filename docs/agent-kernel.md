# Shared agent instructions

Follow AGENTS.md and the assigned file/responsibility scope. Inspect Git status and preserve unrelated work.
Use docs/agents/task-routing.md to select only relevant skills or optional guides. Source/version evidence wins over historical examples; prefer the existing Dreamy package before adding a feature implementation.

Shared constraints live in docs/agents/coding-conventions.md; read docs/agents/lifecycle-and-async.md for cleanup/races or docs/verification.md for proof selection only when needed. Package fixes belong in the designated sandbox; project owns game glue and serialized customization.

Return the concrete result and matching verification/gaps. No bundled harness/hooks, transcript collection or background model calls. Delegate only at the user's request; registered roles do not authorize spawning workers or external messages.
