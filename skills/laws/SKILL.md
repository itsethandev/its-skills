---
name: laws
description: Use when planning, implementing, or reviewing behavior in a project that uses oracle tests (`@tanstack/oracles` or `*.oracle.test.ts`), or when adding, changing, or removing a law.
---

# Laws

A **law** is a promise about the product's behavior that an oracle test enforces, such as the `law` in an `oracleProperty` call. Laws record what people decided the product must do. Maintain them as part of ordinary development, as you would tests, and make every law change obvious to the user.

## Read the laws first

Before planning or changing behavior, find the oracle tests for the affected modules. Read each law's `statement`, `authority`, and `limits`. `authority` says who made the decision or where it is recorded; follow it when the reason matters to the change.

## Let laws emerge from the work

When a request establishes behavior worth a law, write the law with the feature. The request is enough; the user doesn't need to ask for a law. Extend an existing law when it already covers the promise.

Behavior is worth a law when all three are true:

1. **Decided:** The user, a requirement, or a decision record calls for it. Cite that source in `authority`. When you chose the behavior yourself, or only observed it in the code, suggest the law in your final report.
2. **Durable:** It should survive a rewrite. A different, correct implementation would still satisfy it.
3. **Stateful or combinatorial:** It must hold across many inputs or sequences of actions. Use an ordinary test for a single case.

State the promise in the user's terms, then follow the project's oracle conventions to write and verify it. Most changes need no new law.

### Match the project's adoption

- **Oracles aren't set up:** Use the project's existing tests. Set up oracles only when the user asks.
- **Oracles are set up, with few or no laws:** Write laws only for behavior the current request establishes or changes. Leave the rest of the codebase as it is. Backfill laws for existing behavior only when the user asks.

## Recognize a law change

A law is **added**, **changed**, **removed**, or **weakened**. A weakened law keeps its statement while its model, check, histories, or limits enforce less. Treat it like a changed law.

When an oracle fails, decide whether the code, the model, or the law is wrong before editing any of them. Fixing a model that contradicts its law restores the law; it doesn't change it.

## Communicate the change

- **While planning:** Lead with the laws the plan adds, changes, removes, or weakens. For an existing law, quote it with its `authority` and confirm that the user intends the new behavior. An explicit request to change that law is confirmation. A new law needs no separate confirmation.
- **While implementing:** If the work calls for a law change the plan didn't cover, make the best choice and keep working. Update the statement, `authority`, model, and check together.
- **When finished:** Lead the final report with every law change. For a new law, quote it and say what in the request it came from. For any other change, show the old and new law, explain why it changed, and point out what the user hasn't confirmed.
- **In a PR:** List law changes in the body. Use the `pr` skill when available.

When reviewing, compare each law's statement with its model and check. Report law changes the author didn't mention, and new behavior that is worth a law but has none.
