---
name: business-profile
description: "Create, update or read a business profile for the advisor: short intake (at most 8 questions), profile file from the template, updates after new facts, decision log, and hypothetical businesses with stated assumptions. Use for: new client, new business, set up a profile, update the profile, what do you know about this business. Persian: پروفایل کسب‌وکار، مشتری جدید، اطلاعات کسب‌وکار"
---

# Business profile

Every business the advisor works with has one profile: `context/businesses/<slug>.md`
(below `context/businesses/`), built from `context/_business-template.md`, plus a decision log
`<slug>-decisions.md`. Skills hold general knowledge; the profile holds everything specific to one business,
including its hard rules. Nothing from one profile is ever used for another business.

## Creating a profile
1. **Check first:** `ls context/businesses/`. If a profile exists under another name, use it; don't duplicate.
2. **Gather what's already available** before asking anything: the user's message, documents or a site they point
   to, the current project folder. Fill what you can; mark each such line `(to confirm)`.
3. **Ask at most 8 questions, in one batch**, only for what is still missing and changes advice. Order by impact.
   Use `references/intake-questions.md` (a core set plus extras by business type). Make questions easy to answer:
   give options or an example answer where it helps. Tell the user they can skip any.
4. **Write the profile** from the template: slug in kebab-case, `market` (loads `context/markets/<market>.md`),
   `language` (language of deliverables), dates, `status: draft` until the owner confirms.
   - Every field is filled from what the owner said or a document, or is `unknown`. Never guess.
   - Unconfirmed lines end with `(to confirm)`. Facts that change (prices, team, channels) carry the date.
   - Section 8 holds this business's hard rules (what it never says or does), stated exactly as the owner put them.
   - Note contradictions between sources rather than picking one ("site says X; owner said Y (to confirm)").
5. **Create the decision log** `<slug>-decisions.md` with the template comment from an existing log.
6. If the market file doesn't exist, say so and use `advisor-maintenance` to start one; until then, mark market
   facts as unknown rather than assuming.
7. Show the owner a short summary of what you recorded and what is still unknown.

## Updating a profile
- When the user states a new fact or corrects one, update the line, its date and `last_updated`, and remove
  `(to confirm)` when the owner confirmed it. When every line is confirmed or `unknown`, set `status: confirmed`.
- Add results of things tried to section 9 (date, what, result, source).
- Ask before deleting a line; prefer marking it superseded with a date.
- Don't copy research findings into a profile; link the decision log instead.

## Hypothetical and one-off businesses
For "imagine a café in Shiraz" or a quick question about an unknown business, don't create a file. State the
assumptions in one line at the top of the answer (type, size, market, B2B/B2C, stage) and mark the advice as
depending on them. If the user returns to the same business, offer to make a profile.

## Isolation rules
- One profile per business; a parent company with sub-brands gets one profile per brand that has its own customers,
  plus a parent profile if the parent markets itself; each links the others under "Related files".
- Hard rules, voice, prices and positioning stay in their own profile. If you notice yourself applying a rule that
  isn't in the current profile, stop.
- Don't put private personal data (home addresses, personal phone numbers, IDs) in a profile unless the owner asks.

## References
- `references/intake-questions.md`: the core intake questions and extras by business type.
- Template: `context/_business-template.md`. Example of a filled draft: any file in `context/businesses/`.
