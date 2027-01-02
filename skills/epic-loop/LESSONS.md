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

## 2026-12 · Browser game, second epic, mid-build look at speed

**What happened:** the full gate had grown from 3 minutes to between 29 and 54, one test at a time, and had become the bottleneck. On the critical-path story, coding took about 30 minutes, the reviews 10 and the first fix push 7. Gates and queueing took over 9 hours.

- **No gate was fully green.** 17 full gates finished on one machine in under a day (about 13 hours of test time). One known flake caused about half the failures, and builders reran the whole gate because of it.
- **Gates ran on code about to change.** Verifiers ran the full gate alongside the reviews, then again after the fixes.
- **The queue ignored priority.** The story blocking two others waited about 2.5 hours behind a small test-only fix.
- **An unreliable machine hid a real bug.** A text overflow was blamed on that machine's fonts until the final gate elsewhere reproduced it.
- **A provider-wide rate limit stopped the fallback too,** because it was another model from the same provider. That cost nearly two hours.
- **Early sofa checks earned their place.** They found on-screen blockers that every reviewer had missed.

**Rules changed:**
- One full gate per PR, on the settled head. Builders and fixers use a quick gate.
- The verifier's first-user and readability checks run alongside the reviews, without the full gate.
- A flake that hits a second PR gets fixed next, and listed flakes have a rerun rule.
- The lead orders the gate queue by what unblocks the most work.
- PRs that change only spec files gate on repeat runs of those specs. The profile names a fallback on another provider.
- A strong-model review of this change closed two loopholes: a flake must be listed before the gate runs, and PRs rebase, gate and merge one at a time. It also moved the retro steps to `references/retro.md`, so the skill shrank.

## 2026-12 · Private voting feature in a self-hosted media app, 7-story epic

**Loop as run:** each story in its own thread with one builder and one Claude reviewer, then the full gate and a merge. No tiers, external reviewers or verifier per story. A closing verifier and three catch-up reviews ran at the end, followed by one fix PR.

**What each step caught:**
- **One reviewer per story caught both blocking bugs,** on the touch-gesture story. The late reviews and the closing check found nothing blocking.
- **The closing verifier found the only defect a user would see that was still there:** a button unreadable after a tap. All three reviewers who read that page's code passed it, and the e2e used the keyboard.
- **Random-sequence tests beat reading.** The top reviewer wrote throwaway tests that ran hundreds of random interleavings. They found a lost answer that two earlier reviews had missed, and gave real evidence that nothing private leaked. The same method then checked the fix.
- **The cheap externals each found something the others missed,** and one matched the Claude reviewer on the fix PR's only should-fix.
- **The mid-epic real-device check was skipped,** because the later stories were already queued to start by themselves.
- **The heavy story lost its heavy-tier reviewer to a quota,** and nobody used the fallback.
- **Nobody caught:** not known yet. The playtest is still open.

**Rules changed:**
- Reviewers of queues, races or privacy write a random-sequence test.
- The verifier's screenshots include the state after a tap.
- Trimmed other wording to make room, so the skill didn't grow.

## 2026-12 · Browser game, third epic: a second renderer behind a switch, 9 stories

**Loop as run:** builder → one parallel review round sized by tier, with an early sofa check → fix → second round on the fixes → one full gate on a separate machine → merge. Unattended.

**What each step caught:**
- **The verifier's look at the screen: the best step again.** It alone found the wrong identity shown in a crowd, stations nobody could tell apart, and a new panel hiding the thing it labelled. Every code reviewer had passed them.
- **Second rounds: three of the heaviest stories had a real fault in the fixes.** The hardest one needed a third; the two-round limit is unchanged.
- **Cheap externals: both raised blocking findings nobody else did.** One was a check that passed with seven eighths of its target hidden.
- **Trial merges of sibling branches** found more clashes than any single review, because the stories shared constants.
- **The gate machine mostly failed on tests, not the product:** races that a slower machine hid, and font and pixel assumptions. Once the changed tests ran there before the gate, that gate was the first clean one.
- **Nobody caught early:** every crowd test placed people and none walked them in, so a fault in the commonest case survived four reviewers.

**What cost the most:** three stories fighting over the same screen space. Each fix moved the problem until the order of priority was written down.

**Cost:** builders and fixers took about two thirds of it. Cache reads were over a third.

