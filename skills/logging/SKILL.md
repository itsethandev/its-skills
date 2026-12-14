---
name: logging
description: Use when starting an application or service, planning or implementing features, diagnosing or fixing bugs, refactoring or removing operations, or reviewing or changing application logs.
---

# Logging

A good log answers a question about a specific attempt without making someone reconstruct it from messages scattered across helpers. Decide what needs to be observable before adding log calls.

## Choose and maintain logging seams

A **logging seam** is the boundary that knows the final application outcome of an operation, such as a request, job run, or CLI command. Find it by following the work through retries, fallbacks, and early returns. The seam is where those paths resolve, not necessarily the entry point.

Review the affected operations as part of the task, even when the user hasn't mentioned logging.

1. **Identify the operational question.** What would someone need to know about a specific attempt, and what decision or investigation would the answer support? A parser test can check which rows are invalid. An operator deciding whether to rerun an import needs to know how many rows it accepted or rejected.
2. **Check existing coverage.** Read the project's logging conventions and inspect application and platform records. Could two attempts produce the same record but require different investigation or recovery? If so, add the smallest fact that distinguishes them, such as the failed stage, a reason code, or whether an external action was attempted. Prefer refining an existing record. Skip new instrumentation when there's no operational question or existing evidence already answers it.
3. **Revisit records as operations change.** Correct misleading outcomes, move records to where the result is known, consolidate duplicates, and remove obsolete records. Before changing or retiring a record, check which alerts, queries, dashboards, or other consumers rely on it and preserve their contracts.
4. **Report material changes before implementing them.** Briefly tell the user what you plan to change, where the outcome is known, and why. Proceed with changes within the requested scope without waiting for separate logging approval. Keep routine decisions to leave logging alone private.

For example: "I'll replace the per-retry errors with a single import result after retries finish. The final outcome and retry count will distinguish a recovered import from one that exhausted its attempts."

When diagnosing a bug, ask whether the production records would have revealed the failure. Remove temporary probes after the investigation. If a lasting gap remains, propose the smallest change that would make a recurrence diagnosable.

## Record what happened

- **For operations selected for logging, emit one structured completion record per attempt.** Cover normal and unsuccessful outcomes, including expected rejections. Fold facts from internal steps into the completion record instead of repeating the outcome in helpers and wrappers. Retries within a run contribute facts to that run; a separately scheduled rerun gets its own record. A logging failure must not change the result.
- **Choose fields for the question.** Identify the operation, state the outcome and elapsed time, and include a correlation identifier if you need to follow a specific attempt across boundaries. Add facts such as counts or reason codes rather than dumping inputs or outputs. Keep credentials and sensitive payloads out of logs, including debug logs.
- **Give extra records a separate job.** Record the start of a long-running job if operators need to distinguish "never started" from "started but never finished."

## Choose severity from the final outcome

Outcome says what happened; severity says whether it warrants attention. Classify the application's final result, not whether a helper threw or the framework reported success.

- **Info — the operation behaved as designed.** Use it for ordinary completions, including expected rejections and partial results. An import that skips invalid rows as designed is `info`, even though it didn't import every row. If a retry restores normal service, record the retry count without raising severity just because an intermediate attempt failed.
- **Warning — something unexpected degraded the result, but it is still usable.** A catalog refresh that unexpectedly serves an acceptable but stale snapshot is a warning. Record why it fell back.
- **Error — an unexpected failure prevented the intended result, and no usable fallback was delivered.** A catalog refresh that exhausts its retries and has no acceptable snapshot is an error.

**Debug is for opt-in diagnostic detail, not completion records.** Use it for facts you need during an investigation, such as the delay chosen before each retry. Keep facts needed to explain the final outcome, such as the total retry count, in the completion record at the normal production log level.

## Verify what reaches the reader

When logging changes, run representative outcomes at the normal production log level in a safe environment. Inspect the records at the log destination: each finished attempt selected for logging should have one completion record with the right outcome and enough context to answer the operational question. Check that retired records are gone. Exercise rejections, retries, and fallbacks where they affect the answer. An import that retries twice and then succeeds should produce one successful completion with a retry count of two, not three completions.

Add automated coverage when the record is a contract that an alert, query, or downstream consumer relies on. Test the fields that consumer needs, not the logger calls or message wording it doesn't use.

If the work establishes a project-wide convention, document it in the project's own guidance so contributors can follow it without this skill.
