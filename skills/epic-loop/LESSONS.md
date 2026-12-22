# Epic loop: lessons

One short, anonymised entry per epic, newest last: what each step caught and which rules changed. Read at retro time only. Each project keeps its full evidence (issue numbers, costs) in its own `.claude/epic-loop/lessons.md`.

---

## 2026-12 · Co-op multiplayer browser game, 12-story epic

**Old loop:** builder → verifier → two cheap reviewers in parallel → fix → strong reviewer → fix → re-verify, up to 5 cycles. 84 child sessions.

**What each step caught:**
- **Independent verifiers: best value, at about 14% of the cost.** They caught bugs every reviewer missed: a keyboard regression, a form overflowing on every phone that was already on main, a flaky e2e, a WebKit-only focus bug, and covered labels in a readability check.
- **Two cheap external reviewers: a real finding on nearly every story.** They overlapped only once, and each had catches the other missed.
- **The strong reviewer, run last: a real issue on 6 of 12 stories** that both cheap reviewers had passed.
- **Round 3:** 4 stories ran 3 rounds. Only one of those rounds found something a user would see. The rest chased triple edge cases.
- **Cost:** the lead alone was about a third of the cost. About half the Opus spend was cache reads from long-lived sessions.
- **Nobody caught:** the real-device playtest passed, but players didn't know which buttons to press, and the first level was too complex. Every reviewer checked against the epic, and the epic had no tutorial.

**Rules changed:**
- All reviewers in one parallel round.
- At most 2 review rounds, the second scoped to the fix diff. Triple edge cases become follow-up issues.
- Loop sized by tier.
- The fixer reads the review files itself, and sessions are short-lived.
- A first-time-user review at planning, and a mid-epic real-device check.
- The most capable model is the top reviewer, but it's the most expensive, so it's used only for first-time-user reviews, heavy stories and retros. Opus is the Claude reviewer on light and standard stories.
- A strong-model review of the skill itself cut it by 20% and added the rule that it must not grow.

## 2026-12 · Same project, machine load during parallel builds

**What happened:** five stories built in parallel, and each ran the full gate (typecheck, unit tests, build, about 500 e2e tests in 3 browsers) at once on one 12-core machine. Swap filled, and one gate ran over an hour before it was killed. One session's cleanup killed processes by pattern and took out other runs' test servers. Running gates one after another finished sooner.

**Rules changed:**
- Caps on stories in flight and full gates on the machine (default 3 and 1), counted before starting a story.
- The profile's gate takes a machine-wide lock, so gates queue even when an agent ignores the cap.
- Agents stop only processes they started, by PID.
