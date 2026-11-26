# Verification log (Phase 2)

_Completed 2026-11-26. Nine fresh Opus verifiers (high effort) that did no research, plus two cross-domain
contradiction passes. Brief: `VERIFY-BRIEF.md`. Full per-group logs with every check in `verification/V*.md`._

## Totals after verification
- **Sources:** 486 unique (`sources.jsonl`, merged by `merge.py`). Read level: full 141, abstract 323, metadata 18,
  none 4 (the metadata/none ones support no stand-alone claim, or carry `UNVERIFIED`).
- **Findings (incl. myths):** A 47 · B 51 · C 151 · D 64 · X 48 (myths, in `myths.md`). 361 graded entries across 16
  domains.
- **Contradictions documented:** 25 (`contradictions-a.md` strategy and growth: 9; `contradictions-b.md` psychology
  and execution: 16). Index: `contradictions.md`.

## Coverage of the audit
| Group | Domains | Findings checked (A/B) | Sources re-opened | Fixed | Down / up | Added |
|---|---|---|---|---|---|---|
| V1 | persuasion-science, copywriting | 44 (22/22) | 48/49 | 24 | 1 / 3 | 21 src |
| V2 | consumer-local, retention, b2b-sales | 56 (12/12) | 71/71 | 29 | 6 / 2 | 2 findings, 7 src |
| V3 | research-measurement, ethics, content-social | 51/53 (14/14) | 64/68 | 29 | 1 / 0 | 1 finding, 11 src |
| V4 | naming, brand-vs-activation | 29 (5/5) | 38/38 meta, 28 content | 21 src | 1 / 1 | 1 finding, 13 src |
| V5a | pricing | 34 (13/13) | 46/47 | 15 | 2 / 3 | 2 findings, 13 src |
| V5b | business-models-and-offers | 27 (6/6) | 31/34 | 13 | 2 / 1 | 3 src |
| V6 | positioning, brand-growth | 46 (6/6) | 39/46 | 25 | 0 / 0 | 1 finding, 2 src; 1 removed |
| V6b | visual-identity | 16 (3/3) | 23/23 | 9 | 0 / 1 | 1 finding, 8 src |
| V7 | market-iran, context/markets | 25 (5/5) | 43/43 | 15 | 0 / 2 | 2 findings, 8 src |

100% of A and B findings were re-checked against an opened source. Source re-checks far exceed the 25% minimum
(85–100% per group). Replication searches were run for every behavioural claim; their queries and outcomes are in
each group's "Replication audit" table.

## The most serious problems found (all fixed)
1. **Researchers cited from search-result snippets.** The commonest fault. Verifiers re-opened primaries or marked
   claims `UNVERIFIED` and downgraded them.
2. **Content written from memory.** The Igor naming guide and Watkins SMILE/SCRATCH frameworks (rewritten from the
   opened sources); Schwartz awareness levels (flagged).
3. **Wrong paper credited.** Naming F01 (Shrum et al. 2012, not Lowrey & Shrum 2007); decoy "11 of 91" (Yang &
   Lynn 2014, not Frederick et al.); free-item usage (only Cohen & Dupas 2010 had a free arm, not Ashraf et al.);
   "97% of sites use dark patterns" (EU 2022 behavioural study, not the sweep press release); 60:40 cited to a 2023
   IPA blog that never states it (now the 2013 IPA slides, re-opened).
4. **Overstated effects.** Loss aversion "2x" was the top of the range (bias-corrected estimates about 1.07–1.74);
   charm pricing g = 0.13 shrinks after publication-bias correction; scarcity d ≈ 0.3 rests mostly on hypothetical
   student choices (A→B); compromise effect A→B; servitization r ≈ 0.18 with I² 96%; Mittal 2023 satisfaction →
   actual retention r = .21 (not the .60 for intentions); gym "17%" is relative (≈ 6.6 points).
5. **A finding that contradicted its own evidence.** A myth entry called loyalty programmes useless while the domain's
   grade-A meta-analysis (Belli 2022) shows an average positive effect; narrowed to the blanket claim.
6. **Unsafe advice.** Persuasion F09 recommended a pre-ticked plan, which conflicts with the do-not-use list and EU
   Directive 2011/83 Art. 22; rewritten (pre-select among options the buyer already chose; never pre-tick paid extras).
7. **Time-sensitive facts.** FTC click-to-cancel (2024 rule vacated by the 8th Circuit July 2025; pre-2024 rule
   restored Feb 2026; ANPRM March 2026; no rule since): unified in four files. EU Digital Fairness Act proposal
   (11 Nov 2026) confirmed from the Commission; 6% fine only for Commission-run cases. Iran inflation confirmed from
   the Statistical Centre's own October 2026 report; rial depreciation, VPN prices and WhatsApp status corrected.

## Cross-domain consistency (V8a, V8b, lead)
- 24 consistency fixes by V8a/V8b (duplicate ids, grade mismatches, effect sizes corrected in one domain and stale in
  another, power caveats added to about 15 "test it" findings).
- Lead unified the remaining duplicate ids: `montoya2017exposure`→`montoya2017mereexposure`,
  `chernev2015choice`→`chernev2015overload`, `lambrecht2006tariffbias`→`lambrecht2006paying`,
  `luguri2019dark`→`luguri2021shining`; earlier: `singh2023`→`eesley2023founderinvolvement`,
  `binet2014biasresponse`→`binet2018biasresponse`, `binet2013longshort`→`grande2023longshort10` /
  `binet2013longshortslides`.
- `merge.py` now checks that every `[id]` cited in a note exists in `sources.jsonl`: 0 missing. Remaining notices are
  cosmetic (venue/title wording differences between domains for the same source).

## Rule decided for Phase 3: grading official facts
Official primary texts (laws, regulator rules, platform documentation) establish **dated facts**, not empirical
effects. In the skills: an official primary source opened and dated = **B for the fact** ("this rule says X as of
date"); a reputable secondary report of it = C; anything unopened = `UNVERIFIED`. Practitioner advice derived from it
stays D or "judgment". (The notes currently mix B and D for official facts across domains; normalise when writing the
skills.)

## Still unresolved (carried into Phase 3 as caveats)
- **Access limits.** Web-search budgets ran out for most agents; OpenAlex/Semantic Scholar rate-limited; Gartner,
  cbi.ir, imf.org, EUR-Lex, several publishers blocked. 323 of 486 sources are abstract-level only.
- **Unopened, so not usable as evidence:** Gartner buying-group figures (D, UNVERIFIED); Challenger and CEB/Google
  "promotion to emotion" (D); Reichheld & Sasser 1990 figures; Nunes & Drèze 34% vs 19%; Milliman 1986 numbers;
  Palmatier 2006 effect sizes; Sharp & Sharp 1997; Fogg 2003; Romaniuk 2018 book; Kasavana & Smith 1982; Van
  Westendorp 1976; Breidert 2006; the Microsoft "goldfish" report; KKT 1986 replications; Lean Startup / Mom Test /
  Hormozi / Ramanujam books (frameworks, D).
- **Iran:** CBI's own inflation series, IMF forecast, VAT rate (9% vs 10%), card-to-card limits, whether eNAMAD is
  mandatory, the cyberspace bill's status, Iranian law texts against the official gazette, Google Maps / Balad /
  Neshan usage.
- **Evidence that barely exists anywhere:** small, local and new businesses; B2B services and retainers; Persian
  copy and typography; Iranian consumers (one or two studies per domain at most); annual vs monthly billing;
  professional-services pricing; founder-led sales and content; posting frequency.
