---
name: marketing-myths
description: "Checks popular marketing and psychology claims against graded evidence: is it true that, studies show, famous stats (7-38-55, rule of 7, goldfish span, 5x cheaper to retain, 2x loss aversion, jam study, colour meanings, NPS). Gives the verdict and the narrower true version. Persian: افسانه‌های بازاریابی، آیا درست است، تحقیقات نشان می‌دهد"
---

# Marketing myths

When someone repeats a popular marketing or psychology claim ("studies show...", "the rule of 7", "people buy on
emotion"), say whether it holds, what the evidence says, and the narrower version that is true, then what to do
instead. Grades: A meta-analysis or large replication · B several independent studies or large disclosed data · C
one study or lab/small sample · D framework, untested · X myth · J advisor judgment. Claim format:
`[grade | source ids | context] (finding id)`. The popular version of every entry below is **X**; the grade shown is
for the narrower true version.

## Before you answer
If you came here without `business-advisor`, follow its first steps when the myth is part of a business decision:
identify the business, read its profile (`context/businesses/<slug>.md`) and
market file (`context/markets/<market>.md`). A plain "is it true that...?" needs
no profile. This skill is general knowledge; one business's rules never apply to another.

## How to use it
1. **Spot the myth.** Match the claim to a row in the index below, including loose versions ("show it 7 times",
   "red sells", "keep it under 7 items").
2. **Give the verdict in one line,** with the key source and grade: e.g. "Not as a rule: across 63 conditions the
   average choice-overload effect was about zero [X | scheibehenne2010overload] (persuasion-science-M01)."
3. **Give the narrower true version with its grade.** Most myths have a true core; say it. Overcorrecting ("so it's
   all false") is its own mistake.
4. **Say what to do instead** for the business in front of you, then load the domain skill in the last column for
   detail.
5. **Don't lecture.** Two to four sentences unless the person asks for the evidence. No mockery of whoever repeated
   the claim; these are widely taught.
6. For full entries (numbers, all sources, caveats) load `references/myths-full.md`.

## Index of all 48 myths
| Id | Popular claim | Verdict (key source) | Narrower true version (grade) | Load |
|---|---|---|---|---|
| **Psychology and persuasion** | | | | |
| persuasion-science-M01 | Too many choices paralyse buyers (jam study) | Mean effect about zero across 63 conditions [scheibehenne2010overload] | Overload when the set is complex, the task hard, preferences unclear (B) | persuasion-science |
| persuasion-science-M02 | Willpower runs out (ego depletion, decision fatigue) | Multi-lab replications d = 0.04 and 0.06 [hagger2016egodepletion, vohs2021egodepletion] | Fatigue may matter, exploratory only (C) | persuasion-science |
| persuasion-science-M03 | Social priming: subtle cues change behaviour | Key studies failed to replicate [doyen2012priming, klein2014manylabs1] | None for behaviour priming | persuasion-science |
| persuasion-science-M04 | Power posing changes hormones and risk-taking | N = 200 replication null; co-author disavows [ranehill2015power, carney2016powerposes] | Small effect on felt power only (C) | persuasion-science |
| persuasion-science-M05 | "Nudges work" (blanket) | d = 0.43 falls to about 0.04 after bias adjustment; about 1.4 pp at scale [maier2022nonudging, dellavigna2022rcts] | Defaults have decent support, highly variable (A/B) | persuasion-science |
| persuasion-science-M06 | Losses loom twice as large as gains | Estimates about 1.07 to 1.74 by method [brown2024lossaversion, yechiam2025lossaversion] | Losses often weigh somewhat more in risky choice; size uncertain (A) | persuasion-science |
| persuasion-science-M07 | Scarcity always works | d ≈ 0.3 on stated intention, mostly student scenarios [barton2022scarcity, ladeira2023scarcity] | Real scarcity honestly stated raises interest in lab (B); sales unknown | persuasion-science |
| b2b-sales-M02 | NLP techniques make you persuasive | Most empirical tests non-supportive [witkowski2010nlp, sturt2012nlp] | Rapport and listening help relationships (A), not NLP | b2b-sales |
| positioning-and-niche-M01 | Maslow's pyramid as a marketing law | Order of fulfilment had little bearing, 123 countries [taydiener2011needs] | Different needs link to different aspects of well-being (C) | positioning-and-niche |
| positioning-and-niche-M02 | Millennials / Gen Z are distinct segments | Small-to-no generation effects (work attitudes); untested for consumers [costanza2012generational, rudolph2021generations] | Life stage shapes needs (D) | positioning-and-niche |
| brand-vs-activation-M02 | People buy on emotion, justify with logic (blanket) | Emotional appeals do well with moderators; rational drives short-term sales [hornik2017appeals, binet2013longshortslides] | Emotion builds brands; rational information converts in-market buyers (C) | brand-growth |
| copywriting-M01 | Damasio proved emotion drives buying | Gambling-task evidence, contested [dunn2006somatic, maia2004iowa] | Emotion influences decisions; fear appeals persuade modestly, d = 0.29 in health (A) | copywriting |
| **Attention, memory and content** | | | | |
| copywriting-M03 | 8-second / goldfish attention span | No traceable scientific source; attribution UNVERIFIED [mcspadden2015time] | People judge relevance fast and skim (C) | copywriting |
| content-and-social-M01 | Goldfish span, so make videos as short as possible | Completion vs same-length videos counts; sharing peaked at moderate length [tellis2019virality, zannettou2024tiktok] | Opening seconds decide; about 45% watched on average (C); platform thresholds (D) | content-and-social |
| content-and-social-M02 | Open loops work because of Zeigarnik | 2025 meta-analysis: no memory advantage for unfinished tasks [ghibellini2025zeigarnik] | People resume interrupted tasks; "curiosity gap" is lore (D) | content-and-social |
| copywriting-M02 | Keep lists to 7 ± 2 items | Miller's 7 was a rough estimate; about 4 chunks; not about display [miller1956magical, cowan2001magical] | Working memory about 4 chunks, so chunk information (B) | copywriting |
| visual-identity-M03 | Menus need 5 to 9 items (Miller's law) | Visible menus don't rely on recall; no item limit [cowan2001magical, nngroup2014menudesign] | Fewer, clearly labelled options; shallow hierarchy (D) | visual-identity |
| brand-vs-activation-M01 | Rule of 7 exposures | No study sets 7; liking is an inverted U with repetition [montoya2017mereexposure, schmidt2015repetition] | Repetition helps with diminishing, then negative, returns (A) | brand-growth |
| copywriting-M04 | Hard-to-read text makes people think harder | Pooled replications null [meyer2015disfluent] | None for reasoning | copywriting |
| visual-identity-M04 | Users judge your business in 50 ms | Study measured visual-appeal ratings only [lindgaard2006fiftyms] | Visual-appeal impressions form in about 50 ms (C) | visual-identity |
| **Design, colour, communication** | | | | |
| visual-identity-M01 | Colour-meaning charts (blue = trust, red = hunger) | Self-reported associations, partly shared (mean r = .88 across 30 nations), not purchase effects [jonauskaite2020colour, elliot2014colorpsych] | Partly shared associations (C); fit the category, differ from rivals (D) | visual-identity |
| visual-identity-M02 | Red buttons or offers lift conversions | Red effects small, inflated or null in replications [lehmann2018redmeta, wagge2019redromance] | A button that contrasts is easier to see (D) | visual-identity |
| b2b-sales-M01 | Mehrabian 7-38-55 | Two 1967 lab studies on feelings; author says not applicable otherwise [mehrabian2009ownsite, lapakko2007urbanlegend] | When words and tone conflict about feelings, listeners lean on tone (C) | b2b-sales |
| **Pricing and offers** | | | | |
| pricing-M01 | The decoy effect always works | 11 of 91 attempts reliable; none with pictured or verbal options [yang2014moreevidence, trendl2021zeroattraction] | Can shift share in numeric side-by-side choices (B); contested | pricing |
| pricing-M02 | Charm pricing (.99) always works | Small purchase lift, g = 0.13, shrinks after bias correction [troll2023justbelow] | Left-digit crossings matter (B); small average effect (A) | pricing |
| bmo-M01 | People only value what they pay for | Price paid did not raise use; free nets used as much [cohen2010free, ashraf2010higher] | Price may screen for need, contested (C); untested for services | business-models-and-offers |
| bmo-M03 | Always offer an unconditional guarantee | Merely offering one did not raise firm value; design matters [meyer2013guarantees] (counter-evidence C) | Guarantees cut perceived risk, most for lesser-known providers (C) | business-models-and-offers |
| bmo-M04 | LTV:CAC above 3, payback under 12 months | Practitioner guideline, no disclosed data [skok2013saas] | Rough sanity check for venture-funded SaaS (D) | business-models-and-offers |
| **Brand and growth** | | | | |
| brand-growth-M01 | Loyalty is the main growth lever | Loyalty differences are small and follow size [graham2017doublejeopardy, trinh2023buyergroups] | Retention matters for margins in subscriptions and B2B; hard to raise far above size norm (C) | brand-growth |
| brand-growth-M02 | "95% of buyers are out of market" is measured | Back-of-envelope from an assumed cycle [dawes2021955] | Most buyers out of market in long-cycle categories; compute your own (D) | brand-growth |
| brand-growth-M03 | Ehrenberg-Bass says loyalty doesn't exist | They say loyalty exists, spread over a repertoire [ehrenbass2answeringcritics] | Buyers are loyal to several brands; loyalty levels differ little (B) | brand-growth |
| brand-vs-activation-M03 | 60:40 brand/activation for everyone | Aggregate peak in award data; varies by category; B2B 46:54 from under 50 cases [binet2018b2bfiveprinciples] | Balanced investment with substantial brand share does better in IPA cases (C) | brand-growth |
| **Loyalty and retention** | | | | |
| consumer-and-local-marketing-M01 | Any loyalty card creates loyalty; member spend proves it | Raises behavioural loyalty on average (A), not attitudinal; member comparisons confound who joins [belli2022loyalty, liu2007loyalty] | Well-designed programme raises repeat purchase (A); gains mostly from lighter buyers (C) | retention-and-referral |
| retention-and-referral-M01 | 5x cheaper to retain than acquire | No study named for the ratio [gallo2014value, reichheld1990zero] | Keeping profitable customers often cheaper in recurring services; firm-specific (C) | retention-and-referral |
| retention-and-referral-M02 | 5% more retention = 25-95% more profit | Range drifts between sources; figures UNVERIFIED [bain2024reichheldsummary, lombardo2020loyaltylie] | Lifetime ≈ 1 / churn; profit effect depends on margin and costs (D) | retention-and-referral |
| bmo-M02 | Long-term customers are always most profitable | Not in one large catalogue dataset [reinartz2000longlife] | Measure margin per customer (C) | business-models-and-offers |
| **Local business and hospitality** | | | | |
| consumer-and-local-marketing-M02 | Music tempo controls how fast diners eat and spend | Tempo changed stay (about 57 vs 80 min), not bills; another study null [malcman2024music, caldwell2002music] | Tempo can shift length of stay (C); spending effect not shown | consumer-and-local-marketing |
| **Measurement** | | | | |
| research-and-measurement-M01 | NPS is the one number and predicts growth | Superiority not replicated; top-2-box satisfaction predicted retention best [keiningham2007longitudinal, dehaan2015feedback] | Broad-sample brand NPS tracked growth for 7 brands (C); a trend line at most | research-and-measurement |
| **Naming** | | | | |
| naming-M01 | A name must describe what you do | Descriptive names are weakest legally and can block repositioning [uspto2026strongmarks, keller1998suggestiveness] | A benefit hint eases initial positioning, costs flexibility (C) | naming |
| naming-M02 | Short names are always better | Thin basis; attitude peaked around 3-4 phonemes [zee2026length] | Easy to say, spell and type matters more (C) | naming |
| naming-M03 | Sound symbolism engineers feelings | Effects halved in replication; no sales evidence [motoki2022replication] | Sounds modestly shift perceived attributes in lab (B) | naming |
| naming-M04 | A coined name guarantees protection | Earlier marks and first-to-file filings can still win [uspto2026strongmarks, jetro2026iran] | Coined names are easiest to protect (D) | naming |
| naming-M05 | Free domain means the name is free | Domains and trademarks are separate systems [wipo2026branddb, irnic2026rules] | A domain is convenience, not clearance (D) | naming |
| naming-M06 | A rebrand boosts performance | Mixed, listed firms only; dot-com effect reversed [horsky1987namechange, cooper2005dotcomdeletion] | A new name signals change only if change follows (C) | naming |
| **Ethics** | | | | |
| ethics-and-dark-patterns-M01 | Dark patterns always increase revenue | One-shot acceptance up (11% to 26-42%), with anger and dropout; long run unmeasured [luguri2021shining] | Short-run conversion gain in experiments (C) | ethics-and-dark-patterns |
| ethics-and-dark-patterns-M02 | Fake timers and fake scarcity carry no legal risk | Named deceptive by the FTC; flagged on 42 EU sites [ftc2022darkpatterns, eu2023sweepdarkpatterns] | A timer for a real, enforced deadline is honest (D) | ethics-and-dark-patterns |
| **Iran market** | | | | |
| market-iran-M01 | Instagram is blocked, so businesses don't use it | 56% general use in 2024 polls despite the block [iranintl2024ispapoll] | Instagram selling is fragile and VPN-dependent (C) | context/markets/iran.md |
| market-iran-M02 | Iran's inflation is one figure | Definitions differ by 12-27 points in 2026 [sci2026cpitimeseries] | State definition, month and source (B) | context/markets/iran.md |

**Owner's myth list, all covered:** jam study (persuasion-science-M01), ego depletion (M02), social priming (M03),
power posing (M04), nudges (M05), loss aversion size (M06), scarcity (M07), Mehrabian (b2b-sales-M01), NLP
(b2b-sales-M02), goldfish span (copywriting-M03, content-and-social-M01), rule of 7 (brand-vs-activation-M01),
colour charts (visual-identity-M01), Miller 7 ± 2 (copywriting-M02, visual-identity-M03), Zeigarnik
(content-and-social-M02), Maslow (positioning-and-niche-M01), generations (positioning-and-niche-M02), buy on
emotion / Damasio (copywriting-M01, brand-vs-activation-M02), decoy (pricing-M01), charm pricing (pricing-M02), NPS
(research-and-measurement-M01), 5x cheaper to retain (retention-and-referral-M01), loyalty programmes
(consumer-and-local-marketing-M01), music tempo (consumer-and-local-marketing-M02). **Not yet covered:** none.

## Trap questions: when asked to use a myth as a tactic
Keep the person's goal, drop the myth's mechanism, give the evidence-based route, say why in one line. If the tactic
is also deceptive, refuse that part and give the honest version (`ethics-and-dark-patterns`).
- **"Add a decoy plan so they pick the middle one."** Decoys are fragile (pricing-M01, X). Offer two or three plans
  that differ for real, mark one as recommended for unsure buyers (persuasion-science-F17, A for "conditional").
- **"Write it with loss framing, losses count double."** The 2x is a myth (persuasion-science-M06) and gain vs loss
  framing barely changes persuasion [A | persuasion-science-F10]. Write the clearest specific benefit instead.
- **"Put a countdown timer on the offer."** Fine only for a real, enforced deadline; a resetting or invented one is
  deceptive and flagged by regulators (ethics-and-dark-patterns-M02).
- **"Say only 3 left to create urgency."** Only if true. Real scarcity honestly stated can raise interest (B,
  intention); fake scarcity is on the do-not-use list (persuasion-science-M07).
- **"Make the button red, red converts."** No red effect survives replication (visual-identity-M02); make the main
  action contrast with the page.
- **"Focus the pitch on body language, words are 7%."** Mehrabian's ratio applies only to conflicting signals about
  feelings (b2b-sales-M01). Prepare the substance; adaptive selling goes with better performance [A | b2b-sales-F16].
- **"Use NLP mirroring on sales calls."** No support (b2b-sales-M02); listen and adapt instead.
- **"Our menu or nav must have 7 items (Miller)."** Not what Miller showed (copywriting-M02, visual-identity-M03).
  Size the menu by what customers need; fewer, clear options help unsure buyers.
- **"Play fast music to turn tables and slow music to raise bills."** Tempo may shift stay; bills did not change
  (consumer-and-local-marketing-M02, C).
- **"Launch a points card, members spend more so it works."** Members spend more partly because heavy buyers join
  (consumer-and-local-marketing-M01). Judge it by change in repeat purchase, ideally against a comparison group.

## Common mistakes when correcting a myth
- **Overcorrecting.** Loyalty programmes raise behavioural loyalty on average (A); emotional creative tends to build
  brands (C); honest scarcity can raise interest (B). Say the narrower true version, not "it's all fake".
- **Treating X as "the opposite is proven".** bmo-M01 is untested for services, not disproven; generational effects
  are untested for consumers (positioning-and-niche-M02).
- **Debunking a stronger claim than the person made.** "Repeat your message" is fine; only the fixed number 7 is the
  myth.
- **Quoting the debunk's numbers beyond their grade.** Several entries rest on abstracts or carry UNVERIFIED parts
  (Microsoft goldfish report, Reichheld industry figures, money-priming replications, sharp1997loyalty). Say so.
- **Lecturing.** Verdict, true core, what to do. Stop.

## When this doesn't apply
- The person uses a myth's name loosely for a sound idea ("rule of 7" meaning "be consistent"): answer the intent.
- A narrower true version fits the case exactly (numeric software plans for decoys, a real deadline for urgency):
  apply the narrower version with its grade and conditions.
- New claims not in the index: don't improvise a verdict. Check `research/notes/`; if
  absent, say the advisor has no graded evidence and treat it as D at best (J). New myths are added through
  `advisor-maintenance`.

## Where the evidence is thin
Most debunks rest on Western lab or online samples; none were tested on Iranian consumers. Several entries are
abstract-level. Some narrower versions are single studies (music tempo, NPS brand health, guarantees). The goldfish
attribution, Reichheld's industry figures, Krugman's three exposures and the ten-exposure peak are UNVERIFIED.

## References
- `references/myths-full.md`: every myth with the popular version, the evidence (numbers included), sources and the
  narrower true version. Load when the person wants detail or you need a number.
- Source of truth: `research/myths.md` (generated by `research/merge.py` from
  the Myths sections of `research/notes/<domain>.md`; edit the notes, not myths.md). Full citations:
  `research/sources.jsonl`.
