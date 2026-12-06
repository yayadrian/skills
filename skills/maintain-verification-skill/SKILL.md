---
name: maintain-verification-skill
description: Audit and update an existing app verification skill and feature map using source review and live feature coverage. Use when asked to maintain a feature map, audit verification instructions, or correct harness drift.
license: MIT
---

# Maintain a verification skill

Adapted from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack). See [provenance](references/provenance.md).

Read [host integration](references/hosts.md) for tools and delegation and the [feature-map contract](references/feature-map.md) for coverage. Maintain one shared map across Claude, Codex and OpenCode. Only edit the target verification skill's directory: its instructions, feature map and owned helpers. Preserve unrelated edits. Product repairs are a separate task.

## Find and inspect the target

Locate project skills with Launch/Drive instructions and a `features/` map, resolving symlinks so aliases do not count as separate targets. Honor a named target. If several distinct candidates remain, ask which; if none exist, point to `create-verification-skill` and stop.

Read the index and feature files. Check for missing, duplicate, dead or unindexed entries. Inspect recent source changes and concrete routes, commands and menus for new user-facing features omitted from the map; require a source path before claiming one is missing.

## Review each feature against source

Cover every feature file. Return for each: behavior summary, source paths and line references, suspected drift or none, and a concise live recipe covering its entry points and behaviors. Delegate read-only source review when allowed and useful; otherwise perform the same pass sequentially. Readers never edit or drive the app. Use the host reference for mixed-provider delegation; do not pick fixed model names or silently substitute providers.

Reconcile reports, spot-check suspected drift, and merge overlapping recipes into a practical sequence. Distinguish a changed product contract from a product regression using source, existing tests/docs and observed behavior; uncertainty is a finding, not permission to weaken expected results.

## Drive the app once, serially

The coordinating agent owns the live pass. Use the target skill's launch model: one isolated long-lived UI/server instance, or a fresh isolated data/session context per short-lived CLI drive. A source-only audit cannot produce `clean`.

- Doctor before the first drive, each new instance/session, and after unexpected results. If doctor cannot detect a stuck UI, reset or relaunch the owned instance.
- Exercise every mapped feature's documented behaviors and entry points. Track coverage by feature ID and entry point; one successful path does not verify another. Newly added recipes also need live coverage.
- Record exact actions and observable results, including persistence or external effects where relevant. Retain evidence from failures as well as successes.
- An unreachable feature needs the attempted route, actual blocker and unmet prerequisite. Mark it `unreachable`, never verified. Overall full coverage remains blocked until it can run.
- If doctor or driving fails because the instructions/helper drifted, correct it within scope and retry that affected recipe once after resetting invalid state. If it still fails, stop the dependent drive and report the blocker. Do not stop unrelated safe coverage unnecessarily.
- Clean up each failed attempt's residue. At final teardown remove only what the run created and confirm all evidence survives.

## Triage and hand off

- **Doc drift:** correct inaccurate descriptions or prerequisites after confirming the intended current behavior.
- **Harness gap:** repair an owned helper or recipe when working behavior cannot be driven. Re-drive every affected recipe; helpers must be executable and documented.
- **Product regression:** report source and runtime evidence. Do not change product code or make the map bless the regression.

Re-read changed files and review the diff for scope. Report exactly one outcome:

- **clean:** all mapped behaviors/entry points received source and live coverage, no confirmed product regression or unresolved uncertainty remains, and no correction is needed.
- **changed:** corrections are complete and re-proven, full coverage passed, and no product blocker remains. Include the diff and evidence. Commit/push/open one PR only if requested; local changes are a valid handoff.
- **blocked:** coverage, proof, or an authorized delivery step could not finish; a regression or unresolved ambiguity prevents sign-off. Report any partial corrections separately so they are not mistaken for complete verification.

Include a compact coverage table (feature, entry point, source, live result, evidence), confirmed drift, product findings, unverified areas, cleanup result, and delivery state. Store transient evidence outside disposable data and avoid committing credentials or runtime artifacts. A request for maintenance does not itself authorize scheduling, opening issues, sending messages, or changing global settings.
