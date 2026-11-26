# Verification V5b: business-models-and-offers
_Verifier: Opus. 2026-11-26._

## Summary
- Findings checked: 23 + 4 myths (A/B: 6 of 6 original A/B findings: F01, F07, F09, F10, F16, F20). Sources checked: 31 of 34 original (91%); not re-checked: kumar2014freemium, fader2010customer (abstract unreachable), hormozi2021offers.
- Outcomes (findings/myths): ok 9, fixed 13, downgraded 2 (F16 B→C; screening part of F07/M01 B→C), upgraded 1 (F06 C→B, with added field study), unverified 1 source detail (gebauer2005service), removed 0, added 3 sources (ching2021zeroprice, mcshane2018choiceoverload, federalregister2026negativeoption).
- Full texts opened: DellaVigna & Malmendier 2006 (author PDF), Lambrecht & Skiera 2006 (UCLA PDF), Cohen & Dupas 2010 (eScholarship), Wang et al. 2018 (PolyU repository). Others abstract level (OpenAlex/Semantic Scholar/RePEc) or Federal Register API.

## Citation audit
| Finding / source id | Check | Result | Action |
|---|---|---|---|
| F01 lambrecht2006paying | full text | Exists, JMR 43(2):212-223. Abstract claims correct. Data = one European ISP, 10,882 customers; flat-rate bias 46-48% vs pay-per-use 6-9%. Paper's own review cites Miravete (2002) finding the reverse in phone data | fixed: context corrected (was "telecom"), prevalence and contrary evidence added; read_level full |
| F01/F02 dellavigna2006gym | full text | All figures confirmed (4.3 visits, >$17 vs $10, ~$600, 7,752 members). "17 percent" = relative rise in survival at ~month 14-15 (39.8% base, +4.8 to +6.6 points); survival includes renewal; cancellation lag 2.31 months; high attenders sort into annual | fixed: metric clarified; F02 implication rewritten (extra retention reflects inertia, not use) |
| F03 gourville1998payment | abstract | Correct; "series of experiments" | tag "online-experiment" removed; ok |
| F04/F05 pauwels2008free | abstract | Correct | ok |
| F06 shampanier2007zero | abstract | Correct | ok; field study added → B for direction |
| F07 cohen2010free | full text | Free nets not used less (imprecise; small usage sample); no selection on need (anaemia); -75% uptake 0→$0.75 | fixed |
| F07 ashraf2010higher | abstract + Cohen & Dupas full text | Screening yes, no consistent sunk-cost effect; **no zero-price arm** | fixed: the note's "two experiments found free items used as much as paid" was a misattribution |
| F08 gu2018freemium | abstract | Added version was e-book or hardcover, not necessarily higher-priced | fixed title |
| F09 wang2018servitization | full text | r = 0.179 [0.127, 0.230], I² = 96.3%; revenue-share measure r = 0.087 n.s.; n.s. outside traditional manufacturing and in global samples; pub-bias checks weak (funnel, fail-safe N) | fixed: effect sizes added, claim narrowed; A kept for "small, heterogeneous association" |
| F09 faramarzi2023servitization | RePEc abstract summary, CrossRef | 85 studies, 379 effects, positive; JAMS 52(4):1018-1044, 2024 | fixed year/venue; removed unverifiable "random-effects" detail |
| F10 fang2008service | abstract | 477 listed manufacturers 1990-2005; Tobin's q flat/slightly negative until 20-30% service sales; source of the threshold confirmed | ok; note clarified the threshold is firm value in large listed manufacturers |
| F10 suarez2013services | abstract (Management Science version) | Correct; published Management Science 59(2), 2013 (note cited SSRN) | fixed metadata |
| F10 benedettini2015servitized | abstract | 129 bankrupt (75/54); correct | ok |
| F10 gebauer2005service | metadata only | Abstract unreachable (Elsevier, S2 elided); "30+ equipment makers" not seen | unverified; no longer carries a claim; grade D |
| F11 luguri2019dark | abstract | >2x / almost 4x; correct. Published 2021 | ok (venue detail added) |
| F11 ftc2026negativeoption | FTC page + Federal Register API | Note said Feb 2026 notice "proposed revising"; actually a final rule restoring pre-2024 text after courts vacated the 2024 rule; Mar 2026 ANPRM | fixed; new source added |
| F12 gupta2004valuing | abstract | 5%/1%/0.1% confirmed; five firms not described as subscription firms | fixed title |
| F12 gupta2006modeling | abstract | 8 authors, not 4 | fixed metadata |
| F14/M02 reinartz2000profitability | abstract | Correct | ok |
| F15/M04 skok2013saas | grade check | Blog, graded D, framework pointer only | ok; tagged blog |
| F16 hogreve2008twenty | abstract | 109 articles; shortfall on internal/operational effects and ROI; JSR 2009 | ok |
| F16/M03 meyer2013guarantees | abstract | Correct; single event study | F16 downgraded B→C; M03 labelled as weak counter-evidence |
| F16 hart1988guarantees | grade check | Framework D | ok |
| F17 wirtz2000reputation | abstract | Correct | ok |
| F18 boulding1993warranties, kirmani2000nopain | abstract | Correct | ok |
| F19 petersen2009returns | abstract | Correct | ok |
| F19 janakiraman2016returns, F22 harkonen2015productisation, F03 schulz2015advance | metadata | Exist; abstracts still unreachable; no claims made from them | ok (read_level metadata) |
| F20 chernev2015choice | abstract | 99 obs, N = 7,202; correct | ok; re-analysis added |
| F21 | grade/label check | D, inference | relabelled "JUDGMENT, NOT EVIDENCE"; point 1 and 4 corrected |

