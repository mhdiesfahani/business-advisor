---
name: research-and-measurement
description: "Evidence-graded customer research and measurement: validating ideas, customer interviews, surveys and WTP, A/B tests and what small samples can detect, ad incrementality, NPS, what to track. Use for: validate this idea, customer interviews, survey, A/B test, what should I measure, is my marketing working. Persian: تحقیقات بازار، اعتبارسنجی ایده، مصاحبه با مشتری، نظرسنجی، سنجش، آزمایش"
---

# Research and measurement

Answers how to learn what customers want and will pay, how to validate a new idea cheaply, what a business can and
cannot learn from tests at its size, whether marketing is working, and what to track. Grades: A meta-analysis or
large replication · B several independent studies or large disclosed data · C one study or lab/small sample · D
framework, untested · X myth · J advisor judgment. Claim format: `[grade | source ids | context] (finding id)`; ids
without a domain prefix are `research-and-measurement-Fnn`.

**The central fact for small businesses:** most tests a small firm can run cannot detect the small effects most
changes produce (F11). Before recommending any test, check the volume (table below).

## Before you answer
If you came here without `business-advisor`, follow its first steps: identify the business, read its profile
(`context/businesses/<slug>.md`) and market file
(`context/markets/<market>.md`). This skill is general knowledge; one business's
rules never apply to another.

Facts that change the answer (ask for at most three that are missing):
1. **The decision:** what will be decided with this research, and what result would change it.
2. **Stage:** a new idea with no customers, or a running business with sales records and customers to ask.
3. **Volume:** visitors, enquiries, orders or deals per month. It decides whether a test can be read.
4. **B2C or B2B:** B2B has few units and committee decisions, so both surveys and tests are weaker.
5. **Existing data:** sales history, customer list, ad accounts, branches or regions that could serve as holdouts.
6. **Time and budget** for the research.

## What the evidence says
**Asking people**
- Interview about specific past behaviour, not opinions about your idea; count commitments, not compliments. A
  framework, consistent with the survey evidence below, never tested against outcomes. [D | fitzpatrick2013momtest]
  (F01)
- Wording, response format and context shape survey and interview answers; leading questions give biased data.
  [B | schwarz1999selfreports, krosnick1999survey | reviews, general population] (F02)
- People misreport on sensitive topics (income, price, switching), and how much depends on the situation (who asks,
  how, privacy). [B | tourangeau2007sensitive | survey-methods review] (F03)
- Intentions only partly become behaviour: a medium-to-large change in intention (d = 0.66) produced a small-to-medium
  change in behaviour (d = 0.36). [A | webb2006intention, sheeran2002intention, rhodes2012intention | mostly health
  behaviours] (F04)
- Purchase intentions predict sales only under some conditions; use them to rank options, not size demand.
  [C | morwitz2007purchaseintentions | metadata only, claim kept narrow] (F05)
- Stated willingness to pay overstates real WTP by about 21% on average; conjoint overstates more than direct
  questions; median hypothetical/actual ratio 1.35 in an older meta-analysis. [A | schmidt2020hypotheticalbias,
  murphy2005hypotheticalbias, penn2018hypothetical | consumer goods, Western] (F06)
- Incentive-aligned methods (real-money BDM, incentive-aligned conjoint) tracked real purchases best; plain methods
  may still rank options correctly. [C | miller2011wtp | one study] (F07). Deposits and pre-orders were not
  tested in that study; treating them as stronger evidence than stated intent is reasoning (F09, D), not this finding.

**Testing**
- Training founders to form hypotheses and test them rigorously improved performance and led to more pivots in one RCT
  (116 Italian startups); a larger same-team replication (759 firms) found more ideas dropped, no revenue effect
  reported. [C | camuffo2020scientific, camuffo2024replication | one research group] (F08)
- Smoke tests, pre-sales and concierge MVPs are cheap and behavioural, but untested as predictors of later demand.
  [D | ries2011leanstartup, camuffo2020scientific] (F09)
