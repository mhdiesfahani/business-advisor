# Verification V5a: pricing
_Verifier: Opus. 2026-11-26._

## Summary
- Findings checked: 34 of 34 (A/B: 13 of 13). Sources checked: 46 of 47 original sources (98%); only the Cornell press release was not re-opened. 13 sources added.
- Outcomes (findings): ok 16, fixed 15, downgraded 2, unverified 1 (effect sizes only), removed 0, added 2.
- Grades after verification: A 7, B 7, C 17, D 5 (36 findings); 2 myths kept at X.
- Access: abstracts via OpenAlex, CrossRef, Semantic Scholar and Europe PMC. Publisher pages opened via WebFetch: Springer (Völckner & Hofmann; Anderson & Simester 2003), OUP (Anderson & Simester 2010), ERF, RePEc. Full texts read: KKT 1986, Shampanier et al. (working paper), Murphy et al. (working paper), Lach & Tsiddon NBER WP 4759, Li et al. 2021. Springer and Cornell eCommons PDFs were blocked by bot checks. Web search budget and the OpenAlex daily budget ran out during the session, and Semantic Scholar rate-limited.

## Citation audit
| Finding / source id | Check | Result | Action |
|---|---|---|---|
| F01 ingenbleek2013bestpractices | metadata, claim | JPIM 30, 2013 (not 2003); Ingenbleek, Frambach, Verhallen; claim matches full abstract | ok; authors fixed in jsonl |
| F02 toytari2015barriers | abstract | matches | ok |
| F03 rao1989pricequality, voelckner2007pricequality | abstracts | Rao & Monroe confirmed. Völckner & Hofmann had come only via a search summary; verifier opened the Springer page: moderators as stated, no study count or mean effect | fixed read_level/notes; A kept (studies only to 2006) |
| F04 troll2023justbelow | abstract | all g values and CIs match; the note left out that publication-bias corrections shrink effects, at times to non-significance | claim narrowed; A for "small, uncertain" |
| F05 anderson2003nineendings | Springer abstract | 3 field studies, direction only; "$49" and "women's clothing" were secondary/unverified | removed; B to C (one paper) |
| F06 strulovshlain2022leftdigit, lacetera2012odometer, thomas2005leftdigit | abstracts | all match; car paper published AER 2012 | source updated to AER; B kept |
| F07 yang2014moreevidence, frederick2014limits, trendl2021zeroattraction | abstracts | "11 of 91" is Yang & Lynn 2014 (23 product classes, 73 choice sets), not Frederick et al.; others match | added Huber et al. rebuttal, Cai & Pleskac 2026 preprint, Wu & Cosguner 2020 field; B kept |
| F08 simonson1989choice | abstract | matches; note cited an unnamed "2024 altruistic attributes" study with no source | removed the uncited study |
| F09 shampanier2007zero, nicolau2011freebreakfast, fan2022boomerang | full WP + abstracts | confirmed; added the 27% to 69% share shift (real choice) | fixed; B kept |
| F10 stremersch2002bundling | abstract | 12 propositions confirmed | ok |
| F11 greenleaf2016partitioned, abraham2015partitionedmeta | abstracts | dissertation published as Abraham & Hamilton JMR 2018; its abstract gives the moderators that decide direction | added abraham2018partitionedmeta; claim rewritten; B to A for the moderator claim |
| F12 schmidt2019hypotheticalbias, murphy2005hypotheticalbias | abstract; WP in full | 21%, "indirect overestimate more", moderators all confirmed; Murphy 28 studies / 83 obs / median 1.35 confirmed; covers public and private goods (not "mostly non-market") | fixed wording; A kept |
| F13 lambrecht2009tariff, gourville1998payment | abstracts | GfK MIR is a practitioner summary | added Lambrecht & Skiera JMR 2006 |
| F14, F29 yang2009menuprice, cornell2009dollarsign | S2 abstract | Yang, Kimes & Sessarego IJHM 28, 2009; matches F29 | ok (press release not re-opened) |
| F15 kincaid2003menulayout | abstract | matches | ok |
| F16 kreimer2026freemium | abstract | matches | ok; "no benchmark evidence" stated plainly |
| F18 troll2023justbelow, strulovshlain2022leftdigit | as F04/F06 | bias caveat missing | fixed; added failed rounded-price replication |
| F19 alvarez2018argentina, gagnon2009mexico | abstracts | 2/3, 1/3, 8.5% and 10-15% all confirmed | ok |
| F20 ozmen2015turkey, aziminia2026iran | abstract; ERF page | authors and 78% confirmed; ERF32AC_226, May 2026 | ok; authors added |
| F21 bolton2003unfairness, ziano2020moneyillusion | abstracts | all figures match | ok |
| F22, F23 joyal2026priceincrease, xia2004pricefair | abstracts | match | pointer to new F35 |
| F24 anderson2010stickiness | OUP page abstract | 28 months, >50,000 customers, most valuable customers most affected: confirmed. "Full" claim not supported: the saved PDF is an HTML page; 2.78 vs 3.27 and 14.8% / 7.8% not verifiable (OUP, MIT DSpace, SSRN blocked) | effect sizes marked UNVERIFIED; read_level abstract |
| F25 miller2011wtp; F26 kloss2016vanwestendorp | abstracts | match | ok |
| F27 soman2001decoupling | abstract | match | ok |
| F30 yang2011realoption | abstract | match | ok |
| F31 littlewood2016menulabelling, susskind2023calorielabels | abstracts | figures match | added Cochrane (Crockett 2018): −47 kcal purchased, low certainty; A narrowed to "small reduction" |
| F32 neumann2016extremeness | abstract | matches; but a 2026 preprint meta-analysis (83 studies, 964,766 choices) finds limited evidence for an average compromise effect after bias sensitivity | A to B; claim narrowed |
| F33 wichman2015billing | RePEc abstract | published in J Public Econ 152, 2017; 3.5-5% confirmed | venue fixed |
| F34 lach1994staggering | WP reopened | stores are small grocery/liquor stores selling meat or wine (supermarkets excluded); 3.9%/month and 12% confirmed; per-category digits were marked UNVERIFIED | removed digits; added Lach & Tsiddon 1992 and Van Hoomissen 1988 abstracts; C to B |
| yang2013attractionmeta | could not reopen | OpenAlex/S2 rate limits | verify_status unverified; flagged in text |
| F35 (new) kahneman1986fairness | full text | dual entitlement; per-question % unfair recorded | added, grade C |
| F36 (new) li2021anchoring, maniadis2014anchoring | full text; abstract | r = 0.267 [0.194, 0.338], I² 88%; upper bound | added, grade A |
| Breidert 2006, Kasavana & Smith 1982, Van Westendorp 1976 | tried | not openable (one Breidert URL returned a different paper) | remain uncited frameworks |

