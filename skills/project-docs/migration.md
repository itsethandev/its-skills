# Review existing docs

For an audit, report findings and proposed changes. For a requested cleanup or migration, apply changes within the agreed scope. Preserve the project's adopted conventions unless the user asks to change them.

## Trace the existing paths

Start where a user, contributor, or agent would begin. Follow each relevant task to its outcome. Search beyond the links for unlisted guides, nested instructions, and references to files or headings that may move. Check procedures against scripts, configuration, and CI.

## Reassess before moving

Evaluate each passage independently. A document can be obsolete while one warning in it remains essential.

- Keep useful guidance where readers already find it. Repair a missing route before creating a second explanation.
- Move misplaced guidance to its owner. Preserve prerequisites, exceptions, and rationale that change what readers do. Reassess the destination as a whole after merging.
- Remove proven duplicates and obsolete steps. Check whether a less common workflow still relies on them. Age, missing links, and absence from code are insufficient evidence for deletion.
- Preserve intentional historical records, such as decision records and changelogs. Retire obsolete guidance without creating new historical documents to house it. Ask before dropping unique information whose value or authority remains uncertain.

When a recurring instruction could become a default, abstraction, or automated check, identify the change that would let the project retire it. Keep the instruction until the replacement covers it.

## Verify the result

Account for each removed section in the diff: where did its useful content go, or what made it obsolete? Check incoming links, anchors, and relative links inside moved content. Retrace the affected tasks, including the paths an implementer and a reviewer would follow. Report unresolved conflicts and any procedures you couldn't verify.
