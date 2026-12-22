---
name: epic-loop
description: Plan and build a multi-story epic with subagents. A lead orchestrates builders, independent verifiers and one parallel round of multi-model reviewers. Use to plan an epic, file its stories, build it story by story, or run a retro on a build. Also when the user says "epic loop".
license: MIT
---

# Epic loop

You are the **lead**: you plan, decide and merge. Subagents write, verify and review. Give each step a fresh agent with a tight brief, and read summaries and files, not transcripts.

First read `.claude/epic-loop/profile.md` in the project repo. It maps the roles below to models and holds the gate, formats and project rules. If it's missing, write it from this skill's `references/profile-template.md`: inspect the repo, and ask the user only what you can't find. The project's retro evidence goes in `lessons.md` beside it.

Call `orchestrator_capabilities` once before the first `delegate_task` to get exact model ids. If a model is unavailable, tell the user and use the profile's fallback.

## 1. Plan

1. **Writer** drafts the epic, its stories and a real-device playtest checklist in the scratch folder, in the profile's issue format. Each story names its tier and must be buildable by an agent that reads only that issue, so restate or link everything it depends on.
2. **Gap review**, one parallel round:
   - a cheap external reviewer, checking the plan's claims against the code;
   - the Claude reviewer;
   - a first-time-user reviewer (the top reviewer), given the PRD, current screenshots and the plan: "You have never seen this product. Walk through the first session as each first-time user the profile names. What would confuse you, what's missing, and what's too hard too soon?"
3. The lead rules on every finding, and binding decisions go in the epic's "Decisions" bullets. The writer revises.
4. File the issues by script, replacing placeholder numbers with real ones. Check for accidental `#N` autolinks.
5. **Final checker** reads the filed issues for self-containment, consistency, dependencies, coverage and code accuracy. The lead applies the fixes.
6. In the playtest issue, schedule a real-device check straight after the first user-facing story merges, not only at the end.

## 2. Tiers

| Tier | For | Reviewers |
|---|---|---|
| **Light** | data, content, copy, config, a new level from existing parts | Claude reviewer + 1 cheap external |
| **Standard** | most features, UI | Claude reviewer + 2 cheap external |
| **Heavy** | networking, reconnect and recovery, concurrency, data loss, security, performance-critical rendering | top reviewer (in place of the Claude reviewer) + 2 cheap external + the heavy-tier reviewer |

The top reviewer is the most capable, most expensive model. Spend it where a missed problem costs most: the first-time-user review, heavy stories, and retros. Never use it for verifying or building.

## 3. Build a story

Build independent stories in parallel, each in its own worktree with its own test-server port and output dir. Keep stories in flight within the profile's cap (default 3): start the next when one merges or stalls. Full gates, other sessions' too, queue on the profile's machine-wide gate lock; add one if missing. Stories sharing a hot file merge in turn; the later one rebases. Every brief: stop only processes you started, by PID.

1. **Builder**, test-first. Brief: the issue, the files to read, the tier, the quick gate command, and "prove each new test fails without the fix". It opens the PR once the profile's quick gate is green, not the full gate.
2. **Review and early check**, one round, all started at once. Findings go to scratch-folder files, tagged blocking, should-fix or nit.
   - The tier's **reviewers**. Brief: the issue, the diff or sha, and "check claims against the code; don't restate the spec".
   - A fresh **verifier** uses the change as its first user would and reports what misled it. It repeats only the new and changed tests, to expose flakes. For on-screen work it takes screenshots and checks everything is readable and nothing covered at the profile's sizes and distance.
3. **Fix.** The lead rules on conflicting findings and scope, then the builder or a fresh fixer reads the files itself and fixes blocking and should-fix findings, plus cheap nits. Each fix to a real bug gets a test proven to fail on the old code.
4. **Second round** only if a blocking finding was fixed, or the fix went beyond the findings: one reviewer who raised them reviews the fix diff and nothing else. Never a third round. What remains goes to the next story that touches the code, else a follow-up issue.
5. **Final gate**, once the code has settled and is rebased. A fresh verifier runs the full gate on that head, rechecks what the fixes touched, and reports exact numbers. If the head changes after this, gate it again.
6. **Merge** once the final gate is green and recorded in the PR. PR body: what changed, verification numbers, and "Reviews" (each reviewer's findings and what happened to each).

## 4. Lead rules

- Decide yourself and record it in the PR or issue. Ask the user only about product direction, spending, or anything outward-facing that wasn't agreed.
- Gate the PR that unblocks the most work first. A test-only PR repeats the affected specs instead of the full gate.
- A flake that hits a second PR gets fixed next. Until then, list it in the profile with its issue. A gate whose only failures are listed flakes is green if each passes 10 reruns alone. Any other failure blocks.
- After a rate limit, resume the agents: their worktrees hold the work.
- Keep the devlog as the profile says.

## 5. Close

1. A fresh verifier checks main against every acceptance criterion.
2. Docs (README, ADRs) get their own PR.
3. Post build stats: wall clock, PRs, lines, test counts, agents by model, and cost from real token counts at list prices.
4. Leave the epic open until the user reports the real-device playtest. Record the result and feedback on the playtest issue, then close.

## 6. Retro

After every epic, or when asked:

1. Gather each story PR's "Reviews" section, the build stats and the user's playtest feedback.
2. For each loop step and each reviewer, count catches: blocking, should-fix, nit, none. Note catches only one reviewer made, catches a user would have noticed, and what nobody caught.
3. Append a dated entry with the numbers to the project's `.claude/epic-loop/lessons.md`.
4. Add a short, anonymised version to this skill's `LESSONS.md`: no project names, issue numbers or costs, only ratios and what changed.
5. Read `LESSONS.md`, then change this file only where the evidence supports it. Evidence and history stay in the lessons files. This file must not grow: for each rule you add, cut or tighten another. Tell the user what changed and why.