## Replication audit
| Claim | Searched for | Found | Effect on grade |
|---|---|---|---|
| Flat-rate bias (F01) | Later work and contrary evidence; OpenAlex/S2/CrossRef searches rate-limited | Lambrecht & Skiera's own review: Kridel et al. 1993 supports, Miravete 2002 shows the reverse (both via Lambrecht, not opened). No failed replication found | B kept; contrary evidence noted |
| Payment depreciation (F03) | "payment depreciation replication" (OpenAlex, S2, CrossRef: all 429) | Could not complete search; nothing found | C kept; search incomplete |
| Zero-price effect (F06) | S2 "zero price effect replication" | Ching, Granlund & Sundström 2021 field RD (Swedish drugs) replicates the direction; also a 2023 hotel DCE (title only, not used) | C→B for direction |
| Sunk-cost effect of price on use (F07/M01) | Cohen & Dupas full text discussion | The two field RCTs agree on no sunk-cost effect; they disagree on screening | B for no-sunk-cost; C for screening |
| Choice overload (F20) | S2 "choice overload meta-analysis" | Scheibehenne et al. 2010 (title only; no average effect per Chernev's abstract); McShane & Böckenholt 2018 re-analysis: large variation by measure and moderators | A kept for "conditional"; contested sub-point noted |
| Dark patterns (F11) | Not completed (search budget exhausted) | Study 2 replicated study 1 internally (abstract) | C kept |
| Gym contract choice (F01/F02) | Not completed | Nothing found | C kept for F02 |

## Problems the lead should know about
1. **Misattribution fixed:** "two field experiments found free items used as much as paid ones" was wrong. Ashraf, Berry & Shapiro (AER 2010, Zambia) had no free arm. Only Cohen & Dupas (QJE 2010, Kenya bed nets) tested a zero price, and their usage estimate is imprecise. The studies also disagree on whether price screens for need. Other domains citing either paper should check the same point.
2. **FTC status was wrong:** the 2024 click-to-cancel rule was vacated by courts; on 12 Feb 2026 the FTC restored the pre-2024 rule, and in Mar 2026 it opened new rulemaking (ANPRM). Any other domain citing `ftc2026negativeoption` should use the same wording.
3. **Servitization:** the pooled effect is small (r ≈ 0.18) and very heterogeneous (I² 96%). Measured as revenue share, it is not significant. The 20-30% threshold is Fang et al. 2008: Tobin's q in 477 large listed US manufacturers. Do not apply it to small studios.
4. **Gym 17%** is a relative survival gain (~6.6 points on a 40% base), and it largely reflects slow cancelling, not value.
5. **Gaps, stated plainly:** no evidence in this domain on retainer vs project billing, productised services, lock-in or switching costs, marketplaces, small studios or agencies, or Iran. Advice on these topics is grade D judgment.
6. **Not done:** replication searches were partly blocked. OpenAlex, Semantic Scholar and CrossRef all returned 429, and the session's web-search budget is exhausted. Payment depreciation, dark patterns and gym findings have no completed replication search. Gebauer 2005 and Fader & Hardie 2010 abstracts could not be re-opened.
