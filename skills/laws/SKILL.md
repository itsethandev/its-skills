---
name: laws
description: Use when planning, implementing, or reviewing a behavior change in a project with oracle tests (`*.oracle.test.ts`), or when adding, changing, or removing a law.
---

# Laws

A **law** is a promise about the product's behavior that an oracle test enforces, such as the `law` in an `oracleProperty` call. Laws record what people decided the product must do. They can change when the product should. Use your judgment, and make every law change obvious to the user.

## Read the laws first

Before planning or changing behavior, find the oracle tests for the affected modules. Read each law's `statement`, `authority`, and `limits`. `authority` says who made the decision or where it is recorded; follow it when the reason matters to the change.

## Recognize a law change

A law is **added**, **changed**, **removed**, or **weakened**. A weakened law keeps its statement while its model, check, histories, or limits enforce less. Treat it like a changed law.

When an oracle fails, decide whether the code, the model, or the law is wrong before editing any of them. Fixing a model that contradicts its law restores the law; it doesn't change it.

## Communicate the change

- **While planning:** Lead with the laws the plan adds, changes, removes, or weakens. For an existing law, quote it with its `authority` and confirm that the user intends the new behavior. An explicit request to change that law is confirmation.
- **While implementing:** If a law turns out to need a change the plan didn't cover, make the best choice and keep working. Update the statement, `authority`, model, and check together.
- **When finished:** Lead the final report with every law change. Show the old and new law, explain why it changed, and point out changes the user hasn't confirmed.
- **In a PR:** List law changes in the body. Use the `pr` skill when available.

When reviewing, compare each law's statement with its model and check, and report law changes the author didn't mention.
