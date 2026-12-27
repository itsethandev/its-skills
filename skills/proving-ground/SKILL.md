---
name: proving-ground
description: Use when asked to test whether agents find and follow guidance, investigate missed skill invocations, or compare how changes to instructions, project structure, or tooling affect agent behavior.
---

# Proving Ground

Give fresh agents the same task under different conditions. Identify which decisions changed and whether the change helped the user.

Run experiments only when requested. Respect the user's budget and permissions. Keep fixtures, prompts, checks, and raw results local and outside the repository.

## Design a fair comparison

1. State the hypothesis as an observable difference. Which decision should change, why does it matter, what must still work, and what would count against the hypothesis? Decide how to score reasonable alternatives before seeing results.
2. Choose a baseline that answers the question. Use the current revision to test an edit, or omit the guidance to test its value. Vary one thing per comparison. If several changes ship together, attribute the result to the combination unless you test them separately.
3. Start with two scenarios, each with one baseline run and two runs per alternative. Vary a relevant condition across scenarios, such as an existing convention, or include a nearby task where the guidance should stay out of the way.
4. Build the smallest working example that preserves the real decision and the usual path to the guidance. Use representative dependencies and synthetic data. Mock external effects. Verify each starting state and check who owns the decision: a dependency may already handle it.
5. Write a natural request. If the behavior should emerge incidentally, ask for the larger feature. Keep the hypothesis, preferred solution, and scoring criteria out of the request and fixtures. Preserve the guidance being tested in its normal location.
6. Prepare independent checks for the user's outcome and the behavior that a shortcut could break. Where practical, verify the checks against a working solution and a plausible failure.

For example, ask agents to add a delivery preview panel. Compare the existing project, the project with a plugin guide, and the same guide linked from `AGENTS.md`. The first comparison tests the guide's value; the second tests the pointer. Check whether agents used the registry and whether the panel actually works. If a lint rule enforces registration, record whether agents chose the registry initially or switched after a lint failure.

## Run blind trials

Give each trial a fresh session and a private working copy without credentials, remotes, or links to shared writable files. Hold the model, agent, tools, background instructions, request, and starting files constant except for the intended differences.

Before launching, verify that each agent has access to the intended version of the guidance and that it is absent where required. Check inherited instructions, global skill installations, and shared state for leaks between trials.

For automatic discovery, leave the agent to find the guidance unaided. For explicit invocation, compare the normal user invocation with an equivalent unassisted request in a separate experiment. Report that as an instructed trial.

For each trial, record the scenario and condition. Retain the starting state, request, session events, final response, and resulting work so you can reconstruct when the agent made each decision.

## Judge the evidence

Flag contamination, failed sessions, and blocked tools separately from behavioral misses. For every usable trial, inspect the evidence in order:

- **Discovery:** Was the guidance supplied automatically, opened, or successfully invoked before the decision? Mark discovery unknown when the trace cannot establish it. A matching result alone proves little about what the agent read.
- **Adoption:** Inspect the actual edits, commands, and response. Record justified departures, corrections after feedback, and unnecessary side effects.
- **Correctness:** Run the same independent checks on every result, including baselines. Test valid alternatives at the appropriate boundary. A failing test harness is not a failing implementation.
- **Impact:** Compare outcomes against the baseline. Identify which differences mattered, including regressions. Compare maintenance costs only among correct solutions. If the baseline already achieves the target equally well, report no demonstrated advantage for that behavior.

Report counts with denominators by scenario and condition, concrete examples, exclusions, and limits on interpretation. Treat small samples as directional evidence. Say what the comparison supports and what remains uncertain.

Before recommending a revision, challenge the scenario: did the prompt give away the answer, did another component make the choice, or did the rubric reject a sound alternative? Revise only when the evidence points to a generalizable gap and the user wants a revision. Rerun with fresh sessions and unchanged scenarios, prompts, and checks. Use a different scenario to check transfer before tuning further.
