---
name: logging
description: Plan and verify operation logging. Use when planning a feature or bug fix that could affect what operators need to observe, or when adding or revising application logs.
---

# Logging

A good log answers a question about a specific attempt without making someone reconstruct it from messages scattered across helpers. Decide what needs to be observable before adding log calls.

## Agree on the logging seams

A **logging seam** is the boundary that knows the final application outcome of an operation, such as a request, job run, or CLI command. Find it by following the work through retries, fallbacks, and early returns. The seam is where those paths resolve, not necessarily the entry point.

1. **Check existing coverage.** Read the project's logging conventions and inspect application and platform records for the operations in scope. Reuse a record if it already answers the question.
2. **Confirm new or changed seams before instrumenting them.** For each candidate, name the operation, where its outcome is known, and the question the record should answer. Reuse established seams without reconfirming them.

For example: "Customer import, after retries: did the run finish, how many rows did it import or reject, and how many times did it retry?" A parser test can check which rows are rejected without adding a log to the parser.

## Record what happened

- **One structured completion record per meaningful attempt.** Cover normal and unsuccessful outcomes, including expected rejections. Fold facts from internal steps into the completion record instead of repeating the outcome in helpers and wrappers. Retries within a run contribute facts to that run; a separately scheduled rerun gets its own record. A logging failure must not change the result.
- **Choose fields for the question.** Identify the operation, state the outcome and elapsed time, and include a correlation identifier if you need to follow a specific attempt across boundaries. Add facts such as counts or reason codes rather than dumping inputs or outputs. Keep credentials and sensitive payloads out of logs, including debug logs.
- **Give extra records a separate job.** Record the start of a long-running job if operators need to distinguish "never started" from "started but never finished."

## Choose severity from the final outcome

Outcome says what happened; severity says whether it warrants attention. Classify the application's final result, not whether a helper threw or the framework reported success.

- **Info — the operation behaved as designed.** Use it for ordinary completions, including expected rejections and partial results. An import that skips invalid rows as designed is `info`, even though it didn't import every row. If a retry restores normal service, record the retry count without raising severity just because an intermediate attempt failed.
- **Warning — something unexpected degraded the result, but it is still usable.** A catalog refresh that unexpectedly serves an acceptable but stale snapshot is a warning. Record why it fell back.
- **Error — an unexpected failure prevented the intended result, and no usable fallback was delivered.** A catalog refresh that exhausts its retries and has no acceptable snapshot is an error.

**Debug is for opt-in diagnostic detail, not completion records.** Use it for facts you need during an investigation, such as the delay chosen before each retry. Keep facts needed to explain the final outcome, such as the total retry count, in the completion record at the normal production log level.

## Verify what reaches the reader

Run representative outcomes at the normal production log level in a safe environment. Inspect the records at the log destination: each finished attempt should have one completion record with the right outcome and enough context to answer the agreed question. Exercise rejections, retries, and fallbacks where they affect the answer. An import that retries twice and then succeeds should produce one successful completion with a retry count of two, not three completions.

Add automated coverage when the record is a contract that an alert, query, or downstream consumer relies on. Test the fields that consumer needs, not the logger calls or message wording it doesn't use.

If the work establishes a project-wide convention, document it in the project's own guidance so contributors can follow it without this skill.
