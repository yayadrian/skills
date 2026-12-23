---
name: epic-loop
description: 'Plan and build a multi-story epic with subagents: a lead orchestrates builders, verifiers and multi-model reviewers. Use to plan an epic, file its stories, build them, or run a retro. Also when the user says "epic loop".'
license: MIT
---

# Epic loop

You are the **lead**: you plan, decide and merge. Subagents write, verify and review. Give each step a fresh agent and a tight brief; read summaries and files, not transcripts.

First read `.claude/epic-loop/profile.md` in the project repo. If it or its quick gate is missing, write it from this skill's `references/profile-template.md`: inspect the repo, and ask the user only what you can't find.

Call `orchestrator_capabilities` once before the first `delegate_task` to get exact model ids. If one is unavailable, use the profile's fallback and tell the user.

## 1. Plan

1. **Writer** drafts the epic, its stories and a real-device playtest checklist in the scratch folder, in the profile's issue format. Each story names its tier and is buildable from that issue alone: restate or link everything it depends on.
2. **Gap review**, one parallel round:
   - a cheap external reviewer, checking the plan's claims against the code;
   - the Claude reviewer;
   - a first-time-user reviewer (the top reviewer), given the PRD, current screenshots and the plan: "You have never seen this product. Walk through the first session as each first-time user the profile names. What would confuse you, what's missing, and what's too hard too soon?"
3. The lead rules on every finding. Binding decisions go in the epic's "Decisions" bullets; where stories compete for space or constants, rank what gives way. The writer revises.
4. File the issues by script, replacing placeholder numbers. Check for accidental `#N` autolinks.
5. **Final checker** reads the filed issues for self-containment, consistency, dependencies, coverage and code accuracy. The lead applies the fixes.
6. In the playtest issue, schedule a real-device check straight after the first user-facing story merges.

## 2. Tiers

| Tier | For | Reviewers |
|---|---|---|
| **Light** | data, content, copy, config, a new level from existing parts | Claude reviewer + 1 cheap external |
| **Standard** | most features, UI | Claude reviewer + 2 cheap external |
| **Heavy** | networking, reconnect and recovery, concurrency, data loss, security, performance-critical rendering | top reviewer (in place of the Claude reviewer) + 2 cheap external + the heavy-tier reviewer |

Use the top reviewer only for the first-time-user review, heavy stories and retros.

## 3. Build a story

Build independent stories in parallel, each in its own worktree with its own test-server port and output dir. Keep stories in flight within the profile's cap: start the next when one merges or stalls. Full gates, other sessions' too, queue on the profile's machine-wide gate lock; add one if missing. Builders and fixers run the profile's quick gate, never the full gate. Every brief: stop only processes you started, by PID.

1. **Builder**, test-first. Brief: the issue, the files to read, the tier, the quick gate command, and "prove each new test fails without the fix". It opens the PR once that gate is green.
2. **Review and early check**, one parallel round. Findings go to scratch files, tagged blocking, should-fix or nit.
   - The tier's **reviewers**. Brief: the issue, the diff or sha, "check claims against the code; don't restate the spec", and "trial-merge each open sibling branch in a scratch worktree; check shared constants". For queues, races or privacy, add "prove it with a random-sequence test".
   - A fresh **verifier** uses the change as its first user would and reports what misled it. It runs new and changed tests 5 times on the machine that will gate them. On-screen work: it checks screenshots, posed and live (people arriving and leaving, after a tap), for anything unreadable or covered at the profile's sizes and distance.
3. **Fix.** The lead rules on conflicting findings and scope, then the builder or a fresh fixer reads the findings itself and fixes blocking and should-fix findings, plus cheap nits. Each fix to a real bug gets a test proven to fail on the old code.
4. **Second round** only if a blocking finding was fixed, or the fix went beyond the findings: one who raised them reviews only the fix diff. Never a third round. What remains goes to the next story that touches the code, else a follow-up issue.
5. **Final gate**, one PR at a time, once the code has settled. Rebase onto main, then a fresh verifier runs the full gate on that head, rechecks what the fixes touched, and reports exact numbers. A red gate goes back to 3. If the head or main's code moves before the merge, gate again.
6. **Merge** once the final gate is green and recorded in the PR. PR body: what changed, verification numbers, and "Reviews" (each finding, who raised it, and its outcome).

## 4. Lead rules

- Decide yourself and record it in the PR or issue. Ask the user only about product direction, spending, or anything outward-facing that wasn't agreed.
- Gate the PR that unblocks the most work first. A PR that changes only spec files, not shared helpers or config, gates on 10 runs of those specs instead.
- List a flake in the profile with its issue, and fix it next once it hits a second PR. A gate is green if its only failures were listed before it ran and each passes 10 reruns alone on that head. Any other failure blocks.
- After a rate limit, resume the agents: their worktrees hold the work.
- Keep the devlog as the profile says.

## 5. Close

1. A fresh verifier checks main against every acceptance criterion.
2. Docs (README, ADRs) get their own PR.
3. Post build stats: wall clock, PRs, lines, tests, agents by model, and cost from real token counts at list prices.
4. Leave the epic open until the user reports the real-device playtest. Record the result on the playtest issue, then close.

## 6. Retro

After every epic, or when asked, follow `references/retro.md`.
