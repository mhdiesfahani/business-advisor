# Customer research, validation and measurement: research notes
_Agent: domain 13. Compiled 2026-11-26. Verified by V3 2026-11-26. Sources: 27. Findings: A 2, B 6, C 7, D 3, X 0 (1 myth, see Myths)._

## Scope and what's thin
Covered: interviewing and survey-answer quality, intention vs behaviour, willingness-to-pay (WTP) measurement, cheap validation experiments, A/B testing with small samples, advertising incrementality, leading indicators, NPS (both sides).
Thin: (1) almost all experimental evidence comes from large US/EU online firms (eBay, Facebook, Microsoft, big retailers); evidence for a café, a 3D print farm or a currency-exchange firm is essentially absent. (2) Nothing here is Iran-specific. (3) Smoke tests, pre-sales and concierge MVPs have practitioner frameworks but very little direct empirical testing. (4) Several papers were opened at abstract level only; full text of most paywalled articles was not accessible, so effect sizes are given only where seen. (5) Search-tool summaries were used to read abstracts when publisher pages blocked fetches; these are marked `abstract` in the sources file.
- **Verifier (V3, 2026-11-26):** every A/B source re-opened at abstract level or better through CrossRef, Europe PMC, Semantic Scholar, OpenAlex, arXiv, NBER or author PDFs; all metadata and quoted numbers held. Only Morwitz et al. 2007 could not be opened beyond metadata. Three sources added (Rhodes & Dickau 2012, Penn & Hu 2018, Camuffo et al. 2024).

## Findings

### research-and-measurement-F01: The Mom Test rules for customer interviews
- **Claim:** The Mom Test tells founders to talk about the customer's life and specific past behaviour, not pitch the idea, and to treat compliments and future promises as weak signals. It is a framework, not a tested method.
- **Grade:** D
- **Sources:** [fitzpatrick2013momtest] (abstract: read through secondary summaries and a partial excerpt, not the full book)
- **Effect size:** not reported (no empirical test seen)
- **Boundary conditions:** practitioner experience, mostly startups and B2B/software; no sample.
- **Axes:** B2C vs B2B: written mainly for early-stage startups, works most naturally with identifiable B2B buyers; for B2C, finding past behaviour is easy but mass-market recall is noisy · products vs services: not tested · small/local vs large: usable by any small firm at zero cost · new vs established: aimed at new ventures
- **Caveats / contrary evidence:** Its logic (past specific behaviour is more reliable than opinion) is consistent with the survey-methodology findings in F02, F03 and F04, but the book itself was not validated against outcomes.
- **Practical implication:** Interview about the last time the problem happened, what they did and what it cost; count commitments (time, money, an introduction), not compliments.

### research-and-measurement-F02: Question wording, format and context shape survey and interview answers
- **Claim:** Self-reports are strongly influenced by wording, response format and context, not only by what the person thinks. Leading or loaded questions therefore produce biased data.
- **Grade:** B
- **Sources:** [schwarz1999selfreports] (abstract, via repository records), [krosnick1999survey] (abstract)
- **Effect size:** direction only; size not seen
- **Boundary conditions:** reviews of mostly lab and survey studies, largely Western, general population; not business-specific.
- **Axes:** B2C vs B2B: most evidence general population · products vs services: n/a · small/local vs large: applies to anyone writing questions · new vs established: n/a
- **Caveats / contrary evidence:** Krosnick's abstract mentions satisficing theory; I did not see acquiescence (agree/disagree bias) in what I opened, so it is not stated as a finding here. UNVERIFIED in this note: any specific acquiescence rate. Krosnick's abstract also notes that some error once blamed on social-desirability bias now appears due to other factors.
- **Verifier:** Both abstracts re-opened (Europe PMC for Krosnick; university repository records for Schwarz): wording, format and context effects confirmed; acquiescence still not stated. Grade B kept (two major narrative reviews). (V-V3)
- **Practical implication:** Use neutral wording, ask open before closed questions, avoid agree/disagree batteries, pilot the questionnaire.

