# Issue tracker: GitHub

The issue tracker is [GitHub Issues](https://github.com/ItsEthanDev/its-skills/issues)
for `ItsEthanDev/its-skills`. Use `gh` with an explicit repository argument, or the
repository-qualified API paths below.

Authentication must be configured before remote operations. Documentation of
an operation is not authorization to execute it.

## Standing documentation

Keep standing project documentation about the current design and procedures.
Historical verification evidence, migration progress, and transitional work belong
in the issue tracker. Keep accepted conventions, required procedures, and decision
rationale in their project-owned documents so the tracker is dispensable.

Link to the tracker only for general discovery, as in this guide's introduction.
Standing documentation must not link to specific issues or pull requests, or
direct readers to search the tracker for topic-specific context. These
restrictions do not apply to tickets or other active work in the tracker.

## Common operations

```sh
gh issue create --repo ItsEthanDev/its-skills --title "..." --body-file body.md
gh issue view NUMBER --repo ItsEthanDev/its-skills \
  --json number,title,body,labels,comments,assignees,state
gh issue list --repo ItsEthanDev/its-skills --state open \
  --json number,title,body,labels,assignees
gh issue comment NUMBER --repo ItsEthanDev/its-skills --body-file answer.md
gh issue edit NUMBER --repo ItsEthanDev/its-skills --add-label "LABEL"
gh issue edit NUMBER --repo ItsEthanDev/its-skills --remove-label "LABEL"
gh issue close NUMBER --repo ItsEthanDev/its-skills --comment "Resolution summary"
```

Replace uppercase arguments with actual values. Use
[triage labels](triage-labels.md) for implementation tickets.

When instructed to publish a spec or fetch a ticket, use this repository's issues.
Read comments as well as the body when loading a ticket.

## Native relationships

Use native sub-issues and blocking dependencies. Inspect installed CLI help
before using relationship flags; otherwise use the native API.

API relationship writes use database issue IDs, not displayed issue numbers.
Obtain an ID with:

```sh
gh api repos/ItsEthanDev/its-skills/issues/NUMBER --jq .id
```

Attach an existing child to its parent:

```sh
gh api --method POST repos/ItsEthanDev/its-skills/issues/PARENT/sub_issues \
  -F sub_issue_id=CHILD_DATABASE_ID
```

Record that a child is blocked by another issue:

```sh
gh api --method POST \
  repos/ItsEthanDev/its-skills/issues/CHILD/dependencies/blocked_by \
  -F issue_id=BLOCKER_DATABASE_ID
```

If GitHub lacks the relevant native capability, record `Part of #NUMBER`
and `Blocked by: #NUMBER` in child bodies, and maintain an ordered child task
list in the parent. Missing CLI flags alone do not justify this fallback.
Authentication, permission, and transient failures are blockers, not evidence
that native relationships are unavailable.

## Verification limits

See the [quickstart](../quickstart.md#verify-a-change) for local repository
verification. Local checks do not establish authentication, remote label
existence, or support for native relationship operations. Confirm the relevant
capabilities before using them.

## Maintenance

Changes to these conventions require explicit project-maintainer approval.
Keep this guide, the triage mapping, and their README and agent-entry-point links
consistent. Remote tracker changes require separate authorization.