- Checking a test repeatedly and stopping when it looks significant makes p-values unreliable; fix sample size and
  stop date in advance. [B | johari2022alwaysvalid, kohavi2020trustworthy] (F10)
- Small businesses can detect only large effects. Individual sales vary so much (coefficient of variation about 10)
  that ad experiments can need over 10 million person-weeks; at Bing, winning tests moved key metrics by about
  0.1-1.0%. [C | lewis2015unfavorable, kohavi2014sevenrules | large US firms] (F11)
- A result that looks too good is usually an error (Twyman's law); check that the traffic split matched the design.
  [C | kohavi2020trustworthy, kohavi2014sevenrules] (F12)

**Measuring marketing**
- Measured returns to advertising are small and imprecise even in large experiments (median ROI interval over 100
  percentage points wide); eBay's brand-keyword ads had no measurable short-term benefit and paid-search returns were a
  fraction of observational estimates. [B | lewis2015unfavorable, blake2015paidsearch | large US firms] (F13)
- Observational attribution overstated lift several-fold against experiments (in 663 Facebook experiments, median
  lower-funnel lift 5% vs 24-64% from observational methods). [B | gordon2019comparison, gordon2022closeenough |
  US large advertisers] (F14)
- Geo experiments and holdouts estimate incrementality without user-level tracking. [C | vaver2011geo] (F15)
- NPS's claimed superiority did not replicate; top-2-box satisfaction predicted retention best across 93 firms, and the
  best metric varies by industry. [B | keiningham2007longitudinal, dehaan2015feedback] (F16). A brand-health NPS from
  all potential customers predicted sales growth for seven US sportswear brands. [C | baehre2022nps] (F17)
- Behavioural counts close to revenue (repeat or rebook rate, referrals, enquiry-to-sale conversion, lead response
  time, pre-orders) are sensible leading indicators; none is tested for small firms. [D | dehaan2015feedback,
  webb2006intention] (F18)

## What a test can detect
Visitors (or leads, or quotes) needed **per variant** to detect a change in a conversion rate with 80% power at 5%
significance. The first row is the notes' verified illustration (F11); the rest use the same standard two-proportion
formula [J: calculation, not a study].

| From → to | Needed per variant | At 1,000 visitors a month split in two |
|---|---|---|
| 3.0% → 3.6% (+20%) | about 13,900 | about 28 months |
| 3.0% → 4.5% (+50%) | about 2,500 | about 5 months |
| 3.0% → 6.0% (doubling) | about 750 | about 6 weeks |
| 10% → 12% (+20%) | about 3,800 | about 8 months |
| 10% → 15% (+50%) | about 690 | about 6 weeks |
| 20% → 30% | about 290 | (e.g. enquiry to booking) |
| 40% → 60% | about 100 | (e.g. quote close rate: 100 quotes per approach) |

Rules of thumb [J from F11]:
- Under a few thousand relevant visitors a month, only large changes (+50% or more on a low conversion rate) are
  readable within a few months. Endings, button colours and wording tweaks (effects of 0.1-1%, or g ≈ 0.1-0.3) are not.
- Revenue per visitor is far noisier than conversion; it needs much more data than the table.
- B2B with 10 quotes a month needs about 100 quotes per approach to read even a 40% → 60% change: about 20 months
  to compare two approaches.

What to do instead (contradictions-b §14):
1. **Test only big changes:** offer, price level, package, channel, audience [C | F11].
2. **Before/after with a written decision rule:** state the hypothesis, the metric, the period and the result that
   changes the decision before starting [C | F08]; compare with the same weeks last year or a second branch, and
   watch for other changes in the period [J].
3. **Ask for commitments, not opinions:** deposits, pre-orders, signed quotes, waitlists with details [A for why |
   F04, F06; D for the tactic | F09].
4. **Holdouts for ad spend:** switch ads off in a region, branch, audience or period and compare [B | F13, F14;
   C | F15].
5. **Interviews** for understanding why, not for sizing demand [D | F01; B | F02, F03].

## How to apply it
| Situation | Load |
|---|---|
| New idea or venture, no customers yet; "validate this idea", "would people buy this", a test budget and deadline | `references/validation.md` |
| Running business: is marketing working, what to track, ad spend, surveys of customers, NPS, A/B tests | `references/measurement.md` |

## Contradictions to explain
- **Stated intention vs real behaviour** (contradictions-b §13): many A/B-graded effects in other domains are
  measured on intention. A d = 0.66 change in intention gave d = 0.36 in behaviour (F04, A), and stated WTP runs about
  21% high (F06, A). Discount intention-based effects by roughly half before treating them as sales effects, more for
  costly, considered purchases [J anchored on F04].
- **"Test it" vs statistical power** (contradictions-b §14): see the table above. Large e-commerce or apps should A/B
  test with preset sample sizes (B/C); small, local, B2B and new businesses should test only big changes, use
  before/after with a holdout, and use commitments and interviews [C + J].
- **NPS** (contradictions-b §16): small businesses should track repeat behaviour first (F18, D; J); large brands that
  want an NPS should survey potential customers, not only current ones (F17, C).
- **Conjoint vs direct WTP:** indirect methods are more biased than direct ones (F06, A); incentive alignment, not
  method type, matters most, and biased methods may still rank options correctly (F07, C).
- **Observational ad measurement:** fails to match experiments (F14, B), yet dashboards rely on it.

## Common mistakes
- **"Would you buy this?" and counting yeses.** Intentions and stated WTP overstate (F04 A, F06 A). Ask for money,
  time or an introduction.
- **Leading questions** ("wouldn't you love...?") produce flattering, useless answers (F02, B).
- **Asking about the future instead of the past.** Ask about the last time the problem happened (F01, D).
- **A/B testing small tweaks on small traffic.** The result is noise (F11, C).
- **Peeking and stopping on a good day** (F10, B). Fix the sample size and the stop date in advance.
- **Celebrating a huge win from a tiny change** before checking tracking (F12, C).
- **Treating platform ROAS or last-click as incremental sales** (F13, F14, B). Use a holdout.
- **NPS as "the one number"** (F16 B; research-and-measurement-M01, X).
- **Choosing conjoint because it looks sophisticated** (F06, A: it overstates more).
- **Reading single weeks.** Track a few behavioural counts weekly; judge 8-12-week trends (F18, D).
- **Testing without writing down what would change the decision** (F08, C).

## When this doesn't apply
- Almost all quantitative evidence comes from large US and EU online firms (eBay, Facebook, Microsoft, big retailers);
  nothing is Iran-specific, and evidence for a café, a workshop or a currency-exchange office is essentially absent.
- The intention-behaviour gap (F04) is measured mostly on health behaviours; purchase contexts may differ.
- B2B committee purchases are not covered by the survey and WTP evidence.
- Single-location firms cannot run geo tests (F15); an on/off period is a rough substitute [J].

## Do not use
Full list and law: `ethics-and-dark-patterns`.
- **Fake-door tests that take payment for something that doesn't exist.** Deceptive, may breach consumer-protection
  law (not researched), and costs trust. Honest version: "not yet available", a waitlist, or a refundable pre-order.
- **Leading or loaded questions** to manufacture support (F02). Use past-behaviour questions.
- **Platform ROAS as proof of incrementality** (F13, F14). Use a holdout or geo test.
- **Publishing survey results from leading questions or tiny samples as facts in marketing.** Misleading [J].

## Where the evidence is thin
Nothing tests how well smoke tests, pre-sales or concierge MVPs predict later demand (F09); no evidence on which
leading indicators predict small-business growth (F18); no Iran-specific research evidence; almost nothing for local,
offline or B2B businesses; marketing mix modelling was not researched (UNVERIFIED).

## References
- `references/evidence.md`: every finding (F01-F18, M01), with sizes and limits.
- `references/validation.md`: validating a new idea or venture cheaply (e.g. two weeks, a small budget), step by step.
- `references/measurement.md`: running business: what to track, is marketing working, surveys, NPS, A/B tests.
- Deep notes with verifier comments:
  `research/notes/research-and-measurement.md`; full citations:
  `research/sources.jsonl`.
