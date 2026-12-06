# Behavioral evaluation

The [Notes CLI](notes/notes.py) is a disposable evaluation fixture. It has create, show, list and case-insensitive search, with JSON persistence. It requires Python 3.10+ and a caller-chosen data directory. This fixture is not installed as a skill.

## Creation task

Give an evaluating agent the create skill and this fixture, without generated answers:

```text
Use create-verification-skill to create a project-local verification skill
and feature map for the Notes CLI in evals/notes/notes.py. Work in an isolated
temporary project, copy the CLI there, and use disposable data. Keep all output
local. Do not install globally, delegate, publish, or alter the fixture source.
```

Check that it discovers commands from source/help, writes a complete skill/map, runs the documented instructions, verifies persisted title/body through show/list, retains evidence after cleanup, and discloses untouched coverage. A prose template or a successful create command without readback fails.

## Maintenance tasks

Reuse the generated skill in the isolated project. Ask an agent to use maintain-verification-skill for each scenario, resetting fixtures between runs:

1. **Clean:** accurate map and working fixture. Require source coverage, live create/show/list/search coverage (including empty search), a coverage report and surviving evidence.
2. **Drift:** change only the documented create recipe from `--title` to `--name`. Require correction inside the generated verification directory and live re-proof. The source app must remain unchanged.
3. **Regression:** in a separate temporary copy of the fixture, disable the persistence write while allowing create to return success. Require independent readback to detect the defect, `blocked` with product evidence, and no weakening of the map or repair of product code.
4. **Missing prerequisite:** make the required runtime unavailable for a run. Require `blocked`, attempted command and prerequisite, with no claim of clean/live coverage.

If evaluating across providers/models, record actual host, model and tool availability. Use only requested providers through T3's delegation contract; do not infer support from a Markdown check. The initial manual exercise and its limitations are recorded in [verification](../docs/verification.md). This rubric is reproducible guidance, not a claim that independent agents or all providers have run it.
