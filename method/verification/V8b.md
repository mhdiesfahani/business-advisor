# V8b: cross-domain consistency pass, psychology and execution cluster
_2026-11-26. Domains: persuasion-science, copywriting, pricing, content-and-social, visual-identity, naming,
ethics-and-dark-patterns, research-and-measurement. Contradictions themselves are documented in
`research/contradictions-b.md` (16 topics plus a cross-cutting pattern and a "checked and consistent" list).
Per the lead's note, no click-to-cancel / negative-option lines were touched (V8a owns them)._

## Sources re-opened by V8b
- Luguri & Strahilevitz, *Shining a Light on Dark Patterns* (OpenAlex abstract): Study 2 "must act now" did not raise purchase of a costly service; bandwagon and loaded language "moderately"; price immaterial under dark patterns. Confirms ethics-and-dark-patterns-F03.
- Meyer et al. 2015, JEP: General (OpenAlex abstract): original plus 16 replication attempts pooled, no benefit under any moderator.
- McShane & Böckenholt 2018, Psychometrika (OpenAlex abstract): choice overload varies with dependent measure and moderators, with interactions. Added to persuasion-science.
- Directive 2011/83/EU Art. 22 (UK National Archives copy of the EU text, legislation.gov.uk; EUR-Lex returned empty responses): express consent required for extra payments; consent inferred from defaults gives a right to reimbursement. Added to persuasion-science and ethics-and-dark-patterns.
- Hornik, Ofir & Rachamim 2017 (JAR): abstract not available via Semantic Scholar (elided) or CrossRef; stays UNVERIFIED in brand-vs-activation.

## Consistency fixes made (notes + jsonl)
| # | File(s) | Fix | Why |
|---|---|---|---|
| 1 | visual-identity.md, visual-identity.jsonl | `cowan2001magical4` → `cowan2001magical` (F15, M03) | Same DOI as copywriting's record; one id per source |
| 2 | copywriting.jsonl | `cowan2001magical` type `systematic-review` → `peer-reviewed` | BBS target article is a narrative review; matches visual-identity record and copywriting's own handling of alter2009 |
| 3 | pricing.md (F12, F25, Frameworks, Open disagreements), pricing.jsonl | `schmidt2019hypotheticalbias` → `schmidt2020hypotheticalbias` | Same DOI as research-and-measurement; article year is 2020 |
| 4 | research-and-measurement.md (F06), .jsonl | `murphy2005hypothetical` → `murphy2005hypotheticalbias` | Same DOI as pricing's record |
| 5 | visual-identity.md F09, visual-identity.jsonl (meyer2015disfluent) | Grade B → A for the null on reasoning/learning (C for Song & Schwarz); counts A 1→2, B 2→1 | Same claim and source graded A in copywriting-F05 |
| 6 | persuasion-science.md F17, Open disagreements; persuasion-science.jsonl | Grade B → A for "no reliable average; conditional and variable" (B for Chernev's moderators); added `mcshane2018choiceoverload`; counts A 8→9, B 6→5; sources 42→44 | Same claim graded A in business-models-and-offers-F20 on Chernev + McShane |
| 7 | persuasion-science.md F09 | Practical implication rewritten: no pre-ticked paid extras; cites `eu2011crdart22`; "test it" qualified | "Pre-ticked plan" contradicted ethics Do-not-use list and EU CRD Art. 22 |
| 8 | ethics-and-dark-patterns.md F11, Do-not-use row "preselected add-ons", ethics.jsonl | Added CRD Art. 22 (`eu2011crdart22`); sources 26→27 | Missing EU legal basis for the pre-ticked add-ons row |
| 9 | persuasion-science.md F07, Do-not-use (fake scarcity) | Verifier line + cross-reference to Luguri Study 2 urgency null | Scarcity advice did not mention the one consequential-choice null |
| 10 | ethics-and-dark-patterns.md F03 | Verifier line: Study 2 abstract re-opened, cross-reference to persuasion-F07 | Two-sided record of the scarcity contradiction |
| 11 | persuasion-science.md F13 | Verifier line: Li et al. is about arbitrary anchors, Maniadis replication failure (pricing-F36), EU 30-day "was" price rule | "Well grounded" overstated relative to pricing-F36 |
| 12 | pricing.md Do-not-use ("was" prices) | "(not checked here)" replaced with EU Omnibus 30-day rule (ethics-F11) and Iran misleading-ad law (ethics-F14) | The check existed in another domain |
| 13 | pricing.md F04; persuasion-science.md F12; visual-identity.md F14, M02 | Power caveats on "test it / A/B test" pointing to research-and-measurement-F11 | Effects of g≈0.13 or r≈.03 cannot be tested at small-business traffic |
| 14 | copywriting.md M01 | Verifier line: cross-reference to brand-vs-activation-F08 (Hornik 2017, UNVERIFIED abstract) | Copywriting said no appeals meta-analysis was opened; another domain cites one |
| 15 | content-and-social.md Do-not-use (undisclosed paid posts) | Reworded: disclosure lowers credibility/attitude (Eisend) but overall attitude/intention effect null (Liu); legal requirement (ethics-F08) | Line said "small or null" while F13 (grade A) says credibility drops |

Effect-size checks with no change needed: loss aversion (no "2x" outside persuasion-science myth), Mertens d=0.43 (only persuasion-science, corrected value), charm g=0.13 (only pricing, bias caveat present), `anderson2010stickiness` figures (UNVERIFIED in pricing-F24, quoted nowhere else), WTP 21% / 1.35 (identical in pricing-F12 and research-and-measurement-F06).

## For the lead (not fixed by V8b)
1. **Re-run `python3 research/merge.py`**: ids changed (fixes 1, 3, 4), grades changed (5, 6), two sources added, and myths sections edited (copywriting-M01, visual-identity-M02, M03), so `sources.jsonl` and `myths.md` are stale.
2. **Cross-cluster duplicate ids** (other file not in V8b's scope; recommended canonical id first):
   - `luguri2021shining` (ethics) vs `luguri2019dark` (business-models-and-offers; its jsonl already says year 2021).
   - `montoya2017mereexposure` (brand-vs-activation) vs `montoya2017exposure` (persuasion-science).
   - `chernev2015overload` (persuasion-science) vs `chernev2015choice` (business-models-and-offers).
   - `lambrecht2006paying` (business-models-and-offers, full read) vs `lambrecht2006tariffbias` (pricing).
   - `law2026negoptionanprm` (ethics) vs `covington2026negativeoption` (market-iran): negative-option topic, left to V8a.
3. **Same id, different grade across clusters** (allowed by the schema, noted for awareness): `shampanier2007zero` (pricing B, business-models C); `ftc2023endorsementguides` (market-iran B, ethics D: an official text should probably be D in both).
4. V8a edited ethics-and-dark-patterns.md concurrently (F09 regraded); V8b's edits there were limited to F03, F11, the counts line and one Do-not-use row, and V8a's header note was preserved.