**Rules changed:**
- Decisions rank what gives way when stories compete for the same space or constants.
- Reviewers trial-merge each open sibling branch in a scratch worktree and check shared constants.
- The verifier repeats new tests on the machine that will gate them, and checks the screen as people arrive and leave, not only posed.
- Trimmed wording elsewhere, so the skill didn't grow.

## 2027-01 · Browser game, rebuild epic, mid-build look (not finished)

**Loop as run:** builder → one parallel review round sized by tier → the lead's rulings in one file per PR → a fresh fixer → second round where needed → one full gate → merge.

**What worked, and stays:**
- **Mixed reviewers in one parallel round.** On one heavy story, four models' findings were nearly all accepted, with only one clear duplicate.
- **Second rounds** found real faults in the fixes again.
- **Ruling on findings before fixes start** made the fixer's job clear.
- **Groups of finished PRs shared one full gate,** twice, the larger group being seven content PRs. The skill still said one PR at a time.

**What went wrong:**
- **The lead wrote its own briefs, and they broke the gate rule.** They told builders and fixers to run the full gate, so one set of fixes spent most of its time queueing. Once corrected, the briefs and the profile still named different agents for the full gate.
- **Sibling stories repeated faults.** Twice, two similar stories shipped the same kind of fault to review. In one case the general rule was written only after the second.
- **The wrong model ran.** Every agent started through a built-in tool's short alias ran an older version than the profile named. No delegation set an effort, and one provider's default was its lowest.
- **The full gate grew to between four and six times its length in days,** and one run hit its time limit with nothing failing. An earlier epic had the same problem.
- **The first speed reading on a real phone came after most of the PRs so far had merged,** and a power-saving mode probably skewed it.
- **A change users could see got only code reviews,** because of its tier.
- **An earlier epic finished building, but no retro was found.** Its playtest is still open; that this caused the miss is a guess.

**Rules changed:**
- Standard briefs in `references/briefs.md`, which also settle who runs which gate.
- Several settled PRs may share one full gate, if what merges matches the tested tree. A red group is split.
- A fault similar stories could share goes into the builder brief, and to builders at work, at once.
- The profile gives each role an exact model, launch method and effort, and the lead checks which model ran.
- If speed is a risk, an early story builds a one-tap on-device test that records the device's settings.
- The retro runs when building ends, and the playtest result is added later.
- The full gate has a time budget, and going over it triggers a speed-up story.
- Every change a user can see is used by a fresh agent before it merges, whatever its tier.
- A clean review of this change found that stacked PRs can't share a gate, that only merging, not gating, was still one at a time, and that older profiles would never gain the new lines. All three were fixed.
- Brief wording moved from `SKILL.md` to the briefs, so the skill didn't grow.

## 2027-01 · Desktop photo app, 17 stories, mid-build look (not finished)

**Loop as run:** builder → one parallel review round → fixes, mostly by the builder's own session → second round → final gate by a fresh verifier who also tried to break the change → merge. Ran on the rules from before the standard briefs.

**What worked, and stays:**
- **The final verifier's own attempts to break the change** found real faults after every review had passed. Keep them, but put them before the full gate.
- **Mixed reviewers** overlapped little.
- **Writing down what blocks before a repeat gate** led to a pass or a clear finish line.

**What went wrong:**
- **The final gate became extra review rounds.** More than half of the first 12 stories failed their first one, and one took five runs. In at least 12 failed runs the test suite was green: the verifier found the fault by hand, usually after paying for the full run.
- **Some gate fixes caused the next failure,** once through an extra nobody had asked for.
- **About two thirds of builder cost came after reviews began,** mostly in long sessions that were sent the fixes.
- **A small story was tiered by its size.** Its blocking faults were about privacy, sending twice and lost files.
- **The early device check never happened,** as in an earlier epic, and nothing kept that in view. Stopping for it was rejected: a person may not be around.

**Rules changed:**
- The final verifier tries to break the fixes first, and runs the full gate only if nothing blocks. The brief says what blocks.
- After a failed gate, only that fault is fixed.
- Fixes always go to a fresh fixer.
- Tier by the worst fault possible. Privacy, sending twice and paid services are heavy.
- The device check is asked for once and never blocks. Until then, what is unproven stays listed, and the stories that rely on it come last.
- Detail the briefs already held was cut from `SKILL.md`, so the skill didn't grow.
