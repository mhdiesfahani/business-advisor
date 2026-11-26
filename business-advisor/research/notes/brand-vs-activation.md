# Brand vs activation and advertising effectiveness: research notes
_Agent: domain 2. Compiled 2026-11-26. Verified by V4 2026-11-26. Sources: 17. Findings: A 2, B 3, C 10, D 0, X 3 (myths)._

## Scope and what's thin
Covered: advertising elasticities (meta-analysis plus a large CPG study), long-term effects, the 60:40 and B2B 46:54 splits and how they were derived, emotional vs rational, ESOV, creative quality, repetition ("rule of 7"), wear-out, critiques of Binet and Field.
- The "brand vs activation" numbers all come from award-entry databanks (IPA, WARC/Lions). They are correlational, self-reported, UK-skewed and large-brand-skewed. The authors say so themselves.
- Causal evidence (split-cable experiments, Shapiro et al.) is CPG/TV and says advertising effects are usually small. These two literatures are rarely reconciled.
- Nearly nothing here is about small, local, Iranian or non-Western firms. I found no study of 60:40-type splits for small budgets.
- Not accessed or not opened: the 2013 book itself (I read the authors' IPA slide deck), Hu/Lodish/Krieger 2007 (JAR 47(3), 341-353; metadata confirmed by V4, content not opened), Lodish et al. 1995 JMR full paper (V4 read the abstract and added it to F07), Krugman 1972, Jones 1990 full text (V4 read only the HBR product description), Lewis & Rao 2015 and Blake et al. 2015 (abstracts not reachable). The brief's "Pergelova/Heath on emotional ads" could not be matched to any paper; I used Hornik et al. 2017 instead. Web search budget ran out mid-task.
- Correction to a common conflation: the 46:54 figure comes from Binet & Field's 5 Principles report (IPA Databank), not from the Hurman/WARC/Lions "B2B Effectiveness Code" (435 cases), which only quotes it.
- Verifier (V8a, cross-domain): source id `binet2014biasresponse` renamed `binet2018biasresponse` (the blog is dated 8 June 2018). [binet2013longshortslides] and [sharp2022mi3talk] are now also the ids brand-growth F13 uses for the same sources (it previously used `binet2013longshort`, a 2023 IPA blog, and `sharp2022mi3binet`). Cross-domain conflicts with brand-growth, b2b-sales and market-iran are mapped in `research/contradictions-a.md`.
- Verifier (V4): could not reopen the Hornik et al. 2017 and Schmidt & Eisend 2015 abstracts (publisher blocked; web search budget exhausted), so their specific claims are marked UNVERIFIED. V4 added the advertising-carryover (adstock) literature as F15 and an independent mere-exposure meta-analysis to F13.

## Findings

### brand-vs-activation-F01: Average advertising elasticity is small, shrinking, and higher early in a product's life
- **Claim:** Across published brand-advertising elasticities, the average short-term elasticity is about 0.12 and the average long-term about 0.24. Elasticity has declined over time, is higher for durables than non-durables, higher in a product's early life-cycle stage than in maturity, and higher when advertising is measured in GRPs than in money spent.
- **Grade:** A
- **Sources:** [sethuraman2011advertising] (abstract)
- **Effect size:** 0.12 short-term (751 estimates), 0.24 long-term (402 estimates), 56 studies, 1960-2008. Earlier meta-analysis implied 0.22 and about 0.41.
- **Boundary conditions:** Direct-to-consumer brand advertising, mostly large Western brands; archival, published estimates only (publication bias possible, see F02); B2C.
- **Axes:** B2C vs B2B: B2C only · products vs services: durables > nondurables; services not reported in abstract · small/local vs large: not covered (brand-level data) · new vs established: higher in early life-cycle (direction supported)
- **Caveats / contrary evidence:** F02 finds far smaller long-run elasticities in a single-source dataset and argues published estimates inflate the mean.
- **Practical implication:** An elasticity of ~0.1-0.2 means a 10% budget increase moves sales roughly 1-2% at best; do not promise large lifts, especially for mature products.
- **Verifier:** Abstract reopened via CrossRef; all numbers confirmed (also higher for yearly than quarterly data). Grade A kept for "published estimates average small"; it is not evidence that any given campaign pays. (V-V4)

### brand-vs-activation-F02: In a large single-source CPG dataset, TV advertising mostly does not pay at the margin
- **Claim:** For 288 US consumer packaged goods brands, estimated long-run (advertising-stock) elasticities were tiny and two thirds were not distinguishable from zero. Marginal ROI was negative for over 80% of brands, and the overall ROI of the observed schedule was positive for only about one third.
- **Grade:** B
- **Sources:** [shapiro2021tvadvertising] (full)
- **Effect size:** Mean 0.023, median 0.014 (long-run stock elasticity). Median weekly ROI -88% at a 30% margin; 12% of brands positive.
- **Boundary conditions:** 288 CPG brands, US, TV advertising 2010-2014 (Nielsen Ad Intel), Nielsen RMS store data and Homescan; TV only; identification from the institutional features of ad buying, with a DMA-border strategy as a robustness check; big national brands. Published as Econometrica 89(4), 1855-1879 (2021).
- **Axes:** B2C vs B2B: B2C · products vs services: CPG only · small/local vs large: large national brands only; says nothing about local advertisers · new vs established: mostly established brands
- **Caveats / contrary evidence:** Differs from F01 by roughly 10x. Authors blame publication selection in meta-analyses; they also note low power in older split-cable tests (about 3,000 households per BehaviorScan test). TV ROI says nothing about brand effects over decades or about other media.
- **Practical implication:** For established brands, extra ad spend is often unprofitable at the margin; test and measure before scaling, and treat "advertising always pays" as unproven.
- **Verifier:** Reopened the working paper: mean 0.0233, median 0.0140, two thirds insignificant, marginal ROI negative for >80%, median weekly ROI -88.15% at a 30% margin, 12% positive; overall schedule ROI positive for 34%. Venue confirmed via CrossRef (doi 10.3982/ECTA17674). Corrected the identification description. Note the authors say 58% of brands have uncertain-sign overall ROI. (V-V4)

### brand-vs-activation-F03: When a TV weight increase worked in year 1, the sales effect in the next two years was about as big again; when it did not, nothing followed
- **Claim:** In 55 split-cable tests, a one-year heavier TV weight with a significant year-1 effect produced follow-on sales roughly double the year-1 impact over the next two years (mainly through buying rate); tests with no year-1 effect showed none later.
- **Grade:** C
- **Sources:** [lodish1995longterm] (abstract)
- **Effect size:** About 2x year-1 impact over the following two years (abstract wording).
- **Boundary conditions:** 55 tests, established CPG, US BehaviorScan test markets, 1980s; large brands; field experiment.
- **Axes:** B2C vs B2B: B2C · products vs services: CPG · small/local vs large: large · new vs established: established only
- **Caveats / contrary evidence:** Shapiro et al. call these old tests low-powered [shapiro2021tvadvertising]. The same group reported a mean elasticity of 0.05 for established products in the 1995 JMR paper (as cited by Shapiro, not opened by me).
- **Practical implication:** Carryover is real but conditional: ads that fail short-term rarely rescue themselves later, so "it will pay off in the long run" is not a safe default. For typical decay rates see F15.
- **Verifier:** Abstract reopened via CrossRef; "approximately double" over the following two years and "no impact" when year 1 failed confirmed. (V-V4)

### brand-vs-activation-F04: In IPA award data, brand-building campaigns show bigger long-term effects, activation bigger short-term ones
- **Claim:** In the authors' analysis, activation (rational, tightly targeted) gives strong short-term sales that decay quickly; emotional brand-building gives smaller immediate effects that last and accumulate, and is associated with more very large profit effects over 3+ years and with reduced price sensitivity.
- **Grade:** C
- **Sources:** [binet2013longshortslides] (full), [binet2018b2bfiveprinciples] (full)
- **Effect size:** Chart-based, mostly counts of campaigns reporting "very large" effects; exact values not readable in the text I extracted. Direction only; size not seen.
- **Boundary conditions:** IPA Databank: 996 campaigns, 700 brands, 83 categories (1980-2010 slides); award entries, mainly UK, bigger budgets; correlational; effects self-reported by case authors.
- **Axes:** B2C vs B2B: same pattern reported for B2B (<50 cases) · products vs services: financial services needs more brand than others · small/local vs large: large-brand skew · new vs established: not tested in what I read
- **Caveats / contrary evidence:** Selection and reverse causality (well-funded brands do both). See Open disagreements.
- **Practical implication:** Use as a hypothesis: demand creation and demand capture work on different timescales; do not read it as a measured causal effect.

### brand-vs-activation-F05: The 60:40 split is the spend share at which the most campaigns reported very large effects, with big variation by category
- **Claim:** The 60:40 rule is read off a chart of "number of very large effects" against activation share of budget, peaking near 40% activation (about 60% brand) in B2C IPA cases. The authors present it as an average that varies by sector and context. Integrating brand and activation channels gave higher ESOV efficiency (0.6) than brand-only (0.3).
- **Grade:** C
- **Sources:** [binet2013longshortslides] (full), [binet2018b2bfiveprinciples] (full), [lee2018effectivenessincontext] (full)
- **Effect size:** Optimum about 40% activation (stated in text in the B2B report: "around 60%" brand in B2C). Sector optima shown in chart only; "financial services nearer 80:20" came from a secondary search snippet, UNVERIFIED. The earlier "integrated 0.6 vs brand-only 0.3 ESOV efficiency" could not be matched to a labelled chart in the slide text and is removed (UNVERIFIED).
- **Boundary conditions:** IPA Databank (above). "Brand" and "activation" are defined by channel type and campaign intent in the databank, not by outcome. Optimum is an aggregate peak, not a controlled test.
- **Axes:** B2C vs B2B: see F06 · products vs services: varies by sector · small/local vs large: no evidence · new vs established: B&F claim variation by brand size and maturity (Lee review) but no numbers seen
- **Caveats / contrary evidence:** Sharp calls it vague and based on the wrong dataset [sharp2022mi3talk]. The authors say it should not be followed precisely [binet2018b2bfiveprinciples].
- **Practical implication:** Say "most budget to broad, long-term reach and a sizeable minority to conversion" and never quote 60:40 as a law or as validated for small firms.
- **Verifier:** Reopened slides (996 campaigns, 700 brands, 83 categories confirmed) and the B2B report; removed the 0.6 vs 0.3 figure; Sharp critique confirmed (Mi3 report, 23 Aug 2022). (V-V4)

### brand-vs-activation-F06: The B2B 46:54 figure rests on fewer than 50 award cases and the authors call it a rough guide
- **Claim:** Efficiency appeared highest at about 46% brand and 54% activation in B2B IPA cases (1998-2018). The same report's Principle 2 headline reads "50/50", and its text says the ratio should not be followed precisely.
- **Grade:** C
- **Sources:** [binet2018b2bfiveprinciples] (full)
- **Effect size:** 46:54 point estimate; no interval reported.
- **Boundary conditions:** Under 50 B2B cases, award-entered, UK-skewed (nearly a third elsewhere), relatively big budgets; cases span enterprise to SME, with authors suspecting SME skew.
- **Axes:** B2C vs B2B: this is the B2B figure · products vs services: not separated · small/local vs large: relatively big budgets · new vs established: not covered
- **Caveats / contrary evidence:** The WARC/Lions B2B Effectiveness Code (435 cases, 2010-2021) does not estimate its own split; it simply quotes Binet & Field's 46:54, and finds B2B skews short-term, rational and narrow [hurman2021b2beffectivenesscode].
- **Practical implication:** For B2B, "roughly balanced, with more brand than most B2B firms do" is defensible; "46:54" is false precision.
- **Verifier:** Confirmed in the report text: "less than 50 cases", 1998-2018 B2B cases, headline "50/50 split", "should not be followed too precisely"; confirmed Hurman quotes rather than derives the split. (V-V4)

### brand-vs-activation-F07: Share of voice above share of market goes with share growth in IPA data; B2B looked similar
- **Claim:** In IPA data, brands whose share of voice exceeds share of market tend to gain share. Authors report about 0.6 points of share per year per 10 points of extra share of voice in B2C and 0.7 in B2B.
- **Grade:** C
- **Sources:** [binet2018b2bfiveprinciples] (full), [jones1990adspending] (abstract, origin of the SOV-SOM link), [lodish1995howtv] (abstract) (added by verifier, contrary)
- **Effect size:** +0.6 (B2C) and +0.7 (B2B) share points per year per 10 points ESOV.
- **Boundary conditions:** IPA Databank 1998-2008 cases for the sector chart; B2B n<50; correlational (the authors' text uses "causes"; I treat it as association). Jones 1990 full text not read.
- **Axes:** B2C vs B2B: reported near-identical (tentative) · products vs services: sector variation shown in chart, size not seen · small/local vs large: budgets scale with market size; applicability to local niches untested · new vs established: not covered
- **Caveats / contrary evidence:** Share of voice is spend-based; creative quality and media efficiency vary (F09). Shapiro et al. find marginal ad spend rarely pays in CPG [shapiro2021tvadvertising], which does not fit a simple "spend more, gain share" reading. In 389 randomised split-cable TV tests, increasing ad budgets relative to competitors did not increase sales in general; changes in brand, copy and media strategy did better, and standard recall/persuasion copy tests did not predict sales well [lodish1995howtv].
- **Practical implication:** Share of voice relative to share of market is a sensible sanity check for budget, not a proven lever; it matters most where you are small and competitors are loud.
- **Verifier:** 0.6/0.7 confirmed in report text (IPA 1998-2008 cases). Added the Lodish et al. 1995 JMR experimental result, which cuts against reading ESOV causally. (V-V4)

### brand-vs-activation-F08: Emotional appeals tend to beat rational and fear appeals in a comparative meta-analysis
- **Claim:** Pooling prior studies on a common metric, emotional appeals (led by sex and humour) appeared more effective than fear and rational appeals. Media type and publication year were the main moderators; emotional appeals did better on television and in more recent studies.
- **Grade:** B
- **Sources:** [hornik2017appeals] (abstract; UNVERIFIED by V4)
- **Effect size:** Direction only; size not seen.
- **Boundary conditions:** Number of studies not seen; mostly consumer ad-testing (lab and field mix); outcome measures vary.
- **Axes:** B2C vs B2B: consumer samples · products vs services: not seen · small/local vs large: not covered · new vs established: not covered
- **Caveats / contrary evidence:** Authors call for more research. Effect on sales (as opposed to attitudes and persuasion measures) not shown in the abstract.
- **Practical implication:** Do not default to feature lists; a human, emotional execution is the better bet for broad audiences, but test it.
- **Verifier:** Metadata confirmed (JAR 57(3), 305-318) but the abstract could not be reopened, and the note shows no number of studies, effect size or heterogeneity; outcomes are persuasion measures, not sales. Downgraded A to B until someone reopens it. (V-V4)

### brand-vs-activation-F09: Rational messages work for people already buying; emotion works for brand-building (IPA pattern), including in B2B
- **Claim:** In IPA cases, rational campaigns produce strong direct effects that decay, emotional ones produce brand effects. In B2B, case authors rated emotion as only slightly less important than in B2C, so "B2B buyers are rational" is not supported by this data.
- **Grade:** C
- **Sources:** [binet2013longshortslides] (full), [binet2018b2bfiveprinciples] (full)
- **Effect size:** Chart values not extracted; direction only. Emotion vs rational importance coded by case authors (B2C vs B2B differ by only a few points in Fig 9).
- **Boundary conditions:** Award entries; "emotional" and "rational" are the case authors' labels (subjective); B2B n<50.
- **Axes:** B2C vs B2B: similar pattern, small n · products vs services: not separated · small/local vs large: authors suspect SME buyers rely on heuristics (untested) · new vs established: not covered
- **Caveats / contrary evidence:** Hornik et al.'s meta-analysis agrees in direction [hornik2017appeals]; neither dataset isolates causal effects.
- **Practical implication:** Match message to buyer state: product and price facts and offers for people shopping now; memorable, feeling-led work for everyone else.

### brand-vs-activation-F10: Creatively awarded campaigns look more efficient, but the measure is circular
- **Claim:** In the IPA data, creatively awarded campaigns showed higher ESOV efficiency and greater price-sensitivity reduction than others.
- **Grade:** C
- **Sources:** [binet2013longshortslides] (full)
- **Effect size:** Chart only; direction only.
- **Boundary conditions:** "Creative quality" is defined by creative award wins; the dataset is itself award entries; UK, large brands.
- **Axes:** B2C vs B2B: B2B Code claims higher "creative commitment" (spend, duration, channels) go with higher effectiveness, 435 cases, award-based [hurman2021b2beffectivenesscode] · products vs services: not separated · small/local vs large: untested · new vs established: untested
- **Caveats / contrary evidence:** Creative awards are judged partly on results and by the same industry; no independent creative-quality measure was used.
- **Practical implication:** Invest in distinctive, well-made creative before extra media weight; but an "award" is not a proxy you can buy.

### brand-vs-activation-F11: B2B advertising skews short-term, rational and narrow; longer, bigger, multi-channel B2B campaigns report more effectiveness
- **Claim:** In 435 B2B award cases (2010-2021), campaigns with higher spend, longer duration and more channels were more effective, and B2B spend, duration and channels were falling.
- **Grade:** C
- **Sources:** [hurman2021b2beffectivenesscode] (full)
- **Effect size:** Not extracted; direction only.
- **Boundary conditions:** WARC and Lions award databases; funded by LinkedIn's B2B Institute, which sells B2B advertising. Larger-budget campaigns plausibly also had better strategies.
- **Axes:** B2C vs B2B: replicates a B2C pattern · products vs services: not seen · small/local vs large: award winners only · new vs established: not covered
- **Caveats / contrary evidence:** Funder interest and award selection.
- **Practical implication:** Treat as a directional hint for B2B, not as grounds to cut lead generation.

### brand-vs-activation-F12: The effectiveness databases say little about small advertisers
- **Claim:** The B2B IPA cases come from award entries, skew UK and big-budget, and are fewer than 50; the main databank is acknowledged by its author to be a biased sample that can only compare good, better and best. Elasticity and ROI evidence (F01-F03) is also brand-level, large and CPG.
- **Grade:** C
- **Sources:** [binet2018b2bfiveprinciples] (full), [binet2018biasresponse] (full), [sethuraman2011advertising] (abstract), [shapiro2021tvadvertising] (full)
- **Effect size:** not applicable.
- **Boundary conditions:** as stated by the authors themselves.
- **Axes:** B2C vs B2B: B2B n<50 · products vs services: little · small/local vs large: essentially no direct evidence · new vs established: Sethuraman finds higher elasticity early in the life cycle (direction), but from large brands
- **Caveats / contrary evidence:** The authors claim modest bias after comparing winners with non-winners and with other research [binet2018b2bfiveprinciples]; not independently checked.
- **Practical implication:** For a café, print farm or local trader, these numbers are borrowed from other contexts: use them to frame choices, then run small tests with your own tracking.

### brand-vs-activation-F13: More exposures help up to roughly ten for attitude in experiments; there is no magic number
- **Claim:** In an experimental-studies meta-analysis, attitude toward the brand peaked at around ten exposures and recall kept rising without plateau through at least eight. Low involvement and spaced exposures boosted the effect on attitude; the effect fades over time.
- **Grade:** A (for "returns diminish and can turn down; no fixed number"); the "about ten exposures" detail is UNVERIFIED
- **Sources:** [schmidt2015repetition] (abstract; UNVERIFIED by V4), [montoya2017mereexposure] (abstract) (added by verifier)
- **Effect size:** Schmidt & Eisend as reported by the original researcher: about 10 exposures (attitude peak); recall rising to at least 8 (V4 could not reopen). Montoya et al.: 268 curve estimates from 81 articles; liking follows an inverted U (positive linear, negative quadratic term) with repeated exposure.
- **Boundary conditions:** Experimental studies, consumer samples, mostly lab; real-world exposures are noisier.
- **Axes:** B2C vs B2B: B2C lab · products vs services: not seen · small/local vs large: not covered · new vs established: not covered
- **Caveats / contrary evidence:** Lab frequency is not field frequency; the authors read their results as favouring "repetitionists" over "minimalists".
- **Practical implication:** Do not stop at three or seven; frequency needs depend on involvement and spacing.
- **Verifier:** Schmidt & Eisend metadata confirmed (J Advertising 44(4), 415-428) but its abstract could not be reopened. Added Montoya et al. 2017 (Psych Bulletin) as independent meta-analytic support for diminishing-then-declining returns to repetition on liking; it is about stimuli in general, not ads. (V-V4)

### brand-vs-activation-F14: Annoyance from heavy repetition fades faster than brand memory
- **Claim:** In one field study and two online experiments, brands advertised more often caused more annoyance at the time, but were preferred weeks later, provided the category was relevant at that later time.
- **Grade:** C
- **Sources:** [kronrod2019wearout] (abstract)
- **Effect size:** Not seen. (The earlier field-study counts and chi-square were not in the abstract the researcher recorded and are removed as UNVERIFIED.)
- **Boundary conditions:** US, small and student/online samples, short intervals (weeks); one product set.
- **Axes:** B2C vs B2B: B2C · products vs services: category relevance matters (e.g. weddings, vacations) · small/local vs large: not covered · new vs established: not covered
- **Caveats / contrary evidence:** Single paper. Contrasts with the traditional wear-out view of Calder and Sternthal-type studies, which focus on immediate effects.
- **Practical implication:** Do not cut a campaign the moment people say it is annoying; check preference later. Wear-out is a creative-rotation question, not a rule.
- **Verifier:** Abstract reopened (Semantic Scholar): one field study plus a longitudinal online experiment and a third experiment; reversal only if the category is relevant later. Removed unverified numbers. (V-V4)

### brand-vs-activation-F15: Most measured advertising carryover is short: months, not years (added by verifier)
- **Claim:** Reviews of econometric sales-response studies conclude that the cumulative effect of advertising on sales lasts months rather than years; after correcting for data-aggregation bias, the typical 90% duration interval is about six to nine months. Split-cable experiments show longer carryover (about two more years) only where the advertising worked in year one (F03).
- **Grade:** B
- **Sources:** [clarke1976duration] (abstract), [leone1995carryover] (abstract), [lodish1995longterm] (abstract)
- **Effect size:** Duration interval typically 6-9 months (Leone, after aggregation-bias adjustment). Clarke: data interval strongly drives implied duration; months not years.
- **Boundary conditions:** Mostly US packaged goods, aggregated time-series data, studies before 1995; brand-level.
- **Axes:** B2C vs B2B: B2C · products vs services: mostly FMCG · small/local vs large: large brands · new vs established: established brands
- **Caveats / contrary evidence:** Binet & Field's IPA data report brand effects building over three or more years [binet2013longshortslides], and Lodish et al. find two-year carryover for successful tests [lodish1995longterm]. Econometric adstock models may miss slow brand-equity effects; experiments and award cases may overstate them. Not reconciled.
- **Practical implication:** Plan as if a burst's sales effect mostly fades within a year; claims of multi-year payback need evidence from the brand's own data.
- **Verifier:** Added because the domain had no adstock/decay evidence; both abstracts read via CrossRef. (V-V4)

## Frameworks (grade D)
- **Binet & Field 60:40 and "long and short" model** (The Long and the Short of It, IPA 2013; [binet2013longshortslides]). Brand building for long-term growth, activation for immediate response, both needed. Supported directionally by award-data patterns, contradicted in strength by Shapiro et al.'s modest TV effects [shapiro2021tvadvertising]. Useful as a way to avoid spending 100% on bottom-funnel.
- **Extra share of voice (ESOV)** (Jones 1990 [jones1990adspending]; popularised by Binet & Field). Useful as a budget-setting sanity check.
- **Creative Effectiveness Ladder / Creative Commitment** (Hurman 2020-21 [hurman2021b2beffectivenesscode]). A classification of award-case effects; consultancy tool, not tested.

## Differences by business type
- **B2C vs B2B:** B2B IPA data (n<50) reportedly resembles B2C: similar ESOV slope (0.7 vs 0.6), a somewhat more activation-heavy optimum (46:54), emotion only slightly less important [binet2018b2bfiveprinciples]. The 435-case WARC set says B2B practice leans on rational, short, narrow work [hurman2021b2beffectivenesscode]. All award-based and funder-linked.
- **Products vs services:** Elasticity is higher for durables than non-durables [sethuraman2011advertising]; sector optima vary in IPA charts. Services evidence is thin here.
- **Local and small vs large:** Essentially no direct evidence. Everything is large-brand, big-budget, UK or US CPG. Mention this every time.
- **New vs established:** Elasticity is higher early in the life cycle [sethuraman2011advertising]; Shapiro's marginal-ROI result is for established brands [shapiro2021tvadvertising]. Little else.

## Open disagreements
- **How big advertising effects are:** meta-analytic mean 0.12 short / 0.24 long [sethuraman2011advertising] vs 0.023 long-run in a single-source CPG study with most estimates insignificant [shapiro2021tvadvertising]. Possible reasons: publication selection (Shapiro's claim), different identification, product mix.
- **Is the IPA data trustworthy enough for a ratio?** Sharp: wrong dataset, vague terms [sharp2022mi3talk]. Binet: biased sample but includes non-winners, tests several effect types, looks for corroboration, and cannot speak to bad advertising [binet2018biasresponse]. Lee: the aim is best practice, not typical practice [lee2018effectivenessincontext]. Trade-press commentary also reported that both camps agree on reaching all buyers; I did not open those pieces.
- **How long advertising effects last:** months (6-9 month duration interval) in econometric reviews [clarke1976duration], [leone1995carryover] vs multi-year build in IPA award data [binet2013longshortslides] and two-year carryover after successful split-cable tests [lodish1995longterm].
- **Wear-out:** conventional view that repetition annoys vs evidence that annoyance decays [kronrod2019wearout] and that repetition fades but helps up to about ten exposures [schmidt2015repetition].

## Myths (grade X)
### brand-vs-activation-M01: The "rule of 7"
- **Popular version:** A prospect must see or hear your message 7 times before buying.
- **What the evidence says:** I found no primary study that sets 7 as a threshold. The nearest primary source is the Krugman 1972 "three exposures" idea, described in secondary sources as three psychological exposures, not media impressions (secondary only, not opened; UNVERIFIED). Meta-analyses find no fixed number: liking follows an inverted U with repetition [montoya2017mereexposure]; the advertising meta-analysis reportedly puts the attitude peak near ten exposures with moderators (detail UNVERIFIED by V4) [schmidt2015repetition].
- **Grade:** X
- **Sources:** [schmidt2015repetition], [montoya2017mereexposure]
- **Narrower true version:** Repetition raises liking with diminishing and eventually negative returns; the turning point depends on conditions (A).

### brand-vs-activation-M02: "People buy on emotion and justify with logic" (blanket)
- **Popular version:** All purchases, including B2B, are emotional first; rational content is decoration.
- **What the evidence says:** Emotional appeals outperformed rational and fear appeals in a meta-analysis, but with moderators (media, year) [hornik2017appeals]. In IPA data rational messages drive short-term activation effects, emotion drives brand effects [binet2013longshortslides]. Neuroscience claim (Damasio) is covered by the copywriting agent.
- **Grade:** X
- **Sources:** [hornik2017appeals], [binet2013longshortslides], [binet2018b2bfiveprinciples]
- **Narrower true version:** Emotional creative tends to build brands better; rational information converts buyers already in market (C).

### brand-vs-activation-M03: "60:40 is the right budget split for everyone"
- **Popular version:** Spend 60% on brand, 40% on performance, in any business.
- **What the evidence says:** It is an aggregate peak in award data; the authors say it varies by category and the B2B version is 46:54 from under 50 cases and called a rough guide [binet2018b2bfiveprinciples]. Critics object to vague definitions and dataset [sharp2022mi3talk].
- **Grade:** X
- **Sources:** [binet2013longshortslides], [binet2018b2bfiveprinciples], [sharp2022mi3talk]
- **Narrower true version:** Balanced investment with substantial brand share is associated with better outcomes in IPA cases (C).
