# Verification V8a: cross-domain consistency, strategy and growth cluster
_Verifier: Opus. 2026-11-26. Domains: brand-growth, brand-vs-activation, positioning-and-niche, retention-and-referral,
consumer-and-local-marketing, b2b-sales, business-models-and-offers, market-iran, context/markets/iran.md, us.md; FTC
lines only in ethics-and-dark-patterns._

## Summary
- Contradictions documented: 9, in `research/contradictions-a.md` (each with both sides, finding ids, grades, why they
  differ, who wins for which business type labelled evidence or judgment, and one line of advisor guidance).
- Consistency fixes: 9 (below). Files edited: notes for brand-growth, brand-vs-activation, business-models-and-offers,
  market-iran, ethics-and-dark-patterns (F09 and its counts line only); `context/markets/us.md`; sources jsonl for
  brand-growth, brand-vs-activation, business-models-and-offers, market-iran, retention-and-referral. Backups of the
  pre-edit files are in the session scratchpad (`v8a-backup/`).
- Sources re-opened by V8a: Binet & Field IPA slide deck (PDF); Federal Register API (documents 2024-25534,
  2026-02866, 2026-04952, 2026-16617, 2026-20971, 2025-21887); FTC Negative Option Rule page (WebFetch); OpenAlex and
  Semantic Scholar for Sharp & Sharp 1997 (no abstract available).

## Consistency fixes made
| # | Problem | Where | Fix |
|---|---|---|---|
| 1 | `binet2013longshort` (brand-growth) was labelled as the 2013 book but pointed to a 2023 IPA blog that never states 60:40; brand-growth-F13 therefore tagged 60:40 and the 996-campaign Databank size UNVERIFIED, while brand-vs-activation-F05 cited the same facts to `binet2013longshortslides` | brand-growth F13, Frameworks, Open disagreements; jsonl | Re-opened the IPA deck: slide 2 gives "996 campaigns, 700 brands, 83 categories"; the chart reads "Optimum: ~40%" activation, titled "The 60:40 rule". brand-growth now cites `binet2013longshortslides` (record copied, domains unioned); the blog is kept under an honest id `grande2023longshort10` for the awards-questionnaire point only. UNVERIFIED tags removed. |
| 2 | `sharp2022mi3binet` (brand-growth, graded D, author Sharp) and `sharp2022mi3talk` (brand-vs-activation, C, news) are the same URL | brand-growth F13, Open disagreements; jsonl | Unified to `sharp2022mi3talk`. |
| 3 | Same claim graded differently: "competing brands' buyer profiles differ little" C in brand-growth-F06, B in positioning-and-niche-F07 | brand-growth F06; jsonl | brand-growth-F06 now cites the same three papers (Hammond 1996, Uncles 2012, Anesbury 2017) and is graded B; counts line updated (B 2, C 13). |
| 4 | `reinartz2000profitability` (business-models) and `reinartz2000longlife` (retention) are the same paper (DOI 10.1509/jmkg.64.4.17.18077) | bmo F14, M02, Open disagreements; jsonl | Unified to `reinartz2000longlife`. Claims and grade C already matched. |
| 5 | `luguri2019dark` (business-models) and `luguri2021shining` (ethics) are the same paper, published 2021 | bmo F11, Do-not-use; jsonl | Unified to `luguri2021shining`. Effect sizes are consistent: bmo's ">2x mild, almost 4x aggressive" = ethics' 25.8% and 41.9% vs 11.3%. |
| 6 | FTC negative-option status worded three ways: V5b (bmo-F11) relied on an "Oct 2026 FTC notice"; V7 (market-iran-F23) said "no later negative-option document in the Federal Register"; us.md "no later step"; ethics-F09 "no proposed rule after it" | bmo F11 and Do-not-use; market-iran F23; us.md; ethics F09 | Checked the Federal Register API and the FTC rule page. Facts: 2024 amendments announced 16 Oct, published 15 Nov 2024; vacated by the Eighth Circuit (Custom Communications v. FTC, 142 F.4th 1060; 8 Jul 2025 per law-firm alerts); final rule restoring pre-2024 text published and effective 12 Feb 2026 (2026-02866); ANPRM announced 11 Mar, published 13 Mar 2026 (2026-04952), comments closed 13 Apr 2026. Later FR items are housekeeping only: Aug 2026 regulatory agenda (2026-16617) and a 14 Oct 2026 Paperwork Reduction Act notice (2026-20971) on the rule "as written before courts vacated" the 2024 rule; this is V5b's "Oct 2026 notice". No NPRM or final rule as of 26 Nov 2026. V7's "no later document" was wrong; "no later rulemaking step" is right. One status sentence now appears in all four places. |
| 7 | Same FR documents under different ids: `federalregister2026negativeoption` (bundled, in bmo and market-iran, with two different titles and URLs) vs `ftc2026conformingrule` + `ftc2026negoptionanprm` (ethics) | bmo, market-iran, us.md; jsonl | Bundled id retired; all three files now use the ethics ids, plus a new `ftc2026negoptionpra` (Oct 2026 PRA notice) and `ftc2026negativeoption` (FTC rule page, re-opened). Source counts updated (bmo 39, market-iran 55). |
| 8 | Same regulatory-status fact graded B (market-iran F23, us.md), C/"official" (bmo F11) and D (ethics F09) | bmo F11, ethics F09 | Status claim graded B everywhere (official records read at source). ethics counts line updated (B 2, D 9). The jsonl copies of the two FR records in my domains carry B; merge keeps the strongest. |
| 9 | `binet2014biasresponse` id carried 2014, but the blog is dated 8 June 2018 | brand-vs-activation F12, Open disagreements; jsonl | Renamed `binet2018biasresponse`. |

