# Skill spec (Phase 3)

Every skill in `.claude/skills/` follows this spec. The worked example is `.claude/skills/pricing/`: copy its shape.

## Paths
- `ADVISOR_HOME` = the source repo. Skills refer to files by absolute path under it, so they
  work when installed globally (symlinked into `~/.claude/skills/`) and called from any folder.
  - Profiles: `context/businesses/<slug>.md`
  - Markets: `context/markets/<market>.md`
  - Skills: `.claude/skills/<skill>/`
  - Deep evidence: `research/notes/<domain>.md`, `research/sources.jsonl`,
    `research/contradictions-a.md`, `research/contradictions-b.md`
- Inside a skill, link its own files relatively: `references/evidence.md`.

## Format (checked against code.claude.com/docs/en/skills, 2026-11-26)
- Folder per skill; `SKILL.md` with YAML frontmatter `name` (the folder name) and `description`. No other fields.
- `description`: what it covers first, then trigger phrases in the owner's words, then Persian triggers. Domain skills
  **≤ 400 characters**; `business-advisor` may use up to about 900. Reason: the skill listing has a shared budget
  (1% of context) and drops the descriptions of the least-used skills first; the owner has ~150 skills. The router
  loads domain skills by path, so a dropped description does not break routing.
- `SKILL.md` ≤ 250 lines (hard ceiling 300). Detail goes in `references/*.md`, each listed in SKILL.md with when to
  load it. References are one level deep (no reference pointing to another reference).

## Claim format (every factual claim)
`<claim in plain words> [<grade> | <source ids> | <context tags>] (<finding id>)`

Example: `Prices ending in 9 give at most a small purchase lift that shrinks after bias correction.
[A | troll2023justbelow | B2C, lab+field, Western] (pricing-F04)`

- Grades: **A** meta-analysis, systematic review or large preregistered replication · **B** several independent
  peer-reviewed studies or large field/industry data with disclosed method · **C** one study, small/lab sample, or
  partly disclosed industry data · **D** framework or expert consensus, untested · **X** myth (failed replication,
  debunked, misquoted) · **J** the advisor's own judgment (ungraded, always labelled).
- Grade the claim **as narrowed by verification**, not the headline. If the notes say "A for 'small and
  heterogeneous'", the skill says that, not "it works".
- **Official facts (law, regulator rules, platform rules):** opened official primary text with a date = **B for the
  fact** ("as of <date>, rule X says Y"); a reputable secondary report of it = **C**; unopened = `UNVERIFIED`; advice
  derived from it = **D** or **J**. Every such claim carries `last_verified: 2026-11-26` (or its own date).
- Context tags: the boundary conditions that matter for transfer: B2C/B2B, product/service, lab/field, country,
  sample, small/large, year if old. Keep them short.
- Keep `UNVERIFIED` marks. Never upgrade a grade, add an effect size the notes don't have, or add a source not in
  `research/sources.jsonl`. If the notes disagree with each other, use the verifier's latest line.
- Effect sizes only as given in the notes, with their caveat (e.g. "g = 0.13, CI near zero").

## SKILL.md sections (domain skills), in this order
1. **Title + one paragraph:** what the skill answers; "Grades: A–D, X myth, J judgment; claim format
   `[grade | sources | tags] (finding id)`".
2. **Before you answer:** "If you came here without `business-advisor`, follow its first steps: identify the
   business, read its profile and market file. This skill holds general knowledge; never apply one business's
   rules to another." Then the 2–5 facts about the business that change the answer in this domain.
3. **What the evidence says:** the 8–15 findings that most change decisions, best evidence first, each in claim
   format. Short. Group by sub-topic if useful.
4. **How to apply it:** decision guidance by business type (B2C/B2B, product/service, local/small vs large, new vs
   established, high inflation where relevant). Say which reference file to load for which business type.
5. **Contradictions to explain:** the relevant entries from `research/contradictions-a.md` / `-b.md`: both sides
   with grades, which side tends to win for which business, one line of guidance. Cite as `(contradictions-a §2)`.
6. **Common mistakes:** 5–10 bullets. Each: the mistake → why (with grade/finding id) → what to do instead.
7. **When this doesn't apply:** where the evidence does not transfer (sample, market, category, size, B2B, Iran).
8. **Do not use:** the domain's deceptive tactics, each with why (legal / platform / trust) and the honest
   alternative. Link `ethics-and-dark-patterns` for the full list.
9. **Where the evidence is thin:** plain list. Say "no evidence found" where that is the case.
10. **References:** each file and when to load it; plus the deep notes path for full boundary conditions.

## references/
- `references/evidence.md`: **every** finding of the domain (not only the top ones), compact: id, one-line claim
  as verified, grade, sources, effect size, boundary conditions, practical implication. Drop verifier chatter and
  "Axes" lines (fold what matters into the boundary line). Include the domain's frameworks (D) and its myths as
  one-line pointers to `marketing-myths`.
- Split by business type where findings differ (e.g. `pricing/references/services.md`, `hospitality.md`,
  `software.md`); each split file is self-contained guidance for that type, citing the findings.
- Optional `references/playbook.md` for step-by-step procedures (a pricing review, an intake, a naming process).

## Rules
- Business-agnostic. No business names, no business-specific rules (e.g. one brand's "no em dashes" or "no prices
  in public copy") in any skill. Examples use generic businesses ("a café", "a B2B service firm").
- Persuasion yes, deception no. Never present a deceptive tactic as an option; give the honest version.
- English in skills. Deliverables go in the business's language (see `business-advisor`).
- Where evidence is missing say so; label the advisor's reasoning `J`. "No evidence found" is a valid finding.
- No em dashes in skill text (house style of this repo, so text can be pasted anywhere).
