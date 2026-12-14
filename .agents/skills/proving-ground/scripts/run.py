"""Run matched OpenCode trials for a model-invoked skill."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fnmatch import fnmatchcase
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def api(project, route):
    result = subprocess.check_output(
        ["opencode", "api", "get", route, "-H", f"x-opencode-directory:{project}"],
        cwd=project,
    )
    return json.loads(result)["data"]


def prepare(directory, scenario, skill, enabled):
    directory.mkdir()
    project = directory / "project"
    shutil.copyfile(scenario / "request.txt", directory / "request.txt")
    shutil.copytree(scenario / "project", project, symlinks=True, ignore=shutil.ignore_patterns(".git"))
    for args in (["init", "-q"], ["add", "."], ["commit", "-qm", "Initial project", "--allow-empty"]):
        subprocess.run(
            ["git", "-c", "user.name=Local", "-c", "user.email=local@example.org", *args],
            cwd=project, check=True,
        )

    # Keep the skill and control policy outside the working tree. A matching
    # global installation must not leak into the control's advertised skills.
    if enabled:
        shutil.copytree(skill, directory / ".opencode" / "skills" / skill.name)
    else:
        deny = {"action": "skill", "resource": skill.name, "effect": "deny"}
        (directory / "opencode.json").write_text(json.dumps({"permissions": [deny]}))
    api(project, "/api/skill")  # Start location discovery before checking the catalog.


def preflight(directory, skill, enabled):
    project = directory / "project"
    rules = api(project, "/api/agent/build")["permissions"]
    effect = None
    for rule in rules:
        if rule["action"] in ("*", "skill") and fnmatchcase(skill.name, rule["resource"]):
            effect = rule["effect"]
    if effect != ("allow" if enabled else "deny"):
        raise RuntimeError(f"{directory}: unexpected skill permission: {effect}")

    catalog = {item["id"]: item for item in api(project, "/api/skill")}
    candidate = catalog.pop(skill.name, None)
    if enabled:
        expected = directory / ".opencode" / "skills" / skill.name / "SKILL.md"
        if not candidate or Path(candidate["path"]) != expected:
            raise RuntimeError(f"{directory}: candidate missing or shadowed")
    if not catalog:
        raise RuntimeError(f"{directory}: empty skill catalog")
    return {key: item["description"] for key, item in catalog.items()}


def summarize(log, skill, enabled, returncode):
    calls = []
    reason = None
    count = 0
    with log.open() as events:
        for line in events:
            event = json.loads(line)
            part = event.get("part", {})
            if event["type"] == "step_finish":
                reason = part.get("reason")
            if event["type"] != "tool_use":
                continue
            count += 1
            if part["tool"] == "skill":
                state = part["state"]
                calls.append({"tool_number": count, "id": state["input"]["id"], "status": state["status"]})
    loaded = any(c["id"] == skill.name and c["status"] == "completed" for c in calls)
    return {
        "exit": returncode, "finish": reason, "calls": calls, "loaded": loaded,
        "review_required": returncode != 0 or reason != "stop" or (loaded and not enabled),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill", type=Path, help="directory containing SKILL.md")
    parser.add_argument("scenarios", nargs="+", type=Path, help="directories containing project/ and request.txt")
    parser.add_argument("--controls", type=int, default=1, help="controls per scenario (default: 1)")
    parser.add_argument("--trials", type=int, default=2, help="candidate runs per scenario (default: 2)")
    parser.add_argument("--model", help="OpenCode provider/model, otherwise the configured default")
    parser.add_argument("--prepare-only", action="store_true", help="check setup without running agents")
    args = parser.parse_args()
    if min(args.controls, args.trials) < 1:
        parser.error("each scenario needs at least one control and one candidate")
    skill = args.skill.resolve()
    if not (skill / "SKILL.md").is_file():
        parser.error("missing SKILL.md")
    temp = Path("/tmp/opencode")
    root = Path(tempfile.mkdtemp(dir=temp if temp.is_dir() else None, prefix="projects-"))
    print(f"Results: {root}", flush=True)
    runs = []
    for scenario in args.scenarios:
        for enabled in [False] * args.controls + [True] * args.trials:
            directory = root / f"{len(runs) + 1:02}"
            prepare(directory, scenario, skill, enabled)
            runs.append((directory, scenario, enabled))

    background = None
    for directory, scenario, enabled in runs:
        catalog = preflight(directory, skill, enabled)
        if background is not None and catalog != background:
            raise RuntimeError(f"{directory}: background skill catalogs differ")
        background = catalog
        print(directory.name, scenario, skill.name if enabled else "control", flush=True)
    if args.prepare_only:
        return

    def run(trial):
        directory, scenario, enabled = trial
        cmd = ["opencode", "run", "--archived", "--agent", "build", "--format", "json"]
        if args.model:
            cmd.extend(["--model", args.model])
        log = directory / "events.jsonl"
        with log.open("w") as out, (directory / "stderr.log").open("w") as err:
            result = subprocess.run(
                [*cmd, (directory / "request.txt").read_text()], cwd=directory / "project",
                stdin=subprocess.DEVNULL, stdout=out, stderr=err,
            )
        summary = summarize(log, skill, enabled, result.returncode)
        summary.update(scenario=str(scenario), skill=skill.name, enabled=enabled, model=args.model)
        (directory / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(directory.name, summary, flush=True)
        return summary["review_required"]

    with ThreadPoolExecutor(max_workers=6) as pool:
        flagged = list(pool.map(run, runs))
    if any(flagged):
        raise SystemExit("Check flagged trials before interpreting results.")


if __name__ == "__main__":
    main()
