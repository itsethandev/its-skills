---
name: razor
description: Challenge unnecessary complexity when writing, refactoring, or reviewing code, including when implementing an existing plan or spec. Also use when brainstorming, clarifying requirements, aligning on goals, discussing designs, comparing options, or planning work.
---

# Razor

Treat complexity as a cost that must earn its place. Distill what the user is actually after, challenge assumptions about how to achieve it, and actively seek simpler alternatives.

## Distill the outcome

Even "we need" can introduce a solution. Identify what it enables or prevents, then describe success independently of the design. Test costly assumptions: **If we delivered that benefit without this feature, what would still be missing?** Look for a concrete user, system, or contract that depends on the difference.

Use available evidence first. If plausible goals imply different designs, state your best reading and ask what distinguishes them. An inferred goal never overrides an explicit requirement.

For example, could alerts replace a dashboard for spotting stalled imports? Alerts alone fall short if support also needs to see which incidents teammates have claimed.

Could an existing workflow, a different default, or removing a step avoid a new feature? Could a small behavior change save substantial work? Surface that option before elaborating the proposal.

## Simplify the implementation

Even when someone else wrote the plan, distinguish the decisions it settles from the implementation choices it leaves open. Before building each custom piece, check how the project, platform, and libraries already in use solve the problem. Look for a complete supported workflow before assembling one from lower-level APIs.

- **Integration:** Can configuration or a standard extension point replace a wrapper? If a supported workflow covers most of the requirement, write only the missing behavior.
- **Guarantees:** Can any relevant input reach this point without passing the existing check? Verify that the same guarantee holds on every path before removing validation.
- **Abstractions:** What would callers have to understand or repeat if this layer disappeared? Keep a boundary that hides a real decision. Cut one that only renames another API or anticipates a hypothetical second implementation.

Favor a supported companion package when it replaces custom integration code between tools already in use. Add a standalone dependency only when the work and failure modes it takes over outweigh its integration and maintenance costs.

Review the actual change, including your own work. What state, branches, or layers can disappear without shifting complexity onto callers? For each remaining special case, identify the requirement or failure the simpler path would miss.

## Act on the difference

- **Same outcome and constraints:** Choose the simpler path within scope. Briefly explain any departure from the user's proposal.
- **Small observable difference:** Recommend the simpler path. Explain what changes and what work it saves. Ask before changing requested behavior.
- **Required difference:** Preserve it. Explain the trade-off before proposing to reopen a settled decision.

Keep routine deliberation private.