### research-and-measurement-F03: Misreporting on sensitive topics is common and situational
- **Claim:** People often misreport on sensitive topics, and this depends largely on the situation (who is asking, how, privacy), not a fixed trait.
- **Grade:** B
- **Sources:** [tourangeau2007sensitive] (abstract)
- **Effect size:** direction only; size not seen (a "30-70% underreport" figure circulates in secondary sources: UNVERIFIED)
- **Boundary conditions:** review of survey-methodology literature; topics such as drug use, income, voting.
- **Axes:** B2C vs B2B: relevant to price, income, competitor-use questions in both · products vs services: n/a · small/local vs large: face-to-face interviews by the owner raise politeness bias (inference, not tested here) · new vs established: n/a
- **Caveats / contrary evidence:** Review included limited data on mode effects.
- **Verifier:** Abstract re-opened (Europe PMC): misreporting "quite common", "largely situational", motivated editing to avoid embarrassment. Confirmed. (V-V3)
- **Practical implication:** For price, income, or "would you switch from a competitor" questions, assume overstatement of politeness and favourable answers; prefer anonymous or behavioural measures.

### research-and-measurement-F04: Intentions only partly translate into behaviour
- **Claim:** Raising people's intentions changes behaviour much less than it changes intentions. In experiments, a medium-to-large intention change (d = 0.66) produced a small-to-medium behaviour change (d = 0.36).
- **Grade:** A
- **Sources:** [webb2006intention] (abstract), [sheeran2002intention] (abstract; meta-analysis of meta-analyses, specific variance figure not confirmed), [rhodes2012intention] (abstract; added by verifier)
- **Effect size:** d = 0.66 (intention) vs d = 0.36 (behaviour), Webb & Sheeran 2006.
- **Boundary conditions:** mostly health and social-psychology behaviours, not purchases; lab and field; mostly Western.
- **Axes:** B2C vs B2B: evidence is B2C/individual behaviour; B2B committee purchases not covered · products vs services: not split · small/local vs large: n/a · new vs established: n/a
- **Caveats / contrary evidence:** Health-behaviour heavy; purchase contexts may differ (see F05). A later meta-analysis restricted to physical activity (11 experiments) found an even larger gap: intention d = 0.45, behaviour d = 0.15 [rhodes2012intention].
- **Verifier:** Webb & Sheeran abstract re-opened (Europe PMC): 47 tests, d = 0.66 vs 0.36 confirmed. Added Rhodes & Dickau 2012 as a later, more pessimistic meta-analysis in one domain. (V-V3)
- **Practical implication:** "I would buy this" and "I'd come" are weak predictors; weigh costly actions (deposit, sign-up, pre-order) far above stated interest.

### research-and-measurement-F05: Purchase intentions predict sales only under some conditions
- **Claim:** Stated purchase intentions can be informative about sales, but accuracy depends on identifiable factors (product, measurement, population). Intentions are not a sales forecast by themselves.
- **Grade:** C
- **Sources:** [morwitz2007purchaseintentions] (metadata only: abstract not available via CrossRef, RePEc or ScienceDirect; MSI working-paper page gives a one-line summary)
- **Effect size:** direction only; size not seen
- **Boundary conditions:** reviews/analyses of consumer products, largely US; durable vs frequently purchased differ (details not seen).
- **Axes:** B2C vs B2B: B2C evidence · products vs services: not seen · small/local vs large: large-brand forecasting contexts · new vs established: new products usually harder to forecast (not confirmed from what I opened)
- **Caveats / contrary evidence:** I could not open the abstract of the 2007 paper itself; only the topic was confirmed. Treat as a pointer to the question, not a quantified result.
- **Verifier:** Metadata confirmed (IJF 23(3):347-364). No abstract or full text reachable; content of the claim beyond "accuracy depends on factors" is UNVERIFIED. Grade C kept only because the claim is already narrow. (V-V3)
- **Practical implication:** Use intentions to rank options, not to size demand; calibrate against your own past launches if you have any.

