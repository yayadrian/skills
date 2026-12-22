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

## 2026-12 · Self-hosted to-do server with an MCP endpoint, 14-story epic (no UI yet)

**Loop as run:** builder → verifier → one parallel review round sized by tier → fix → re-verify → second round only after a blocking fix. 44 first-round reviews, 6 second-round reviews, 26 verifier runs, 18 fix passes for 14 stories.

**What each step caught:**
- **The Claude reviewer: highest accept rate (92%) and the most unique catches, but it never tagged anything blocking.** The cheap externals raised every upheld blocking finding on its stories.
- **Two cheap externals: about three quarters of their findings accepted.** They overlapped little. Most of their rejected findings were deviations from the issue's exact text that the builder had already declared.
- **Heavy tier:** the top reviewer and the heavy-tier reviewer each found data-loss paths the other missed. The heavy-tier reviewer read source only, tagged two thirds of its findings blocking, and had nearly half of those rejected.
- **Second rounds: half found a blocking problem in the fix.** One was caused by the lead's own ruling. Both third fix passes that followed were clean, so the two-round limit held.
- **Verifier: every gate rerun was green, so the rerun caught nothing,** and a single run passed a test that failed half the time. Its value was using the result as a first user would: it found results far too large for an Agent's client and error messages an Agent could not act on. That drove the most useful fix pass of the build.
- **Unreviewed fix passes leaked.** The largest fix pass fixed only should-fix findings, so it had no second round. It produced a security finding and six message defects, found later by an outside bot and the next story's verifier.
- **Stacking:** every story built on an open parent needed a rebase onto the squashed parent, and one needed a second fix pass only to catch up with a contract the parent changed.
- **Leftovers:** small findings handed to the next story touching the code were all closed there. About a third as many went to a follow-up issue.
- **Nobody caught:** three wrong rules in the issues themselves, past three planning reviews and a final check. Builders found them and deviated. The playtest is still open.

**Rules changed:**
- The second round also covers a fix pass that went beyond the findings, whatever their tags.
- The verifier repeats the test step and uses the change as its first user would.
- Leftovers go to the next story that touches the code, and only otherwise to a follow-up issue.
- Cut: "A flaky test gets its own small PR." Never used; the one flaky test was better fixed in its own PR.
