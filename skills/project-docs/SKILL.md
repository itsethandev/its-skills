---
name: project-docs
description: Use when documenting a project, preparing a handoff, organizing repository guidance, or planning, designing, or changing how people use or maintain software.
---

# Project docs

Give each rule or procedure one authoritative home. Help humans find it by purpose and agents reach it before the work it governs.

## Establish the entry points

When a project lacks a documentation structure, use these four files, starting at the root with `README.md`. Follow existing project conventions unless asked to migrate. Create only files and sections with useful content.

### `README.md` — use the project

Open with the project name, what it does, and who uses it. Prefer these sections:

- **Setup:** Project-specific prerequisites and the shortest path to a working installation.
- **Usage:** Show a first useful result. Include a runnable example and what success looks like when that helps.
- **Documentation:** Link to `CONTRIBUTING.md`, `GLOSSARY.md`, and other maintained guides. Describe what each helps the reader accomplish. Let each area index its own supporting material.

### `CONTRIBUTING.md` — change the project

Write for maintainers, including agents. Link to shared setup and add only contributor-specific steps. Organize established conventions under headings named for the work, such as "Add an importer". State which checks and approvals apply and when. Link to detailed technical guidance where it governs a change. Link to `GLOSSARY.md` for the terms to use in names, errors, logs, and interface text.

### `GLOSSARY.md` — share the project's language

Define the project's domain terms. It stands alone, so readers can consult it from any other document. Load `domain-language` when available to write it.

### `AGENTS.md` — direct agents to required guidance

Use a short list under `# AGENTS` that says when to read what: name the task and link to the guidance the agent must read before acting. Cover the README, contributor guide, and glossary, and review as well as implementation. A rule that would make sense to a new teammate belongs in contributor or technical docs. Inline only rules about the agent itself, such as how to use its tools or what needs permission. If a rule gets missed, improve the trigger before copying the rule.

When creating entry points, see [a worked example](examples.md). For a requested audit, cleanup, or migration, follow [Review existing docs](migration.md).

## Nest entry points

Keep an area's guidance in its own folder, where someone changing that area will come across it. Start with a local `README.md`. Add a local `CONTRIBUTING.md`, `GLOSSARY.md`, or `AGENTS.md` when the area has its own rules, terms, or reading triggers.

- **Connect each type as its own tree.** Link each file to the nearest files of the same type below it, skipping folders that have none. Every glossary is then reachable from the root glossary, every contributor guide from the root contributor guide, and so on.
- **Say what each link covers.** "Billing: posting money to an account" tells someone working in another area when they need it.
- **Add to the parent.** Nested guidance applies along with its parents'. Repeat a parent's rule only to state an exception. Keep shared rules and terms in the closest common parent.

## Place supporting knowledge

Give a substantial procedure its own guide named for the outcome. Use the project's glossary for domain terms and decision records for consequential tradeoffs. Link from the entry points readers actually use.

Before adding text, ask what a competent newcomer would get wrong, miss, or repeatedly reconstruct. Prefer a usable default, check, or built-in help where it can carry the knowledge. Document the project-specific choice rather than inventorying scripts or narrating internals. Describe established policy; a suggestion or an observed pattern alone doesn't establish a rule.

## Maintain guidance as you work

- Make requested edits and maintain directly related guidance proactively, including during planning and design. Record settled decisions when made. Keep proposals and rollout tasks in work tracking. Standing instructions should work without the conversation or issue tracker.
- For unrelated problems, even in the same file, leave the text intact, identify the location and problem, and ask whether to fix it. Respect read-only requests.
- Load `writing` when available for prose. Replace superseded instructions and repair affected links. Preserve exceptions and unique knowledge. If guidance conflicts with implementation and the project doesn't establish which governs, ask.
- Check changed claims, commands, examples, and links against the project. Trace the relevant reader's path: can they find the guidance before they need it?
