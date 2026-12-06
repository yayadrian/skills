# Feature-map contract

Adapted from pstack's [worked example](https://github.com/cursor/plugins/tree/main/pstack/skills/create-verification-skill/references/feature-map-example). This is an agent's navigation and verification reference, written from the user's perspective.

## Index

`features/README.md` names baseline prerequisites, fixture state, instance identity, control tools, evidence location, cleanup conventions, and links to every feature file. State scope: which surfaces are mapped and which discovered areas remain unmapped. A map is not evidence that every feature has passed.

## Feature files

Use one H1 title, a short description, and these four H2s in order:

1. `Sub-features`: stable short IDs and a sentence describing each behavior.
2. `How to get to it (user POV)`: all known entry points, including routes, menus, shortcuts or CLI commands.
3. `Driving it with <harness>`: replace `<harness>` with the actual tool name. Start with prerequisites. Pair each action with an exact verified tool/command and expected observable result. Cover happy paths and the relevant empty, cancel or error states. Name evidence artifacts and a second view for persistence proof.
4. `Gotchas`: focus traps, auth/entitlement/OS requirements, fixture collisions, asynchronous readiness and cleanup hazards.

Keep architecture and implementation walkthroughs elsewhere. Source references supporting maintenance findings belong in the coverage report; a user recipe should not require understanding internal modules.

## Example behavior

For a note editor, map toolbar creation and the keyboard shortcut separately. Specify that the shortcut works outside editable fields. Enter a title/body, save, return to the list, reopen, and compare both saved values. A save toast alone does not establish persistence. Cancel a new draft and confirm it is absent from the list.

Replace this description with the app's actual selectors and commands when generating a skill; it is not an executable recipe.

## Coverage record

Keep run evidence outside disposable data; record:

| Feature / behavior | Entry point | Source evidence | Live result | Artifact |
| --- | --- | --- | --- | --- |
| create / save | toolbar | source path and lines | passed, failed, unreachable, or untested | action transcript and readback |

Every mapped behavior and entry point needs an explicit status. Report omissions; never mark an untested shortcut passed because a toolbar button worked. Record prerequisites and attempted actions for unreachable paths. Cleanup must preserve the evidence, including failures. Generated skills start with at least one feature exercised; a maintenance sign-off requires full mapped coverage.
