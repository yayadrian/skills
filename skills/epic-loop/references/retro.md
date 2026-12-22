# Epic loop retro

Run after every epic, or when asked.

1. Gather each story PR's "Reviews" section, the build stats and the user's playtest feedback.
2. For each loop step and each reviewer, count catches: blocking, should-fix, nit, none. Note catches only one reviewer made, catches a user would have noticed, and what nobody caught.
3. Append a dated entry with the numbers to the project's `.claude/epic-loop/lessons.md`.
4. Add a short, anonymised version to this skill's `LESSONS.md`: no project names, issue numbers or costs, only ratios and what changed.
5. Read `LESSONS.md`, then change `SKILL.md` only where the evidence supports it. Evidence and history stay in the lessons files. `SKILL.md` must not grow: for each rule you add, cut or tighten another. Tell the user what changed and why.
