---
name: create-verification-skill
description: Generate a project-local skill and feature map that launch, drive, and verify a real app. Use when asked to create a feature map or when a project needs repeatable UI, CLI, or service verification.
license: MIT
---

# Create a verification skill

Adapted from Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/main/pstack). See [provenance](references/provenance.md).

Write for an agent encountering this application for the first time. The deliverable is a runnable `verify-<app>` skill with a user-facing feature map and evidence from executing its instructions. Read [host integration](references/hosts.md) before choosing output locations, tools, or delegation. Read the [feature-map contract](references/feature-map.md) before writing feature files.

## Discover the app

Inspect repository instructions, launch scripts, routes, menus, commands, existing tests, and seed fixtures. Establish:

- What the user touches: web, desktop, mobile, CLI/TUI, service, or several surfaces.
- The actual local launch command, prerequisites, auth, migrations, fixtures, and usable readiness signal.
- Available control tools and existing harnesses. In T3 follow the host reference's browser/device rules; do not embed another agent's tool names or invent a CLI.
- Observable proof: action plus result, persistence readback, response bodies, terminal transcripts, logs, screenshots, or traces.
- Isolation: instance identity, ports, profiles, data directories, and concurrent-run limits.

Ask only for material facts the code and environment cannot supply. If startup fails, identify the blocker; do not silently expand into product repairs. A generated but unexecuted skill remains a draft. Use disposable fixtures; actions against real accounts or external services stay within the user's authorized scope.

## Generate one shared skill

Preserve an existing verification skill and its established location where practical; update rather than overwrite. Otherwise use `.agents/skills/verify-<app>/` as the canonical project directory and expose it to Claude as described in the host reference. Do not create separate maps per model.

Write `SKILL.md` with `name`, a specific `description`, and:

- **Launch:** literal commands, working directory, prerequisites, migrations and seed steps. A listening port is not sufficient if the app is not usable. Name the instance and teardown method. For a short-lived CLI, build once and run each drive with isolated data.
- **Doctor:** a read-only check for expected build, instance identity, data directory, readiness and auth. Run before driving and after unexpected results. If the process is healthy but the UI is wedged, reset or relaunch the owned instance.
- **Drive:** real tools and commands from this repository, with stable accessible names, routes or IDs. Distinguish T3 and standalone recipes if both are supported; verify each claimed recipe or mark it unverified.
- **Evidence:** capture actions and their results, artifact paths, and side-effect readbacks. Reopen saved values through a second user-facing view. Use the real path rather than internal setters or test-only endpoints. A dry-run's name is not proof that it avoids external effects.
- **Cleanup:** tear down only processes, tabs, sessions and disposable state created by the run. Retain evidence outside disposable data. Never kill by process name or close another user's session.
- **Helpers:** only if needed; ship executable scripts with documented invocations, dependencies, useful help and failure messages. Reuse existing tools rather than build thin wrappers.

Create `features/README.md` and one file per identified feature, starting with the main 3–5 when the app is large. State this initial scope and list discovered but unmapped areas. Follow the contract's four sections. Include every known entry point and an observable result for each covered behavior; source-derived claims remain unverified until exercised.

## Execute the generated instructions

Follow the generated Launch → Doctor → Drive → Evidence → Cleanup sequence for at least one mapped feature. Exercise its documented entry points and confirm persistence where applicable. After cleanup, check that evidence still exists. Clean up failed attempts too. Fix instructions or helpers within this skill's scope and rerun affected recipes; report product failures without rewriting the map to accept broken behavior.

Report the output path, discovery links, exact commands/tools run, verified feature IDs and entry points, evidence paths, cleanup result, and remaining unverified coverage. Call the skill proven only for the paths actually exercised. Point to `maintain-verification-skill` for upkeep; do not schedule it or install global configuration unless requested. Commit or publish only within the user's requested delivery scope.
