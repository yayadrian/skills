---
name: epic-loop
description: 'Plan and build a multi-story epic with subagents: a lead orchestrates builders, verifiers and multi-model reviewers. Use to plan an epic, file its stories, build them, or run a retro. Also when the user says "epic loop".'
license: MIT
---

# Epic loop

You are the **lead**: you plan, decide and merge. Subagents write, verify and review. Give each step a fresh agent and a tight brief; read summaries and files, not transcripts.

First read `.claude/epic-loop/profile.md` in the project repo. If it or its quick gate is missing, write it from this skill's `references/profile-template.md`: inspect the repo, and ask the user only what you can't find.

Call `orchestrator_capabilities` once before the first `delegate_task`. Launch each agent with the profile's exact model id and effort, and check which model actually ran. If a model is unavailable, use the profile's fallback and tell the user.

## 1. Plan

1. **Writer** drafts the epic, its stories and a real-device playtest checklist in the scratch folder, in the profile's issue format. Each story names its tier and is buildable from that issue alone: restate or link everything it depends on.
2. **Gap review**, one parallel round:
   - a cheap external reviewer, checking the plan's claims against the code;
   - the Claude reviewer;
   - a first-time-user reviewer (the top reviewer), given the PRD, current screenshots, the plan and its brief in `references/briefs.md`.
3. The lead rules on every finding. Binding decisions go in the epic's "Decisions" bullets; where stories compete for space or constants, rank what gives way. The writer revises.
4. File the issues by script, replacing placeholder numbers. Check for accidental `#N` autolinks.
5. **Final checker** reads the filed issues for self-containment, consistency, dependencies, coverage and code accuracy. The lead applies the fixes.
6. In the playtest issue, schedule a real-device check straight after the first user-facing story merges. If speed is a risk, an early story builds a one-tap on-device speed test that records the device's settings with the result.

## 2. Tiers

| Tier | For | Reviewers |
|---|---|---|
| **Light** | data, content, copy, config, a new level from existing parts | Claude reviewer + 1 cheap external |
| **Standard** | most features, UI | Claude reviewer + 2 cheap external |
| **Heavy** | networking, reconnect and recovery, concurrency, data loss, security, performance-critical rendering | top reviewer (in place of the Claude reviewer) + 2 cheap external + the heavy-tier reviewer |

Use the top reviewer only for the first-time-user review, heavy stories and retros.

## 3. Build a story

First copy `references/briefs.md` to the scratch folder, fill it in from the profile, and brief every agent below from that copy.

Build independent stories in parallel, each with its own worktree, test-server port and output dir. Keep stories in flight within the profile's cap: start the next when one merges or stalls. Builders and fixers run the quick gate; only the final verifier runs the full gate. Full gates, other sessions' too, queue on the profile's machine-wide gate lock; add one if missing.

1. **Builder**, test-first. It opens the PR once the quick gate is green.
2. **Review and early check**, one parallel round. Findings go to scratch files.
   - The tier's **reviewers**.
   - A fresh **verifier**, whatever the tier, uses the change as its first user would, checks screenshots and repeats new tests. No user-visible change merges without this.
3. **Fix.** The lead rules on conflicting findings and scope, then the builder or a fresh fixer fixes blocking and should-fix findings, plus cheap nits.
4. **Second round** only if a blocking finding was fixed, or the fix went beyond the findings: one who raised them reviews only the fix diff. Never a third round. What remains goes to the next story that touches the code, else a follow-up issue.
5. **Final gate**, once the code has settled. Rebase onto main, then a fresh verifier runs the full gate on that head and rechecks the fixes. A red gate goes back to 3. If the head or main's code moves before the merge, gate again.
   Several settled PRs may share one gate, run on main with all of them merged in. If it goes red, split the group and gate the parts.
6. **Merge** one gated PR or group at a time, once the gate is green and recorded in each PR with the tested tree's hash. Merge a group back to back in the tested order. If main's tree then differs from that hash, gate main before merging more. PR body: what changed, verification numbers, and "Reviews" (each finding, its source and outcome).

## 4. Lead rules

- Decide yourself and record it in the PR or issue. Ask the user only about product direction, spending, or anything outward-facing that wasn't agreed.
- Gate the PR that unblocks the most work first. A PR that changes only spec files, not shared helpers or config, gates on 10 runs of those specs instead.
- When similar stories could share a fault, add the general rule to the builder brief at once and send it to builders already on them.
- If the full gate exceeds the profile's time budget, build a speed-up story next.
- List a flake in the profile with its issue, and fix it next once it hits a second PR. A gate is green if its only failures were listed before it ran and each passes 10 reruns alone on that head. Any other failure blocks.
- After a rate limit, resume the agents: their worktrees hold the work.
- Keep the devlog as the profile says.

## 5. Close

1. A fresh verifier checks main against every acceptance criterion.
2. Docs (README, ADRs) get their own PR.
3. Post build stats: wall clock, PRs, lines, tests, agents by model, and cost from real token counts at list prices.
4. Run the retro now; don't wait for the playtest.
5. Leave the epic open until the user reports the real-device playtest. Record the result on its issue and in the lessons, then close.

## 6. Retro

Follow `references/retro.md`.
