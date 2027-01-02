# Epic loop retro

Run when building ends, or when asked. If the playtest is still open, run it anyway and mark the playtest as open in both lessons entries.

1. Gather each story PR's "Reviews" section, the build stats and any playtest feedback so far.
2. For each loop step and each reviewer, count catches: blocking, should-fix, nit, none. Note catches only one reviewer made, catches a user would have noticed, and what nobody caught.
3. Append a dated entry with the numbers to the project's `.claude/epic-loop/lessons.md`.
4. Add a short, anonymised version to this skill's `LESSONS.md`: no project names, issue numbers or costs, only ratios and what changed.
5. Read `LESSONS.md`, then change `SKILL.md`, the briefs or the profile template only where the evidence supports it. Detail goes in the references. Evidence and history stay in the lessons files. `SKILL.md` must not grow: for each rule you add, cut or tighten another. Keep the briefs short too. Tell the user what changed and why.
6. When the playtest result arrives, add it to both entries, above all what nobody caught, and repeat step 5 if it changes the evidence.