Retired ids now appear only inside Verifier lines, in backticks, so they no longer read as citations.

## Checked and consistent (no change)
- `romaniuk2007differentiation`: C in brand-growth-F07 and positioning-and-niche-F06.
- Double jeopardy B (brand-growth-F02) and brand-growth-M03's narrower version (B): consistent.
- 60:40: C in brand-growth-F13 and brand-vs-activation-F05; myth X for "for everyone" in brand-vs-activation-M03.
- 95:5: D in brand-growth-F11 and X as "a measured law" in brand-growth-M02; no other domain grades it.
- Reinartz & Kumar findings: retention-and-referral-F08 and bmo-F14/M02 both C, same direction.
- Loyalty programme meta-analysis: A (direction only) in consumer-and-local-marketing-F11; not graded elsewhere.
- Inflation figures: market-iran and `context/markets/iran.md` agree (88.7% y/y, 76.8% 12-month average, 4.4% monthly,
  goods 119.4% vs services 48.3%).

## Problems the lead should know about
- **Re-run `research/merge.py`.** `research/myths.md` still cites `reinartz2000profitability` and `research/sources.jsonl`
  still holds the retired ids; both are generated files, so I did not edit them.
- **Cross-cluster aliases I did not rename** (to avoid colliding with V8b editing the other side). The lead should map
  them on merge: `montoya2017mereexposure` (brand-vs-activation) = `montoya2017exposure` (persuasion-science);
  `chernev2015choice` (bmo) = `chernev2015overload` (persuasion-science); `lambrecht2006paying` (bmo) =
  `lambrecht2006tariffbias` (pricing); `covington2026negativeoption` (market-iran) is one of the three firms bundled in
  `law2026negoptionanprm` (ethics).
- **Grading convention for official/legal facts differs by domain.** `ftc2023endorsementguides` is B in market-iran and D
  in ethics-and-dark-patterns. I aligned only the negative-option status (B). The skills need one rule, e.g. "official
  record read at source = B for the fact; legal advice built on it = D".
- **Open gap that matters for contradiction 3:** Sharp & Sharp 1997 (`sharp1997loyalty`, consumer-and-local-marketing-F14)
  is the only panel-data counterweight to the loyalty-programme meta-analysis, and it is still unopened. OpenAlex and
  Semantic Scholar have no abstract (publisher elided); ScienceDirect blocks automated access.
- Ids using the online-first year rather than the print year (`dorotic2011loyalty`, `faramarzi2023servitization`,
  `hogreve2008twenty`, `meyer2013guarantees`, `binet2018b2bfiveprinciples`) were left as they are: the records state both
  years.