### research-and-measurement-F06: Hypothetical WTP overstates real WTP
- **Claim:** Stated willingness to pay in hypothetical settings exceeds real willingness to pay. A marketing meta-analysis finds an average bias of 21%, larger for indirect methods (e.g. conjoint) than direct ones, larger for higher-priced and specialty goods and within-subject designs. An environmental-economics meta-analysis found a median hypothetical-to-actual ratio of 1.35 with heavy skew.
- **Grade:** A
- **Sources:** [schmidt2020hypotheticalbias] (abstract), [murphy2005hypotheticalbias] (working-paper version, abstract and front matter read), [penn2018hypothetical] (abstract; added by verifier)
- **Effect size:** mean bias 21% (77 studies, 47 papers, 115 effect sizes); median ratio 1.35 (83 observations).
- **Boundary conditions:** consumer goods, mostly lab/survey; Murphy mostly public/environmental goods; Western samples.
- **Axes:** B2C vs B2B: B2C only · products vs services: consumer goods; services not seen · small/local vs large: n/a · new vs established: n/a
- **Caveats / contrary evidence:** Average hides a wide spread. The popular "people overstate by 2-3x" is a belief the working paper mentions, not its finding. A larger later meta-analysis (131 studies, mostly environmental and agricultural valuation) confirms hypothetical bias and finds cheap talk, consequentiality and certainty follow-up questions reduce it; auctions did not reduce it much [penn2018hypothetical].
- **Verifier:** Schmidt & Bijmolt abstract re-opened (OpenAlex): 77 studies, 47 papers, 115 effect sizes, mean bias 21%, indirect > direct, larger for high-value and specialty goods and within-subject designs: all confirmed. Murphy et al. figures (28 studies, 83 observations, median ratio 1.35) confirmed from the 2003 working-paper PDF. Added Penn & Hu 2018. Schmidt & Bijmolt was published online 2019, in print 2020. (V-V3)
- **Practical implication:** Shave stated WTP and prefer methods where the person actually pays or commits (see F07). Link to pricing domain.
- **Verifier:** Source id murphy2005hypothetical renamed murphy2005hypotheticalbias to match pricing-F12 (same paper, same DOI). (V-V8b)

### research-and-measurement-F07: Incentive-aligned WTP methods do better than plain questions
- **Claim:** In one study that benchmarked four WTP methods against real purchases, incentive-compatible methods (BDM, incentive-aligned choice-based conjoint) passed statistical and decision-oriented tests. Plain open-ended and conventional conjoint showed hypothetical bias, though they may still point to similar pricing decisions.
- **Grade:** C
- **Sources:** [miller2011wtp] (abstract), [schmidt2020hypotheticalbias] (abstract)
- **Effect size:** not seen
- **Boundary conditions:** single study, consumer product, online/field-like setting, one country.
- **Axes:** B2C vs B2B: B2C · products vs services: product · small/local vs large: BDM needs real products and money at stake, hard to run at tiny scale but feasible with a small shop sample (inference) · new vs established: n/a
- **Caveats / contrary evidence:** Even biased methods can give the right relative demand curve; absolute level is the problem. Schmidt & Bijmolt's meta-analysis shows direct questions are less biased than conjoint, which cuts against assuming conjoint is the sophisticated choice.
- **Verifier:** Miller et al. abstract re-opened (OpenAlex): BDM and ICBC pass the tests; respondents more price-sensitive under incentive alignment; OE and CBC may still give the right demand curves. Confirmed. (V-V3)
- **Practical implication:** For small firms, test prices by actually offering them (A/B price tests where legal, pre-orders) rather than asking.

### research-and-measurement-F08: One RCT supports a "scientific" approach to startup decisions
- **Claim:** In a randomised trial of 116 Italian startups, entrepreneurs trained to form hypotheses and test them rigorously performed better and were more likely to pivot, without higher early drop-out. Authors say it works by better separating good from bad ideas.
- **Grade:** C
- **Sources:** [camuffo2020scientific] (abstract)
- **Effect size:** direction only; size not seen (abstract says "performed better")
- **Boundary conditions:** 116 startups, Italy, 16 data points over about a year, both groups got 10 training sessions; an earlier draft described a different sample (250 nascent entrepreneurs), so versions should not be mixed.
- **Axes:** B2C vs B2B: mixed · products vs services: mixed · small/local vs large: tiny startups · new vs established: new ventures only
- **Caveats / contrary evidence:** A large replication by the same team (four RCTs, 759 firms) found the approach raised idea termination and had a non-linear effect on radical pivots (a few pivots rather than none or many); its abstract does not report a performance (revenue) effect [camuffo2024replication]. Both studies come from one research group, so this is not independent replication.
- **Verifier:** Camuffo 2020 abstract re-opened (Semantic Scholar): 116 startups, 16 data points, 10 sessions each, "perform better", more pivots, no extra drop-out: confirmed. Opened the 2024 SMJ replication abstract (CrossRef) and replaced the UNVERIFIED note; grade stays C. (V-V3)
- **Practical implication:** Writing down a hypothesis, a metric and a stopping rule before a test is supported by these trials, with modest confidence; the clearest replicated benefit is dropping bad ideas sooner.

