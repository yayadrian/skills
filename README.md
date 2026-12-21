# Skills

Skills for T3 Code with Claude Code, Codex and OpenCode. The two verification skills are adapted from [Lauren Tan's pstack](https://github.com/cursor/plugins/tree/main/pstack); `epic-loop` is original.

- **create-verification-skill** inspects a project, creates a reusable app-control skill and feature map, then executes at least one feature recipe.
- **maintain-verification-skill** checks an existing map against source and the running app, corrects documentation/harness drift, and reports product regressions separately.
- **epic-loop** plans and builds a multi-story epic with subagents. A lead runs builders, independent verifiers and one parallel round of multi-model reviewers, sized to each story's risk, and a retro after each epic improves the skill. Each project keeps its settings in `.claude/epic-loop/profile.md`.

The maps are shared across agents and models. They describe user journeys, stable entry points, exact driving steps and observable proof. T3 supplies orchestration and interactive tools; no fixed model names, paid services, routing hooks or other pstack plugins are required. Both workflows can run sequentially.

## Install

Clone this repository, then install the two verification skills using the [installation guide](docs/installation.md). Installation is opt-in; cloning does not change agent settings.

The installer doesn't link `epic-loop`. Link it yourself, for example `ln -s "$PWD/skills/epic-loop" ~/.claude/skills/epic-loop`, so retros can commit their improvements back to this repository.

## Use

In a target application repository, ask:

```text
Use create-verification-skill to build a feature map for this app.
Use T3's browser/device tools where applicable. Prove one feature end to end.
```

Later:

```text
Use maintain-verification-skill to audit this app's verification map.
Cover every mapped behavior and entry point. Keep changes local for review.
```

In Codex, select `$create-verification-skill` or `$maintain-verification-skill`; in Claude Code use `/create-verification-skill` or `/maintain-verification-skill`. In OpenCode ask for the skill by name. Session discovery and tool availability must be confirmed in the host being used.

Generated skills normally live in `.agents/skills/verify-<app>/`, with a Claude discovery link into `.claude/skills/`. The map and harness remain project-local. See [workflow and outcomes](docs/workflow.md), [verification evidence and limitations](docs/verification.md), and [upstream attribution](NOTICE.md).

## Development checks

Requires Python 3.10+ and the pinned development dependency:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python scripts/validate.py
.venv/bin/python -m unittest discover -s tests -v
```

The validator checks discoverable frontmatter, bundled references, local Markdown links and consistent adapter copies. These checks do not establish agent behavior or runtime support. See the verification document for what was actually exercised.

## License

MIT. Lauren Tan's original copyright and permission notice are retained in [LICENSE](LICENSE) and within each adapted skill. `epic-loop` carries its own MIT licence. This is an independent adaptation, not an official pstack or T3 release.