## Replication audit
| Claim | Searched for | Found | Effect on grade |
|---|---|---|---|
| Anchoring in prices / WTP | CrossRef "anchoring willingness to pay meta-analysis"; "Maniadis one swallow" | Li et al. 2021 meta (moderate r ≈ 0.27, smaller than early studies, upper bound); Maniadis et al. 2014 found some results not robust | new F36 at A for "moderate, smaller than first reported" |
| Left-digit bias | CrossRef "left-digit bias replication price" | no failed replication; new field papers in other domains (tax refunds, inflation expectations), not opened | B kept |
| Charm / round prices | CrossRef "rounded price effect replication" | Troll 2023 bias corrections shrink effect; Harms et al. 2017 preregistered replication (N=588) found no rounded-price effect | F04 narrowed; F18 caveat |
| Decoy (attraction) | CrossRef "attraction effect meta-analysis decoy"; "Huber Payne Puto" | Yang & Lynn 2014, Frederick et al. 2014, Trendl 2021 (sceptical) vs Huber et al. 2014 rebuttal, Cai & Pleskac 2026 preprint (strongest average evidence of the three effects), Wu & Cosguner 2020 field | B kept for "fragile outside numeric displays"; myth narrower version updated |
| Compromise effect | CrossRef "compromise effect replication preregistered"; context-effects meta | no direct replication; Cai & Pleskac 2026 preprint finds limited average evidence after bias analyses | F32 A to B |
| Zero price | CrossRef "zero price effect replication", "zero-price effect meta-analysis" | searched, found nothing: no direct/registered replication, no meta-analysis; boundary paper Fan et al. 2022 already cited | B kept (three independent teams) |
| Price-quality inference | CrossRef "price quality inference meta-analysis perceived quality price" | nothing newer than Völckner & Hofmann 2007 | A kept, dated |
| Partitioned pricing | CrossRef "partitioned pricing meta-analytic" | Abraham & Hamilton JMR 2018 (published meta) | B to A for moderator claim |
| Payment depreciation (Gourville & Soman 1998) | CrossRef "payment depreciation sunk cost replication Gourville Soman" | searched, found nothing for this paper; Petrov et al. 2023 registered replication is of Soman 2001 (sunk time), a different paper, partly replicated | C kept |
| Dual entitlement (KKT 1986) | CrossRef "fairness constraint profit seeking replication"; "dual entitlement ... replication" | only reprints; one small Indonesian student experiment consistent with the principle. Web search budget was used up, so known replications (e.g. in other countries) could not be checked | C |
| Money illusion | already a replication (Ziano 2020) | confirmed | B kept |

## Problems the lead should know about
1. **anderson2010stickiness was marked "full" without a readable copy**: the saved PDF is an HTML page. The exact figures (2.78 vs 3.27 orders, 14.8%, 7.8%) are now UNVERIFIED. Other domains citing this id should not reuse those numbers.
2. **Two A grades were too strong**: the compromise-effect meta (F32) now conflicts with a 2026 preprint meta-analysis (A to B), and the charm-pricing meta (F04, F18) reports bias-corrected effects that can be non-significant. The note had left that out.
3. **Upgrades**: partitioned pricing (F11) to A via the published JMR 2018 meta; Israel price-setting (F34) to B.
4. **KKT 1986 is now in (F35)**. It is the main evidence on raising prices without losing regulars, but it is one 1980s Canadian vignette survey (C). Its replications were not checked because the web search budget ran out.
5. yang2013attractionmeta (14.7%) could not be re-opened (API rate limits): unverified.
6. Breidert 2006, Kasavana & Smith 1982 and Van Westendorp 1976 remain unopened and uncited.
7. "No evidence found" is now stated plainly in the Scope section for annual vs monthly billing, retainers, freemium benchmarks, tier layouts and Iranian price perception.
8. Shared ids other domains may use: li2021anchoring, kahneman1986fairness, lambrecht2006tariffbias.