### research-and-measurement-F09: Smoke tests, pre-sales and concierge MVPs are cheap but untested as a method
- **Claim:** Practitioners (Lean Startup) propose landing-page / fake-door tests, pre-sales and manual "concierge" delivery to test demand cheaply. They are logically stronger than opinions (a click or payment is behaviour) but there is no systematic evidence I found on how well their results predict later demand; the RCT in F08 supports the testing mindset, not these tactics specifically.
- **Grade:** D
- **Sources:** [ries2011leanstartup] (abstract: book not opened; described from general knowledge: UNVERIFIED in detail), [camuffo2020scientific] (abstract)
- **Effect size:** not reported
- **Boundary conditions:** mainly software/online; physical or local businesses can use pre-orders, trial menus, waitlists.
- **Axes:** B2C vs B2B: B2B pre-sales needs a real buyer and a real offer; B2C click-through is cheap but noisy · products vs services: services allow concierge delivery easily · small/local vs large: low traffic means small samples, see F11 · new vs established: most useful for new offers
- **Caveats / contrary evidence:** Clicks overstate purchase (F04, F06). Ethical line: disclose that the item is not yet available; never take payment for something that does not exist and may not be delivered. Deceptive fake-door pages can breach consumer-protection law (jurisdiction dependent; not researched here).
- **Practical implication:** Test with an honest "coming soon / join waitlist / pre-order with refund" page; count conversions as an upper bound.

### research-and-measurement-F10: Peeking at A/B tests inflates false positives
- **Claim:** Standard p-values and confidence intervals are unreliable if users keep checking a test and stop when it looks significant. Sequential or "always valid" methods exist to allow monitoring.
- **Grade:** B
- **Sources:** [johari2022alwaysvalid] (abstract), [kohavi2020trustworthy] (abstract)
- **Effect size:** not reported in abstract
- **Boundary conditions:** theory plus deployment in a commercial testing platform; online experiments.
- **Axes:** B2C vs B2B: any · products vs services: any · small/local vs large: small firms are the most likely to stop early out of impatience (inference) · new vs established: n/a
- **Caveats / contrary evidence:** A fixed-horizon test with a preset sample size avoids the problem.
- **Verifier:** Johari et al. abstract re-opened (Semantic Scholar; arXiv 1512.04922): p-values "wholly unreliable" under continuous monitoring; method deployed on a large commercial platform. Confirmed. Published online 2021, issue 2022. Grade B kept: the peeking problem is standard statistics, also documented by Kohavi et al. (V-V3)
- **Practical implication:** Decide sample size and stop date in advance; do not stop on a good-looking day.

### research-and-measurement-F11: Small businesses can detect only large effects
- **Claim:** The sample needed grows fast as the effect to detect shrinks and as outcome variance rises. For revenue outcomes, individual-level sales are so variable that informative advertising experiments can need over 10 million person-weeks. Typical true lift is small, so a small business rarely has the traffic to tell a small win from noise.
- **Grade:** C
- **Sources:** [lewis2015unfavorable] (abstract), [kohavi2014sevenrules] (full; rules are generalisations, not proofs)
- **Effect size:** coefficient of variation about 10 common for individual sales; median ROI confidence interval over 100 percentage points wide (25 experiments). At Bing, most experiments fail and successful ones improve key metrics by about 0.1% to 1.0% once diluted to overall impact [kohavi2014sevenrules].
- **Boundary conditions:** large US retail/brokerage ad campaigns; Kohavi from Amazon, Booking, LinkedIn, Microsoft.
- **Axes:** B2C vs B2B: B2B has even fewer units · products vs services: n/a · small/local vs large: central point; large firms can test, small ones mostly cannot for tiny effects · new vs established: new sites have little traffic
- **Caveats / contrary evidence:** My own illustration (standard two-proportion formula, not from a source): detecting a lift from 3.0% to 3.6% conversion at 80% power and 5% significance needs about 14,000 visitors per variant. A site with 500 visitors a month cannot do that.
- **Verifier:** Lewis & Rao abstract re-opened (OUP page): 25 experiments, about $2.8M spend, CV about 10, median ROI CI over 100 points, >10 million person-weeks: confirmed. Kohavi 2014 full text read (author PDF); added the Bing 0.1-1.0% figure. Sample-size illustration recomputed: about 13,900 per variant, correct. (V-V3)
- **Practical implication:** Test only big changes (offer, price, headline), pick a primary metric close to the action, or use qualitative evidence instead.

