# Verification record

Checked on 2026-12-06 in T3 Code on macOS by the authoring Codex agent. This record establishes packaging and a manual CLI workflow exercise, not universal correctness across agents, models or applications.

## Packaging and installation

- Both skills passed the skill-creator `quick_validate.py` frontmatter/naming check.
- `python scripts/validate.py` passed: portable metadata, bundled MIT licenses, local documentation links, self-contained skill links and identical shared reference copies.
- All eight `unittest` cases passed. They cover complete resolving installation links, refusing files/directories/broken symlinks without partial installation, rollback on a mid-install filesystem error, refusing redirected discovery roots, rejecting missing references, rejecting links into another skill, and rejecting malformed YAML.
- Installation was exercised only in temporary directories. No skills were installed in the user's global or project agent roots.
- The T3 session exposed the documented preview, device, secret and orchestration tool names. Host discovery paths were checked against the official documentation linked in the installation guide. This is an availability/schema review, not an executed browser, device or delegation test.

## Manual create and maintain exercise

Used the [Notes CLI fixture](../evals/notes/notes.py), inspected its source and `--help`, then followed the create skill to write an isolated `verify-notes` skill, two feature files and a Claude discovery alias. The generated instructions describe Launch, Doctor, Drive, Evidence and Cleanup. Evidence is stored separately from disposable data.

| Scenario | Observed result | Workflow outcome |
| --- | --- | --- |
| Create skill | Seven commands; create/show/list, title trimming and errors exercised; saved title/body independently read back | Creation proven for that feature; search disclosed as untested initially |
| Accurate map | Eleven commands; create/show/list plus matching, case-insensitive and empty search; source read for both feature files | clean |
| Stale command | Documented `--name` failed with exit 2; actual CLI/source require `--title` | Confirmed harness/doc drift |
| Corrected command | Documentation restored, eleven-command pass succeeded; product source hash unchanged | changed, local-only handoff |
| Broken persistence | Isolated broken product copy returned successful create JSON; separate show exited 1 with `note not found` | blocked, product defect reported; map not weakened and broken product copy not repaired |
| Missing runtime command | Required interpreter probe failed with exit 127 | blocked; no completion claim for that prerequisite |

Six disposable data directories were removed. All six JSON action transcripts survived cleanup. No long-lived process or service was started. The original fixture source stayed unchanged; the deliberately broken copy was discarded after evaluation.

Local evaluation output is under `.artifacts/evaluation/` (gitignored), including the generated skill and `.verify-evidence/` transcripts. The public repository includes the fixture and [evaluation rubric](../evals/README.md), rather than machine-specific runtime artifacts. Rerun the rubric in a new isolated workspace to evaluate another agent or model.

## Limits

- No independent evaluating agent or cross-model/provider matrix was run.
- No claim that Claude Code or OpenCode loaded the skills in a live session; that requires opt-in installation and a fresh session in each provider.
- No browser UI, simulator, physical device, external service or mixed-provider delegate was driven in this exercise.
- CLI fixture success does not prove an application's generated map. Each generated app skill must execute its own proof and disclose remaining coverage.
- Static CI checks cannot establish instruction quality. Use the behavioral rubric after changes and record actual tools/models and evidence.
