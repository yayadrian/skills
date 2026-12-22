# Epic loop profile: <repo-name>

Copy to `.claude/epic-loop/profile.md` in the project repo and fill it in.

## Gate
- Full gate command:
- Quick gate command, for builders and fixers. The full gate if it runs in a few minutes; otherwise typecheck, unit tests and the touched specs in every browser:
- Machine for final gates (its fonts, browsers and GPU must give results you trust):
- Known flakes, each with its issue:
- Hosted CI usable? If not, where the local result is recorded:
- Test-server port and test output dir for parallel worktrees:
- Max stories in flight (default 3) and max full gates at once (default 1), per machine:
- Gate lock: does the full gate wrap its heavy step (e2e) in a machine-wide lock, such as `flock /tmp/<repo>-gate.lock`? If not, add one, so gates queue even when several start at once or an agent ignores the cap. Typecheck, unit tests and single spec files stay outside it:
- How to see full gates already running on the machine (lock holder or process list command):
- Time limit for background gate runs, counting queue wait (for example 90 min):
- Readability-check sizes, viewing distance and scenes (on-screen work):

## Issues and PRs
- Example epic, story and playtest issues to copy:
- Example PR to copy:
- Scratch folder, and how it's kept out of git:
- May the lead merge?

## Models
- Writer and builder:
- Verifier:
- Claude reviewer, and top reviewer (most capable, used sparingly):
- Cheap external reviewers (`delegate_task` provider and model), and which one the light tier uses:
- Heavy-tier reviewer:
- Fallback when a model is out of quota, and one from another provider for when the whole provider is:

## Project rules
- Architecture rules reviewers enforce:
- Hot files:
- Devlog (format, when to post):
- Playtest setup and first-time users:
- Copy style:
