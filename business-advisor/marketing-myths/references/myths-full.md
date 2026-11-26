# Marketing myths: full entries

Compact copy of `research/myths.md` (generated from the Myths sections of `research/notes/*.md`), as verified on
2026-11-26 (V1-V8b). Verifier corrections are folded into the text; their audit trail stays in the notes. Every entry
is grade **X** for the popular version; the grade in "Narrower true version" is for that narrower claim. Source ids
are in `research/sources.jsonl`. Read levels in brackets where only an abstract
or a pointer was seen.

Format per entry: popular version · what the evidence says · sources · narrower true version (grade) · skill.

## Psychology and persuasion

### persuasion-science-M01 · "Too many choices paralyse buyers" (the jam study)
- **Popular:** 24 jams sold far fewer than 6, so cut options.
- **Evidence:** The original studies found more purchases with 6 than with 24 or 30 options. Across 63 conditions
  the mean effect was virtually zero. A later meta-analysis finds overload only under certain conditions.
- **Sources:** iyengar2000choice, scheibehenne2010overload, chernev2015overload
- **Narrower true version (B):** Overload is more likely when the set is complex, the task is hard, preferences are
  unclear and the buyer wants to minimise effort. Related: persuasion-science-F17 (A for "no reliable average
  effect; conditional and highly variable").
- **Skill:** `persuasion-science`

### persuasion-science-M02 · "Willpower is a depleting resource" (ego depletion, decision fatigue)
- **Popular:** Self-control runs out after use, so people decide worse after resisting temptation.
- **Evidence:** Two large preregistered multi-lab replications found effects near zero: d = 0.04, 95% CI -0.07 to
  0.15 (23 labs, N = 2,141) and d = 0.06 (36 labs, N = 3,531; data about 4 times more likely under the null). The
  second found, in exploratory tests only, a larger effect with more self-reported fatigue.
- **Sources:** hagger2016egodepletion, vohs2021egodepletion
- **Narrower true version (C):** Fatigue may matter for performance (exploratory). No support for "decision fatigue"
  advice.
- **Skill:** `persuasion-science`

### persuasion-science-M03 · Social priming ("subtle cues change behaviour")
- **Popular:** Words about old age make people walk slower; money images make people less helpful.
- **Evidence:** A replication of the elderly-walking study with automated timing found no effect; an effect appeared
  only when experimenters expected it. Many Labs 1: flag priming and currency priming did not replicate. Money-priming
  replications by Rohrer, Pashler and Harris (2015) reportedly found nothing: not opened, UNVERIFIED.
- **Sources:** doyen2012priming, klein2014manylabs1
- **Narrower true version:** None for behaviour priming in marketing. Ordinary salience and context (a visible price,
  a clear label) is a different claim.
- **Skill:** `persuasion-science`

### persuasion-science-M04 · Power posing
- **Popular:** Two minutes in an expansive pose raises testosterone, lowers cortisol and makes you take more risk.
- **Evidence:** A replication with N = 200 (original N = 42), experimenter blind to condition, found no effect on
  hormones or on any of three behavioural tasks. Co-author Dana Carney's 2016 statement says she does not believe
  power-pose effects are real and lists problems with the original data collection.
- **Sources:** ranehill2015power (full), carney2016powerposes (full)
- **Narrower true version (C):** A small effect on self-reported feelings of power; whether it matters is unclear.
- **Skill:** `persuasion-science`

### persuasion-science-M05 · "Nudges work" (blanket)
- **Popular:** Small design tweaks reliably change behaviour at low cost.
- **Evidence:** d = 0.43 on average but with publication bias; about 0.04 after robust Bayesian bias adjustment;
  about 1.4 percentage points at scale (nudge-unit RCTs); large heterogeneity.
- **Sources:** mertens2022nudge, maier2022nonudging, szaszi2022nudge, dellavigna2022rcts
- **Narrower true version (A/B):** Some structural nudges, defaults above all, have decent support with large
  variation (jachimowicz2019defaults; persuasion-science-F09, A). Expect small effects and measure.
- **Skill:** `persuasion-science`

### persuasion-science-M06 · "Losses loom twice as large as gains"
- **Popular:** A fixed 2x rule for pricing and framing.
- **Evidence:** Meta-analytic estimates run from about 1.96 (uncorrected) and 1.74 (bias-corrected) down to 1.31 and
  about 1.07 in symmetric designs, with moderators and a live dispute over generality. Estimates come from choice
  tasks, not copywriting outcomes. Gain vs loss framing of messages makes almost no difference on average
  (persuasion-science-F10, A).
- **Sources:** brown2024lossaversion, walasek2024lossaversion, yechiam2025lossaversion, mrkva2020lossaversion,
  gal2018lossaversion
- **Narrower true version (A for "size uncertain"):** In risky choice a loss often weighs somewhat more than an equal
  gain, by an amount that depends on the method. No evidence for a universal 2x in marketing.
- **Skill:** `persuasion-science`

### persuasion-science-M07 · "Scarcity always works"
- **Popular:** Limited stock or deadlines always increase sales.
- **Evidence:** Scarcity cues raise stated purchase intention by about d = 0.3 on average, with large variation by
  cue and product, mostly in student scenario studies with weak bias checks; very little evidence on real purchases.
- **Sources:** barton2022scarcity, ladeira2023scarcity
- **Narrower true version (B for intention; unknown for sales):** Real scarcity, honestly stated, tends to raise
  interest in lab settings, more for some product types. Fake scarcity is on the do-not-use list.
- **Skill:** `persuasion-science`, `ethics-and-dark-patterns`

### b2b-sales-M02 · "NLP techniques make you more persuasive in sales"
- **Popular:** NLP rapport, mirroring and eye-pattern reading are research-backed sales tools.
- **Evidence:** A systematic review of NLP and health outcomes found 10 experimental studies in 1,459 hits; four of
  five RCTs showed no between-group difference (limited quantity and quality of research). Witkowski's review of 33
  empirical papers counts 9 supportive (27.3%), 18 non-supportive (54.5%), 6 uncertain (18.2%); the abstract swaps
  the supportive and uncertain percentages. Either way most tests were non-supportive. No sales-specific NLP trials.
- **Sources:** sturt2012nlp (abstract), witkowski2010nlp (full)
- **Narrower true version (A for relationship quality effects):** Generic rapport-building and listening are
  supported in relationship research (palmatier2006relationship); that does not validate NLP. Adaptive selling goes
  with better sales performance (b2b-sales-F16, A).
- **Skill:** `b2b-sales`

### positioning-and-niche-M01 · Maslow's pyramid as a marketing law
- **Popular:** People satisfy needs in strict order, so target the level a segment sits at.
- **Evidence:** In 123-country data, need fulfilment relates to well-being everywhere, but the order of fulfilment
  had little bearing and higher needs can be met without basic ones. The same data show a fairly consistent ordering
  for psychosocial needs, so "no order at all" would also overstate. Wahba and Bridwell 1976 not opened.
- **Sources:** taydiener2011needs (abstract)
- **Narrower true version (C):** Different kinds of needs relate to different aspects of well-being (basic needs to
  life evaluation, social and respect needs to positive feelings). No marketing test seen.
- **Skill:** `positioning-and-niche`

### positioning-and-niche-M02 · Generational marketing stereotypes
- **Popular:** Millennials and Gen Z are homogeneous segments with distinct values and behaviours.
- **Evidence:** Meta-analytic evidence on work attitudes finds small-to-no generation effects; the review literature
  calls support for generations scant and notes age, period and cohort are confounded in cross-sectional designs.
  Debunked for workplace claims; unsupported (not directly tested) for consumer segments.
- **Sources:** costanza2012generational, rudolph2021generations
- **Narrower true version (D):** Life stage and age shape needs; real cohort effects may exist for specific, measured
  behaviours (such as technology exposure), but no rigorous consumer evidence was found.
- **Skill:** `positioning-and-niche`

### brand-vs-activation-M02 · "People buy on emotion and justify with logic" (blanket)
- **Popular:** All purchases, including B2B, are emotional first; rational content is decoration.
- **Evidence:** Emotional appeals outperformed rational and fear appeals in a meta-analysis, with moderators (media,
  year); its abstract could not be re-opened by two verifiers. In IPA data rational messages drive short-term
  activation, emotion drives brand effects.
- **Sources:** hornik2017appeals, binet2013longshortslides, binet2018b2bfiveprinciples
- **Narrower true version (C):** Emotional creative tends to build brands better; rational information converts
  buyers already in the market.
- **Skill:** `brand-growth`, `copywriting`

### copywriting-M01 · "Buy on emotion, justify with logic" (Damasio proved it)
- **Popular:** Neuroscience showed emotion drives purchases; reason only rationalises.
- **Evidence:** Damasio's somatic marker hypothesis was tested mainly with the Iowa Gambling Task in patients with
  prefrontal damage, not buying. A critical review argues the task is cognitively penetrable, the physiological data
  are ambiguous and simpler explanations fit; participants knew more about the decks than first claimed. Which appeal
  persuades (see brand-vs-activation-M02) is a different question from how decisions are made.
- **Sources:** dunn2006somatic, maia2004iowa, tannenbaum2015fear
- **Narrower true version (A for fear appeals in health, d = 0.29):** Emotion influences decisions and some emotional
  messages persuade modestly.
- **Skill:** `copywriting`

## Attention, memory and content

### copywriting-M03 · "Attention span is 8 seconds, shorter than a goldfish's"
- **Popular:** Digital media shrank attention to 8 seconds; goldfish manage 9.
- **Evidence:** Press coverage dates the claim to a May 2015 Microsoft Canada report (online survey of 2,000
  Canadians, EEG of 112 people). Secondary sources say the 8-second and goldfish figures were credited on a slide to
  the website "Statistic Brain", not to Microsoft's measurements; the report was not opened, so this attribution is
  UNVERIFIED. No peer-reviewed measurement of a general 8-second human span, or of goldfish attention, was found.
- **Sources:** mcspadden2015time (news pointer), nielsen2008howlittle
- **Narrower true version (C):** People decide fast whether a page is worth reading and read about a fifth of the
  words (copywriting-F13, F15). That is about relevance, not an 8-second limit.
- **Skill:** `copywriting`

### content-and-social-M01 · "Goldfish attention span, so make content as short as possible"
- **Popular:** People focus for less than a goldfish, so videos must be a few seconds.
- **Evidence:** TikTok's official page says finishing a longer video counts as a strong signal; Instagram compares
  watch time with same-length reels; sharing of video ads peaked at moderate length, not shortest; donated TikTok
  data show about 45% of each video is watched on average.
- **Sources:** tiktok2020recommends, meta2025reelsranking, tellis2019virality, zannettou2024tiktok
- **Narrower true version (D for platform thresholds, C for the 45% figure):** Viewers decide in the first seconds
  (platform thresholds 2 to 3 s) and most leave before the end, so the opening must earn the next seconds. Length is
  not the lever; retention against same-length videos is.
- **Skill:** `content-and-social`

### content-and-social-M02 · "Open loops work because of the Zeigarnik effect"
- **Popular:** People remember unfinished things better, so leave a loop open to hold viewers.
- **Evidence:** A 2025 meta-analysis found no memory advantage for unfinished tasks, but a general tendency to resume
  interrupted tasks (Ovsiankina effect). Lab tasks, not video. Abstract only; counts and sizes not seen.
- **Sources:** ghibellini2025zeigarnik (abstract)
- **Narrower true version (D):** People tend to resume interrupted tasks; whether a curiosity gap in a short video
  works the same way is untested. Treat "curiosity gap" as practitioner lore, not Zeigarnik science.
- **Skill:** `content-and-social`

### copywriting-M02 · "Keep it to 7 plus or minus 2 items"
- **Popular:** Lists, menus, nav bars and bullets must have 5 to 9 items.
- **Evidence:** Miller's paper is about limits on absolute judgment and immediate memory and how chunking stretches
  them. Cowan says Miller meant seven as a rough estimate; pure capacity looks like about four chunks under specific
  lab conditions. Neither concerns how many items to display.
- **Sources:** miller1956magical, cowan2001magical
- **Narrower true version (B for the capacity claim):** Working memory is small (about 4 chunks), so chunk
  information. Visible lists are a different problem; no source opened on list length.
- **Skill:** `copywriting`

### visual-identity-M03 · "Keep menus to 7 ± 2 items (Miller's law)"
- **Popular:** Short-term memory holds seven items, so navigation needs 5 to 9 entries.
- **Evidence:** Miller's number was a rough estimate; the modern estimate is 3 to 5 chunks, and visible menus do not
  rely on recall. NN/g menu guidance gives no item-count limit.
- **Sources:** cowan2001magical, nngroup2014menudesign
- **Narrower true version (D):** Fewer, clearly labelled options are easier to scan; keep the hierarchy shallow.
- **Skill:** `visual-identity`

### brand-vs-activation-M01 · The "rule of 7"
- **Popular:** A prospect must see or hear your message 7 times before buying.
- **Evidence:** No primary study sets 7 as a threshold. The nearest is Krugman's 1972 "three exposures" idea, known
  only from secondary sources (UNVERIFIED). Meta-analyses find no fixed number: liking follows an inverted U with
  repetition; the advertising meta-analysis reportedly puts the attitude peak near ten exposures with moderators
  (detail UNVERIFIED).
- **Sources:** schmidt2015repetition, montoya2017mereexposure
- **Narrower true version (A):** Repetition raises liking with diminishing and eventually negative returns; the
  turning point depends on conditions.
- **Skill:** `brand-growth`

### copywriting-M04 · "Make text hard to read so people think harder"
- **Popular:** Disfluent fonts trigger analytic thinking.
- **Evidence:** Pooled replications show no effect.
- **Sources:** meyer2015disfluent
- **Narrower true version:** None for reasoning. Fluency still affects judged truth in the lab (copywriting-F03, F04).
- **Skill:** `copywriting`

### visual-identity-M04 · "Users decide in 50 ms, so the homepage is everything"
- **Popular:** Users judge your whole business in 50 ms.
- **Evidence:** The study measured visual-appeal ratings of homepages, not judgments of content, usability or
  purchase (misquote).
- **Sources:** lindgaard2006fiftyms (abstract)
- **Narrower true version (C):** Quick visual-appeal impressions form within about 50 ms and agree with slightly
  longer ones.
- **Skill:** `visual-identity`

## Design, colour and communication

### visual-identity-M01 · Colour-meaning charts ("blue = trust, red = hunger, green = health")
- **Popular:** Each colour carries a fixed meaning that reliably drives behaviour, so pick brand colours from a chart.
- **Evidence:** Associations exist and overlap across 30 nations including Iran (mean r = .88) but vary by nation and
  language; they are self-reported word links, not purchase effects. The main review calls the field nascent. The
  best-tested headline effect (red and attraction) is small at best and mostly fails preregistered replication. No
  opened source tests "red triggers hunger" in restaurants. That colour shifts brand-personality impressions is
  UNVERIFIED here (Labrecque and Milne 2012 not opened).
- **Sources:** jonauskaite2020colour, elliot2014colorpsych, lehmann2018redmeta, wagge2019redromance, peperkoorn2016red
- **Narrower true version (C; D for the advice):** Colours carry partly shared associations. A colour that fits
  category norms and differs from competitors serves recognition (D).
- **Skill:** `visual-identity`

### visual-identity-M02 · "Red is a conversion / urgency colour"
- **Popular:** Red buttons or red offers lift sales.
- **Evidence:** The red effects that could be checked are small, inflated or null in preregistered replications; no
  business field data. Contrast and prominence are different mechanisms, not tested here.
- **Sources:** lehmann2018redmeta, wagge2019redromance, pollet2018redobjects
- **Narrower true version (D):** A button that stands out against the page is easier to see. Only sites with enough
  traffic can A/B test it (research-and-measurement-F11); a small site should make the main button contrast and move on.
- **Skill:** `visual-identity`

### b2b-sales-M01 · "93% of communication is body language and tone" (Mehrabian 7-38-55)
- **Popular:** Only 7% of a message is words, 38% tone, 55% body language, so focus on non-verbal in sales meetings.
- **Evidence:** The figures come from two 1967 lab studies on inconsistent signals about liking and disliking (single
  spoken words; facial expression with tone). Mehrabian's own page says the equations do not apply unless a speaker is
  talking about feelings or attitudes. Lapakko calls the formula an urban legend based on two studies with serious
  methodological limitations.
- **Sources:** mehrabian1967wiener, mehrabian1967ferris (metadata via review), mehrabian2009ownsite (full),
  lapakko2007urbanlegend (abstract)
- **Narrower true version (C):** When words and tone or face conflict about feelings, listeners lean on tone and face.
  A narrow lab result, not a ratio for sales calls.
- **Skill:** `b2b-sales`

## Pricing and offers

### pricing-M01 · "The decoy effect always works"
- **Popular:** Add a worse "decoy" option and customers will pick the one you want.
- **Evidence:** Of 91 attempts only 11 produced reliable attraction effects, at chance levels with verbal or pictorial
  descriptions. A naturalistic test found zero. Frederick et al. argue it is limited to numeric displays.
- **Sources:** yang2014moreevidence, frederick2014limits, trendl2021zeroattraction
- **Narrower true version (B):** In choices described by numeric attributes, a clearly dominated option can shift
  share toward the option that dominates it; weak or absent for experienced, pictured or verbally described products.
  Other side: an unpublished dissertation meta-analysis gives an average 14.7% share gain (yang2013attractionmeta, C,
  not re-verified); a 2026 preprint meta-analysis finds an average effect that depends on format
  (cai2026contexteffects); one online diamond retailer shows a decoy effect in real sales (wu2020decoydiamond, C).
- **Skill:** `pricing`

### pricing-M02 · "Charm pricing (.99) always works"
- **Popular:** Ending prices in 9 always boosts sales.
- **Evidence:** A preregistered meta-analysis finds a small average purchase gain (g = 0.13, CI 0.01 to 0.25) with
  moderators; publication-bias corrections suggest smaller, at times non-significant, true effects. One field study
  finds the effect weaker with "Sale" cues. Left-digit effects need the left digit to change.
- **Sources:** troll2023justbelow, anderson2003nineendings, thomas2005leftdigit
- **Narrower true version (B; A):** Demand drops sharply when a price crosses a left-digit boundary (4.99 vs 5.00) in
  scanner data (B); the average effect across studies is small and positive (A).
- **Skill:** `pricing`

### bmo-M01 · "People only value what they pay for, so don't give things away"
- **Popular:** Free things are treated as worthless and wasted; charging makes people use them.
- **Evidence:** In two randomised field experiments the price paid did not raise use (no consistent sunk-cost
  effect). In the one that tested free distribution, free bed nets were used as much as paid ones (imprecise). Both
  concern cheap health products for low-income households.
- **Sources:** cohen2010free, ashraf2010higher
- **Grade note:** X for the sunk-cost mechanism ("paying makes people use it"); for business services the honest
  status is **untested**, not disproven.
- **Narrower true version (C, contested):** Price may screen for higher-need buyers, but the two studies disagree.
- **Skill:** `business-models-and-offers`

### bmo-M03 · "Always offer an unconditional guarantee"
- **Popular:** Unconditional guarantees lift sales and value.
- **Evidence:** An event study found merely offering a guarantee did not raise firm value; specific and
  automatically invoked ones did better. The counter-evidence is itself weak (one stock-market event study, C), and
  nothing shows unconditional guarantees hurt conversion.
- **Sources:** meyer2013guarantees, hogreve2008twenty
- **Narrower true version (C):** Guarantees reduce perceived risk, most for lesser-known providers
  (wirtz2000reputation).
- **Skill:** `business-models-and-offers`

### bmo-M04 · "A healthy business has LTV:CAC above 3 and payback under 12 months"
- **Popular:** A universal benchmark.
- **Evidence:** A practitioner guideline with no disclosed data; its author calls it a guideline. Not disproven,
  just untested and repeated as if established.
- **Sources:** skok2013saas (practitioner blog, D)
- **Narrower true version (D):** A rough sanity check for venture-funded SaaS.
- **Skill:** `business-models-and-offers`

## Brand and growth

### brand-growth-M01 · "Loyalty is the main growth lever"
- **Popular:** Keep existing customers happy and loyal; that is how brands grow.
- **Evidence:** Loyalty differences between brands are small and follow size (double jeopardy); growth headroom lies
  mostly in light and non-buyers.
- **Sources:** graham2017doublejeopardy, trinh2023buyergroups, habel2013doublejeopardy
- **Narrower true version (C):** Retention matters for margins in subscription and B2B contracts, but for a given
  brand loyalty is hard to raise far above what its size predicts. Some niche brands exceed their size's loyalty
  (brand-growth-F04, C).
- **Skill:** `brand-growth`

### brand-growth-M02 · "95% of buyers are out of market" as a measured law
- **Popular:** Research shows exactly 95% of B2B buyers are out of market.
- **Evidence:** A back-of-envelope result from an assumed average purchase cycle; the author says it is not precise.
- **Sources:** dawes2021955, linkedin2021955page
- **Narrower true version (D):** In long-cycle categories most buyers are not in the market in a given quarter;
  compute your own figure from your purchase cycle.
- **Skill:** `brand-growth`

### brand-growth-M03 · "Ehrenberg-Bass says loyalty does not exist"
- **Popular:** Sharp claims customers are not loyal at all.
- **Evidence:** The Institute's own pages say loyalty exists as a natural part of buying, spread across a repertoire
  of brands; the claim is about size, not existence (source is partisan).
- **Sources:** ehrenbass2answeringcritics, graham2017doublejeopardy
- **Narrower true version (B):** Customers are typically loyal to several brands at once, and brands' loyalty levels
  differ little.
- **Skill:** `brand-growth`

### brand-vs-activation-M03 · "60:40 is the right budget split for everyone"
- **Popular:** Spend 60% on brand, 40% on performance, in any business.
- **Evidence:** An aggregate peak in award-entry data; the authors say it varies by category, and the B2B version
  (46:54) rests on under 50 cases and is called a rough guide. Critics object to vague definitions and the dataset.
- **Sources:** binet2013longshortslides, binet2018b2bfiveprinciples, sharp2022mi3talk
- **Narrower true version (C):** Balanced investment with a substantial brand share is associated with better
  outcomes in IPA cases.
- **Skill:** `brand-growth`

## Loyalty and retention

### consumer-and-local-marketing-M01 · "Any loyalty card makes customers attached, and members' spending proves it"
- **Popular:** Launch a card or points scheme and customers become loyal; members spend more, so it works.
- **Evidence:** A 429-effect meta-analysis finds programmes raise loyalty on average, mainly behavioural loyalty;
  attitudinal loyalty is harder to shift; effects vary with design and industry. Heavy buyers claimed the most rewards
  but did not change behaviour in one dataset, so member vs non-member comparisons mix the programme effect with who
  joins. Panel evidence reportedly shows little change beyond normal patterns (sharp1997loyalty, UNVERIFIED).
- **Sources:** belli2022loyalty, dorotic2011loyalty, liu2007loyalty, sharp1997loyalty
- **Grade note:** "Loyalty programmes create loyalty" is supported on average for behavioural loyalty (A). The myth
  is the blanket and attitudinal version plus the member-comparison fallacy.
- **Narrower true version (A; C):** A well-designed programme can raise repeat purchase on average (A); gains may
  come mostly from lighter buyers (C).
- **Skill:** `retention-and-referral`, `consumer-and-local-marketing`

### retention-and-referral-M01 · "It costs 5x more to acquire a customer than to retain one"
- **Popular:** Acquisition costs five (sometimes 5 to 25) times more than retention.
- **Evidence:** A 2014 HBR piece gives "five to 25 times", "depending on which study you believe", and names no
  study. The usual root (Reichheld and Sasser 1990) is about defection and lifetime profit; the Bain summary opened
  says nothing on acquisition costs. At one German bank a referred customer cost about 20 EUR to acquire, with no
  retention-cost comparison.
- **Sources:** gallo2014value, bain2024reichheldsummary, reichheld1990zero, schmitt2011referral
- **Narrower true version (C):** Retaining profitable customers is often cheaper than replacing them in
  recurring-revenue services, but the ratio is firm-specific and unmeasured; holding unprofitable customers is not
  cheaper (retention-and-referral-F08, F12, C).
- **Skill:** `retention-and-referral`

### retention-and-referral-M02 · "A 5% increase in retention raises profits 25 to 95%"
- **Popular:** 5% more retention, 25-95% more profit.
- **Evidence:** Traces to Reichheld and Sasser (1990) and Bain's later writing. Bain's summary says "almost 100%".
  Industry-specific figures (about 85% at a bank branch system, etc.) were seen only in search summaries: UNVERIFIED.
  The range drifts between sources (25-85, 25-95, 60-80, almost 100): repeated, not measured. A critique reported by
  the B2B Institute calls it a spreadsheet thought experiment with made-up data (secondary, sponsor has a stake).
  Observed data differ: referred bank customers had an 18% lower churn hazard but only a 2.8-point survival gap at 33
  months; long-term customers are not necessarily profitable.
- **Sources:** reichheld1990zero, bain2024reichheldsummary, gallo2014value, lombardo2020loyaltylie, schmitt2011referral,
  reinartz2000longlife
- **Narrower true version (D):** With high margins and long relationships, small changes in churn change expected
  lifetime a lot (lifetime is roughly 1 divided by the churn rate). The profit effect depends on that firm's margin,
  growth and costs.
- **Skill:** `retention-and-referral`

### bmo-M02 · "Long-term customers are always the most profitable"
- **Popular:** Retention length reliably equals profit.
- **Evidence:** In one large noncontractual catalogue dataset, long-life customers were not necessarily profitable.
  X only as a universal rule; the counter-evidence is one retailer (C).
- **Sources:** reinartz2000longlife
- **Narrower true version (C):** Contractual relationships are generally expected to benefit from length; measure
  margin per customer.
- **Skill:** `business-models-and-offers`, `retention-and-referral`

## Local business and hospitality

### consumer-and-local-marketing-M02 · "Music tempo controls how fast diners eat"
- **Popular:** Play fast music to hurry diners and slow music to make them stay and spend.
- **Evidence:** Milliman 1986 is one restaurant study; numbers in popular retellings come from unverified secondary
  sources. A 2024 field experiment found tempo changed time spent (about 57 vs 80 minutes, fast vs slow) but not
  bills. Another restaurant study found musical preference explained dining time better than tempo, which had no
  significant effect. Atmospheric music effects are small to medium and heterogeneous (meta-analysis).
- **Sources:** milliman1986music, malcman2024music, caldwell2002music, roschk2017atmospheric
- **Narrower true version (C):** Tempo can shift length of stay, sometimes substantially (two of three single-venue
  studies); a spending effect is not established.
- **Skill:** `consumer-and-local-marketing`

## Measurement

### research-and-measurement-M01 · "NPS is the one number you need and it predicts growth"
- **Popular:** Likelihood to recommend is the best predictor of growth and the only customer metric needed.
- **Evidence:** An independent replication across 21 firms failed to confirm NPS's superiority; a 93-firm,
  18-industry comparison found top-2-box satisfaction predicted retention best, the best metric differs by industry,
  and combining metrics improved prediction. The original claim is a practitioner argument.
- **Sources:** keiningham2007longitudinal, dehaan2015feedback, reichheld2003onenumber, baehre2022nps
- **Narrower true version (C):** A brand-health NPS from a broad sample of potential customers predicted sales
  growth for seven US sportswear brands over five years. A usable trend line at most, not sufficient.
- **Skill:** `research-and-measurement`

## Naming

### naming-M01 · "A name must describe what you do"
- **Evidence:** Descriptive names are weakest legally (naming-F08, official fact); a suggestive name can hinder later
  repositioning (naming-F06, C); real-word names did recall better in one lab study (naming-F05, C).
- **Sources:** uspto2026strongmarks, keller1998suggestiveness, lerman2002recall
- **Narrower true version (C):** A name that hints at the benefit can ease initial positioning with new customers,
  at a cost in flexibility and legal protection.
- **Skill:** `naming`

### naming-M02 · "Short names are always better"
- **Evidence:** Thin basis; recognition rose with length for nonwords, attitude peaked around 3-4 phonemes
  (naming-F07, C).
- **Sources:** zee2026length
- **Narrower true version (C):** Easy to say, spell and type matters more than length.
- **Skill:** `naming`

### naming-M03 · "Sound symbolism lets you engineer feelings in names"
- **Evidence:** Effects halved in replication; 2 of 13 attributes reversed; the proposed moderator failed; no sales
  evidence (naming-F01, F02).
- **Sources:** motoki2022replication, yorkston2004sound
- **Narrower true version (B):** Name sounds modestly shift perceived attributes of invented names in side-by-side
  lab tasks.
- **Skill:** `naming`

### naming-M04 · "A coined name guarantees protection"
- **Evidence:** Distinctiveness makes a mark strong (naming-F08), but it does not remove conflicts with earlier marks;
  registers still need searching (naming-F09), and in first-to-file systems such as Iran an earlier, unpublished
  filing can win (naming-F10).
- **Sources:** uspto2026strongmarks, jetro2026iran
- **Narrower true version (D):** Coined and arbitrary names are the easiest to protect.
- **Skill:** `naming`

### naming-M05 · "If the domain is free, the name is free"
- **Evidence:** Domains and trademarks are separate systems; check trademark registers (naming-F09) and the local
  registry (naming-F10).
- **Sources:** wipo2026branddb, jetro2026iran, irnic2026rules
- **Narrower true version (D):** A free domain is a necessary convenience, not clearance.
- **Skill:** `naming`

### naming-M06 · "A rebrand boosts performance"
- **Evidence:** Mixed, listed firms only (naming-F14, C); the dot-com name effect was fashion and reversed after the
  crash (naming-F15, C).
- **Sources:** horsky1987namechange, kaul2024rebranding, cooper2001rose, cooper2005dotcomdeletion
- **Narrower true version (C):** A name change can signal real change, if real change follows.
- **Skill:** `naming`

## Ethics and dark patterns

### ethics-and-dark-patterns-M01 · "Dark patterns always increase revenue"
- **Popular:** Fake urgency, scarcity and hidden steps are free conversion wins.
- **Evidence:** They raised one-shot acceptance in a US experiment (11% to 26-42%), but aggressive versions caused
  anger and dropout, and no opened source measures long-run revenue, refunds or trust. US and EU regulators target
  them.
- **Sources:** luguri2021shining, ftc2022darkpatterns, eu2023sweepdarkpatterns
- **Narrower true version (C):** Dark patterns can raise short-run conversion in experimental settings.
- **Skill:** `ethics-and-dark-patterns`

### ethics-and-dark-patterns-M02 · "Fake countdown timers and fake scarcity are a technique, not a legal risk"
- **Popular:** Everyone does it, so it's fine.
- **Evidence:** The FTC report lists fake countdown timers as deceptive; the EU sweep checked and flagged them on 42
  sites; the EU Digital Fairness Act proposal would blacklist false availability claims. In the one experiment that
  tested it, a "must act now" message did not even raise purchases of a costly service.
- **Sources:** ftc2022darkpatterns, eu2023sweepdarkpatterns, eu2026dfa
- **Narrower true version (D):** A timer tied to a real, enforced deadline is a genuine deadline, not a dark pattern.
- **Skill:** `ethics-and-dark-patterns`

## Iran market

### market-iran-M01 · "Instagram is blocked, so Iranian businesses don't use it"
- **Evidence:** Blocked since September 2022, yet 2024 ISPA polls show 56% (general population) and 85.7% (students)
  use it, and AP profiles Instagram shops. Blocked means VPN-dependent, not absent; the 2026 shutdowns did stop it for
  months.
- **Sources:** iranintl2024ispapoll, ap2026shutdownbusiness, freedomhouse2023iran
- **Narrower true version (C):** Instagram selling is fragile and VPN-dependent.
- **Where:** `context/markets/iran.md` (Channels)

### market-iran-M02 · "Iran's inflation is one figure"
- **Evidence:** SCI year-on-year and 12-month-average figures differed by 27 points in June 2026 (88.6 vs 62.0) and
  12 points in October 2026 (88.7 vs 76.8); SCI and CBI differed by 5.5 points year on year in June; rural ran 21
  points above urban in October 2026; deciles differ by 11 points.
- **Sources:** sci2026cpimehr1405, sci2026cpitimeseries, euronews2026iraninflationjune
- **Narrower true version (B for SCI figures):** Always state the definition, month and source.
- **Where:** `context/markets/iran.md` (Macroeconomy)