### research-and-measurement-F12: Twyman's law, novelty effects and sample-ratio mismatch
- **Claim:** Industry experimentation literature treats results that look too good as likely errors (Twyman's law), and uses sample-ratio mismatch as a check that traffic split matched the design. Novelty effects can make early results unrepresentative.
- **Grade:** C
- **Sources:** [kohavi2020trustworthy] (chapter list seen via CrossRef, incl. "Sample Ratio Mismatch and Other Trust-Related Guardrail Metrics"), [kohavi2014sevenrules] (full)
- **Effect size:** not reported
- **Boundary conditions:** large-scale online platforms; practitioner book from experienced authors, disclosed methods vary.
- **Axes:** B2C vs B2B: any online · products vs services: online · small/local vs large: SRM checks need volume · new vs established: n/a
- **Caveats / contrary evidence:** Kohavi et al. (2014) state that novelty and primacy effects are uncommon in practice, seen mainly in recommendation systems, and recommend running experiments about two weeks to check for them. Twyman's law ("any figure that looks interesting or different is usually wrong") is stated there with a Bayesian explanation.
- **Verifier:** Novelty-effect and Twyman text now verified from the 2014 paper's full text; the note that novelty effects are uncommon was added. (V-V3)
- **Practical implication:** When a tiny change gives a huge win, check for a tracking bug before celebrating.

### research-and-measurement-F13: Advertising returns are hard to measure even with experiments
- **Claim:** Large field experiments show measured returns to advertising are small and imprecise. eBay paid search returns were a fraction of non-experimental estimates, brand-keyword ads had no measurable short-term benefit, and benefits concentrated in new or infrequent users.
- **Grade:** B
- **Sources:** [lewis2015unfavorable] (abstract), [blake2015paidsearch] (abstract, NBER working-paper page)
- **Effect size:** median ROI confidence interval over 100 percentage points wide (Lewis & Rao, 25 experiments, $2.8M ad spend). eBay: returns a fraction of non-experimental estimates; because frequent users (unaffected by ads) received most of the spend, average returns were negative (Blake et al. abstract; exact figures not seen).
- **Boundary conditions:** large US firms, digital ads, short-term outcomes; eBay is a well-known marketplace so people already knew the brand.
- **Axes:** B2C vs B2B: B2C online · products vs services: retail/brokerage · small/local vs large: strong effect for known brands; unknown local firms may differ (not tested) · new vs established: new users responded more
- **Caveats / contrary evidence:** Short-horizon outcomes; long-run brand effects may be missed.
- **Verifier:** Blake et al. abstract re-opened via NBER w20171 (published Econometrica 83(1):155-174, 2015); added the negative-average-return point. (V-V3)
- **Practical implication:** Do not treat platform-reported conversions as incremental sales; hold out a region, time period or audience when spend matters.

### research-and-measurement-F14: Observational ad attribution often fails to match experiments
- **Claim:** Across 15 Facebook ad RCTs (500 million user-experiment observations), common observational methods often did not reproduce experimental lift even with rich data. A later study of 663 Facebook experiments reached a similar conclusion.
- **Grade:** B
- **Sources:** [gordon2019comparison] (abstract, author preprint), [gordon2022closeenough] (abstract, arXiv; published Marketing Science 2023)
- **Effect size:** in 663 experiments, median experimental lift was 29% (upper funnel), 18% (mid), 5% (lower funnel); double machine learning estimated 83%, 58%, 24% and propensity matching 173%, 176%, 64%, i.e. observational methods overstated lift several-fold [gordon2022closeenough].
- **Boundary conditions:** US, 2015 Facebook, large advertisers.
- **Axes:** B2C vs B2B: B2C · products vs services: mixed · small/local vs large: large advertisers with big data · new vs established: n/a
- **Caveats / contrary evidence:** Gordon's own abstract says some data could in principle make observational methods work; they did not in practice.
- **Verifier:** Gordon 2019 numbers (15 US experiments, 500M user-experiment observations, 1.6B impressions) confirmed from the authors' preprint. Gordon et al. "Close enough?" opened on arXiv; lift figures added; venue corrected to Marketing Science (2023, doi 10.1287/mksc.2022.1413). (V-V3)
- **Practical implication:** Treat last-click and "ROAS" dashboards as correlational; trust them less than a simple holdout.

### research-and-measurement-F15: Geo experiments and holdouts are the practical incrementality tool
- **Claim:** Randomly assigned, non-overlapping geographic regions with different ad conditions let advertisers estimate incrementality without user-level tracking. Method developed and used at Google.
- **Grade:** C
- **Sources:** [vaver2011geo] (abstract, Google Research page)
- **Effect size:** not reported
- **Boundary conditions:** needs several comparable regions and spend/response tracked by region; developed for search ads in large markets. Marketing mix modelling (not researched here: UNVERIFIED) is an alternative using aggregate time series.
- **Axes:** B2C vs B2B: B2C local sales · products vs services: any · small/local vs large: a single-city café cannot do geo splits, but a time-based on/off test is a rough substitute (inference) · new vs established: needs a stable baseline
- **Caveats / contrary evidence:** Confidence intervals can be wide at modest spend (see F13).
- **Verifier:** Abstract re-opened; the "regression adjusts for region size" detail is not in the abstract, so it was removed. (V-V3)
- **Practical implication:** For a multi-branch business, switch ads off in matched branches for a few weeks and compare.

### research-and-measurement-F16: NPS's claimed superiority was not replicated
- **Claim:** Reichheld (2003) argued a single "likelihood to recommend" question is the best predictor of growth. A replication using 21 firms and 15,500+ interviews from the Norwegian Customer Satisfaction Barometer could not confirm NPS's clear superiority over other measures, and a 93-firm, 18-industry comparison found top-2-box customer satisfaction best predicted retention, with the best metric varying by industry.
- **Grade:** B
- **Sources:** [reichheld2003onenumber] (abstract), [keiningham2007longitudinal] (abstract), [dehaan2015feedback] (abstract)
- **Effect size:** direction only; size not seen
- **Boundary conditions:** Norwegian firms (Keiningham); 93 firms, 18 industries, retention outcomes (de Haan); large organisations; surveys.
- **Axes:** B2C vs B2B: both studies mostly consumer; B2B NPS evidence not seen · products vs services: mixed · small/local vs large: all large-firm datasets · new vs established: n/a
- **Caveats / contrary evidence:** see F17.
- **Verifier:** Keiningham abstract (CrossRef) and de Haan in-press PDF (Groningen repository) re-opened: 21 firms, 15,500+ interviews, failure to replicate "clear superiority"; 93 firms, 18 industries, top-2-box satisfaction best, best metric varies by industry and unit of analysis, combining metrics helps. All confirmed. (V-V3)
- **Practical implication:** Use NPS as one trend line, not "the one number"; combine with retention and repeat-purchase data.

### research-and-measurement-F17: One later study finds a narrow NPS link to sales growth
- **Claim:** In seven US sportswear brands over five years, only a brand-health form of NPS built on a sample of all potential customers predicted future sales growth; the authors also agree that academics' methodological concerns about NPS are valid.
- **Grade:** C
- **Sources:** [baehre2022nps] (abstract; full text not opened)
- **Effect size:** not seen
- **Boundary conditions:** seven brands, one category, US, five years.
- **Axes:** B2C vs B2B: B2C · products vs services: product (apparel) · small/local vs large: large brands · new vs established: established
- **Caveats / contrary evidence:** Small number of brands; a customer-only NPS (the common practice) did not predict. Direct conflict with the original claim.
- **Verifier:** Abstract re-opened (Semantic Scholar): seven US sportswear brands, five years; the authors say the original premise is reasonable, academic concerns are valid, and only the all-potential-customer brand-health NPS predicted sales growth. Confirmed. Published online 2021, issue 2022. (V-V3)
- **Practical implication:** If you track NPS, survey a broad sample of potential customers, not only your own customers.

### research-and-measurement-F18: Leading indicators a small business can track (framework only)
- **Claim:** Practical leading indicators include repeat-purchase rate or rebook rate, referral count, enquiry-to-sale conversion, lead response time, and waitlist or pre-order commitments. I found no systematic evidence that any of these predicts small-business growth; they are chosen because they are behavioural and close to revenue.
- **Grade:** D
- **Sources:** [dehaan2015feedback] (abstract; retention-type metrics predicted retention in large firms), [webb2006intention] (abstract)
- **Effect size:** not reported
- **Boundary conditions:** inference from large-firm retention data and the intention-behaviour literature.
- **Axes:** B2C vs B2B: B2B: pipeline stage conversion, quotes sent · products vs services: services: rebooking; products: reorders · small/local vs large: counts are small and noisy (F11) · new vs established: new firms have no baseline
- **Caveats / contrary evidence:** Metric choice varies by industry (de Haan).
- **Practical implication:** Track few behavioural counts weekly, look at 8-12-week trends, and treat single weeks as noise.

## Frameworks (grade D)
- **The Mom Test** (Fitzpatrick 2013) [fitzpatrick2013momtest]: ask about specifics in the past, do not pitch, listen. Consistent with survey-methodology evidence (F02-F04) but untested as a method. Practitioners find it useful for first interviews.
- **Lean Startup** (Ries 2011) [ries2011leanstartup]: build-measure-learn, MVPs, smoke tests, pivot. One RCT supports the scientific-testing mindset (F08); specific tactics are untested. Book not opened here.
- **NPS** (Reichheld 2003) [reichheld2003onenumber]: promoters minus detractors from one question. Mixed support (F16, F17).

## Differences by business type
- **B2C vs B2B:** Almost every experiment here is B2C and online. B2B purchase decisions involve committees and fewer units, making both surveys and A/B tests weaker; evidence thin.
- **Products vs services:** WTP and ad studies are product-based; services lend themselves to concierge tests and rebooking metrics (framework only).
- **Small/local vs large:** The biggest gap. All quantitative evidence is from firms with millions of users. For small firms the main finding is that most tests are underpowered (F11); behavioural commitments and qualitative interviews are the realistic tools.
- **New vs established:** New ventures benefit from interviews and cheap tests (F01, F08, F09); established firms can use holdouts and retention data (F13-F16). No Iran-specific evidence found.

## Open disagreements
- **NPS:** Keiningham 2007 and de Haan 2015 find no superiority [keiningham2007longitudinal, dehaan2015feedback]; Baehre 2022 finds a predictive brand-health version [baehre2022nps]. Different outcomes (revenue vs retention vs sales growth), countries and samples.
- **Conjoint vs direct WTP:** Schmidt & Bijmolt find indirect methods more biased than direct; Miller et al. find incentive alignment, not method type, matters most, and biased methods may still give the right demand curve [schmidt2020hypotheticalbias, miller2011wtp].
- **Observational ad measurement:** Gordon et al. say it fails to match experiments; industry practice still relies on it [gordon2019comparison].

## Myths (grade X)
### research-and-measurement-M01: "NPS is the one number you need and it predicts growth"
- **Popular version:** One survey question, likelihood to recommend, is the best predictor of company growth and the only customer metric needed.
- **What the evidence says:** An independent replication across 21 firms failed to confirm NPS's clear superiority [keiningham2007longitudinal]; a 93-firm, 18-industry comparison found top-2-box satisfaction predicted retention best and that the best metric differs by industry, with combining metrics improving prediction [dehaan2015feedback]. The original claim is a practitioner argument [reichheld2003onenumber].
- **Grade:** X
- **Sources:** [keiningham2007longitudinal], [dehaan2015feedback], [reichheld2003onenumber], [baehre2022nps]
- **Narrower true version (if any):** A brand-health NPS from a broad sample of potential customers predicted sales growth for seven US sportswear brands over five years [baehre2022nps] (grade C). NPS may be a usable trend indicator, not a sufficient one.

## Do-not-use list
- **Fake-door tests that take payment for non-existent products:** deceptive, may breach consumer-protection law (not researched), and damage trust. Honest alternative: disclose "not yet available", collect waitlist emails or refundable pre-orders.
- **Fake or leading interview questions ("Wouldn't you love...?"):** produce flattering, useless answers (F02). Alternative: past-behaviour questions (F01).
- **Platform-reported ROAS as proof of incrementality:** see F13-F14. Alternative: holdout or geo test.
