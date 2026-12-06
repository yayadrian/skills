# Installation

Install only the generator and maintainer globally. The `verify-<app>` skill they generate belongs in the application repository.

## Local clone

```sh
git clone https://github.com/yayadrian/skills.git
cd skills
```

On macOS/Linux, link each whole skill directory. Run from this repository's root. Check for existing skills with the same names, including broken symlinks, first. The following script refuses any existing destination and never replaces it:

```sh
python3 scripts/install.py --scope user
```

It creates canonical links under `~/.agents/skills/` for Codex/OpenCode, and Claude discovery links under `~/.claude/skills/`. OpenCode also discovers the shared root; do not add duplicate links under its native directory. No settings, hooks, MCP servers or model configuration are changed. A conflicting native OpenCode skill may take precedence: inspect discovery in a fresh session.

For project-only installation into another repository:

```sh
python3 scripts/install.py --scope project --project /absolute/path/to/app
```

Links point to this clone. Keep it in a stable location; moving/deleting it breaks discovery. Local project links into this external clone are machine-specific: do not commit them. For a portable team install, copy each complete directory into the project's `.agents/skills/` and create relative Claude aliases instead. Copies require deliberate updates from this repository.

## Discovery and removal

Start a fresh T3 thread for each provider you use and confirm the two skills appear. T3 runs the provider's agent; availability in one provider does not prove another provider loaded the skill. Invoke a skill explicitly for the first run. OpenCode can load compatibility roots; Claude requires its own discovery root.

Remove only the four symlinks created by this install (the two canonical links and the two Claude aliases) after confirming their targets. Do not recursively delete another installation with the same name. No uninstaller is run automatically.

## Compatibility sources

- [Codex](https://developers.openai.com/codex/skills/): `.agents/skills/`, including symlinked skill folders.
- [Claude Code](https://code.claude.com/docs/en/skills): `.claude/skills/`.
- [OpenCode](https://opencode.ai/docs/skills/): native `.opencode/skills/` and compatibility `.agents/skills/` / `.claude/skills/` locations.

These locations were checked on 2026-12-06. Host policies and provider profiles can affect discovery. See [verification](verification.md) for the tested scope.
