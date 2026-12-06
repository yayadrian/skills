# Workflow and adaptation decisions

## Generated output

```text
.agents/skills/verify-my-app/
  SKILL.md
  features/
    README.md
    create-item.md
    search.md
  scripts/                 # only when a helper is useful
.claude/skills/verify-my-app -> ../../.agents/skills/verify-my-app
```

The `SKILL.md` covers Launch, Doctor, Drive, Evidence and Cleanup, plus Helpers when scripts exist. Features use pstack's four-section format: sub-features, user entry points, driving recipe, gotchas. Generated content uses actual commands and handles from the app; templates alone are not a proven deliverable.

Creation proves at least one mapped feature and discloses the rest. Maintenance reviews source and live-drives every mapped behavior and entry point. Evidence survives teardown and includes persistence readback where relevant. A source inspection, build or screenshot alone does not prove a user journey.

## T3 and mixed models

Each distributed skill carries its own host adapter and map contract, so it works when installed alone. Those reference copies must stay identical; the validator enforces that. The adapter uses live tool discovery and T3's current host instructions rather than guessed parameter schemas. Browser/device driving stays with the coordinator.

Model choice does not change the map format. With delegation authorized, source readers can use the providers/models/settings the user selected through T3; without delegation, the coordinator reads sequentially. The skills configure no fixed panel, model defaults or reasoning budgets.

## Maintenance outcomes

| Outcome | Meaning |
| --- | --- |
| clean | Full source/live coverage, no correction or unresolved product issue |
| changed | Full coverage, corrections re-proven, local diff or requested publication ready |
| blocked | A missing prerequisite, regression, ambiguity or delivery failure prevents completion |

An unreachable route is incomplete coverage. Partial corrections can exist alongside `blocked`. Product failures are reported, not hidden by changing expected behavior. Maintenance edits stay inside the verification skill directory. Publishing, scheduling and global installation require the corresponding user request; they are not automatic consequences of invoking the skill.

## Differences from upstream

- Shared project location replaces Cursor's fixed output root, with Claude discovery aliases.
- Runtime T3 adapter covers preview, device control, secrets and mixed-provider delegation.
- Sequential execution is supported; parallel readers are optional and subject to authorization.
- Automatic discovery is enabled using portable name/description frontmatter. Scope restrictions stay in the instructions.
- Local review is a valid maintenance handoff; a PR is created only when requested.
- Coverage explicitly tracks behaviors and entry points. Unreachable means blocked coverage, not verified success.
- Startup failure does not silently expand into product fixes.

Original source and license: [NOTICE](../NOTICE.md).
