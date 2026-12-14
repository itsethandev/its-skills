---
name: proving-ground
description: Evaluate whether an ItsSkills skill changes agent behavior. Use when asked to test a skill in practice, compare revisions, or investigate missed invocations or unexpected results.
metadata:
  internal: true
---

# Proving Ground

Test what agents do when the skill is available. A successful load, a convincing explanation, and a correct result are three different observations.

Run experiments when requested, not as a routine check for wording changes. Keep fixtures, prompts, and results outside the repository.

## Design a fair comparison

1. State the hypothesis as an observable difference. What should change, what must still work, and what would count against the hypothesis? Decide how to score reasonable alternatives before seeing results.
2. Start with two scenarios, each with one control and two agents offered the skill. Respect the user's budget. Vary one relevant condition, such as an existing convention, or test a nearby task where the skill should stay out of the way.
3. Build small, working projects using representative stacks, real dependency versions, and synthetic data. Verify the baseline. Mock external effects, not the decision under test. Check who owns that decision: if a component handles it internally, the application may never need to make it.
4. Write a natural user request. If the behavior should emerge incidentally, ask for the larger feature. Keep the hypothesis, preferred solution, skill name, and scoring criteria out of the request and project. Give every agent in a scenario the same task, constraints, and starting files.
5. Prepare independent checks outside the project. Exercise the behavior that could be lost by taking a shortcut. Where practical, verify the checks against a working solution and a plausible failure.

## Run blind trials

Use fresh OpenCode sessions with the same model, agent, and background skills. For each scenario, create a directory containing `project/` and a sibling `request.txt`. Use self-contained projects with no credentials, links to shared writable files, or remotes. Install dependencies before copying. The runner snapshots each project in a local Git repository.

From the ItsSkills root, run the bundled helper with the skill directory and scenario directories:

```sh
python3 .agents/skills/proving-ground/scripts/run.py skills/<id> <scenario-a> <scenario-b>
```

Use `--prepare-only` to verify isolation without launching model sessions. See `--help` for repeat counts and model selection. The runner prints a temporary results directory. Each trial has a private project copy, a prompt snapshot, a JSONL event log, stderr, and a summary of observed skill calls. The runner controls skill availability, not filesystem or network access.

For automatic invocation, never prompt or preload the skill. For a manual skill, compare the normal user invocation with an equivalent unassisted request in a separate experiment. Report that as an instructed trial, not automatic discovery.

## Judge the evidence

- **Exposure and invocation:** Verify the intended skill was available only where expected. Check successful skill calls and whether they preceded the relevant decision. Flag contamination, failed sessions, and blocked tools separately from behavioral misses.
- **Behavior:** Inspect the actual changes, commands, sources consulted, and user-facing response. Distinguish finding guidance from adopting it. Check for justified departures and unnecessary side effects.
- **Correctness:** Run the same independent checks on every result, including controls. If an agent chose a valid alternative, test at the appropriate boundary. A failing test harness is not a failing implementation. Compare maintenance costs only among solutions that satisfy the requirements.

Report counts with denominators by scenario and group, concrete differences, and limits on interpretation. If controls already succeed, report no demonstrated advantage. Treat small samples as directional evidence. Keep raw logs local.

Before revising a skill, challenge the scenario: did the prompt give away the answer, did another dependency make the choice, or did the rubric reject a sound alternative? Change instructions only when the evidence points to a generalizable gap and the user wants a revision. Rerun with fresh sessions and unchanged fixtures, prompts, and checks. Use a different scenario to check transfer before tuning further.
