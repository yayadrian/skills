# Host integration

## One map, discoverable by each agent

Keep generated project skills under `.agents/skills/verify-<app>/` unless the project already has a canonical verification skill elsewhere. Codex and OpenCode discover `.agents/skills/`. Claude Code discovers `.claude/skills/`; expose the same canonical folder with a relative directory symlink there. On systems where symlinks are unavailable, install a copy and document the synchronization requirement. Do not maintain competing maps.

For example, after confirming the destination does not already exist:

```sh
mkdir -p .claude/skills
ln -s ../../.agents/skills/verify-my-app .claude/skills/verify-my-app
```

Use the actual generated name instead of `verify-my-app`. Do not overwrite an existing directory, file or broken symlink. Resolve aliases before searching for multiple verification targets. Keep supporting references within each distributed skill directory so a single-skill installation remains usable. Start a fresh session and confirm discovery for each host you intend to use; file placement alone is not a runtime loading test.

## T3 Code tools

Discover the tools available in the current session; read their schemas before calling them. T3's tool names may have a server namespace prefix. Follow the current host instructions if they differ from this reference. A provider does not automatically inherit every other provider's tools, credentials or session state.

- **Browser:** `preview_status` first; `preview_open` when no tab can be automated. Use snapshot-derived locators. Keep the user-visible T3 browser for requested browser work. Switch only when the tools are absent, opening reports unsupported, the user requests it, or two preview calls fail on the same step; quote the failure. Close tabs the run opened unless the user wants them retained. Never take over a human-controlled tab.
- **iOS/Android:** `device_list`, then `device_open` with `hostId` and `deviceId`. Use the returned device-bound `agent-device` command for launching, navigation and input; open the app before snapshots or input. Use `device_screenshot` for visual inspection. Build/install/log commands may use normal build tooling. Do not replace interactive device control with `simctl`, `adb`, SSH wrappers or another session unless the user explicitly requests that route. On failure quote the error, follow its advice once, then stop if it still fails.
- **CLI/TUI/services:** use available shell/PTY tools and existing harnesses; HTTP calls are suitable for service contracts. Preserve each command's output and exit status. UI recipes must still drive the UI.
- **Secrets:** when T3 provides `request_secret`, use it for a secret only the user can supply. Do not ask for tokens/passwords in chat or include them in evidence.

Do not hardcode version-specific tool parameter objects into a generated skill without checking the current schema. Record which tools were actually used and which alternatives remain untested.

## Delegation and model choice

These skills work sequentially. Do not spawn workers when delegation is disallowed. For an authorized parallel source review, keep all app driving in the coordinator and all readers read-only.

In T3, follow its orchestration instructions: use a native child only for the same provider with supported model/settings; use `delegate_task` for another provider, requested settings, or a separate checkout. Call `orchestrator_capabilities` before the first delegate and use returned provider IDs, model IDs and valid options. Carry the user's model choices and budget into the request; no model leaderboard or hardcoded defaults. If the requested provider/model is unavailable, report it rather than silently replacing it.

Give each reader a bounded feature file, relevant repository paths, and the required return shape. Follow a delegate's returned `next` instructions rather than polling or sleeping. Cancel work no longer needed with `task_cancel`. Never create top-level threads or shell worktrees as a substitute for a child task. Children must not delegate further unless their task explicitly permits it.

Outside T3, use only native tools actually exposed by Claude Code, Codex or OpenCode. If no suitable delegation tool is available, read the source sequentially and disclose that mode. Standalone browser/device tools require a separate verified recipe; do not claim T3 tool availability outside T3.

## Sources

Host discovery checked 2026-12-06:

- [Codex skill locations](https://developers.openai.com/codex/skills/)
- [Claude Code skill locations](https://code.claude.com/docs/en/skills)
- [OpenCode skill discovery](https://opencode.ai/docs/skills/)
- T3 orchestration, browser and device contracts supplied by the running T3 host. Recheck that session's instructions and callable tools; this file is an adapter guide, not an API schema.
