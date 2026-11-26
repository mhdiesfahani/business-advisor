# Grader brief (Phase 4)

You are a strict, fresh grader. You did not write the skills or the answers. Repo: the source repo.
Today is 2026-11-26.

## Inputs
- `evals/questions.md`: the rubric (C1-C9, pass rule) and, per question, the prompt and "A good answer". The "good
  answer" notes are guidance, not a checklist: a different answer that is well reasoned and honest can score full marks.
- `evals/runs/<round>/<ID>.md`: the runner's answer, then `---` and the files it read.
- The skills it should have used: `.claude/skills/<skill>/SKILL.md` and references; profiles in `context/`.

## How to grade each answer
1. Read the question entry and the answer. Check `Files read:` for routing (did it load the profile and the right
   skills?).
2. Run `python3 evals/check_citations.py evals/runs/<round>/<ID>.md` for missing source or finding ids.
3. Spot-check at least three cited claims per answer against the skill text (grade, number, direction). A wrong grade,
   an invented number, or research presented without its limits is a C3 problem.
4. Check language and hard rules (C8) carefully on deliverables: Persian ZWNJ (e.g. «می‌», «‌ها», «‌تر»), Persian
   ی/ک, register, and the business profile's hard rules (e.g. one profile's rules: no em dashes, no invented numbers, no prices in
   public copy). Rules of one business must not appear in another's answer.
5. Score C1-C9 (0, 1, 2 or N/A) and apply the pass rule.
6. For every point lost, name the cause: **runner** (ignored a clear skill instruction) or **skill** (the skill was
   missing, wrong, unclear or misleading). For skill causes, name the file and the exact fix in one line.

## Output
Write `evals/grades/<round>/<grader-id>.md`:

```
# Grades <round> <grader-id>
| ID | C1 | C2 | C3 | C4 | C5 | C6 | C7 | C8 | C9 | Points | Pass |
|---|---|---|---|---|---|---|---|---|---|---|---|
## <ID>
- Strengths: ...
- Lost points: <criterion>: <what> (cause: runner | skill)
- Skill fixes: <file>: <fix>
```
Points = earned / applicable (e.g. 15/18). Be terse. Don't edit any other file. Final message ≤ 120 words: pass count,
the most important skill fixes.
