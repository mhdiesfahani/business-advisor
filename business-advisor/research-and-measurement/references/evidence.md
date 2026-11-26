# Research and measurement evidence (all findings)

Compact copy of `research/notes/research-and-measurement.md` as verified on 2026-11-26 (V3, V8b). Format per finding:
claim as verified · sources (read level) · size · limits · use. Ids are `research-and-measurement-Fnn`. Grades as in
GUIDE.md.

## Asking people

**F01 · D · The Mom Test rules for customer interviews.** Talk about the customer's life and specific past behaviour,
don't pitch, treat compliments and future promises as weak signals. A framework; never validated against outcomes,
though consistent with F02-F04. · fitzpatrick2013momtest (secondary summaries and an excerpt) · startups, mostly
B2B/software · Interview about the last time the problem happened, what they did and what it cost; count commitments
(time, money, an introduction), not compliments.

**F02 · B · Question wording, format and context shape answers.** Leading or loaded questions produce biased data;
some error once blamed on social desirability now appears due to other factors. Acquiescence rates are not stated
(UNVERIFIED). · schwarz1999selfreports, krosnick1999survey (abstract) · narrative reviews, mostly Western general
population · Neutral wording, open before closed questions, no agree/disagree batteries, pilot the questionnaire.

**F03 · B · Misreporting on sensitive topics is common and situational** (who asks, how, privacy), driven by
avoiding embarrassment. A "30-70% underreport" figure is UNVERIFIED. · tourangeau2007sensitive (abstract) ·
survey-methods review (drugs, income, voting) · For price, income or "would you switch" questions, assume polite,
favourable overstatement; prefer anonymous or behavioural measures. Owner-run face-to-face interviews likely raise
politeness bias (inference).

**F04 · A · Intentions only partly become behaviour.** Experiments: intention change d = 0.66 produced behaviour
change d = 0.36 (47 tests). In physical activity, a later meta-analysis found intention d = 0.45, behaviour d = 0.15.
· webb2006intention, sheeran2002intention, rhodes2012intention (abstract) · mostly health and social behaviours, not
purchases; Western · "I would buy" and "I'd come" are weak predictors; weigh deposits, sign-ups and pre-orders far
above stated interest.

**F05 · C · Purchase intentions predict sales only under some conditions** (product, measurement, population). ·
morwitz2007purchaseintentions (metadata only; details UNVERIFIED) · consumer products, US · Use intentions to rank
options, not to size demand; calibrate against past launches if any.

**F06 · A · Hypothetical WTP overstates real WTP.** Mean bias 21% (77 studies, 47 papers, 115 effect sizes);
indirect methods (conjoint) overstate more than direct ones; larger for high-priced and specialty goods and
within-subject designs. Median hypothetical/actual ratio 1.35 (83 observations, mostly public goods, heavy skew). A
larger meta-analysis (131 studies, mostly environmental) confirms the bias; cheap talk, consequentiality and certainty
follow-ups reduce it; auctions did not reduce it much. "People overstate 2-3x" is a belief, not a finding. ·
schmidt2020hypotheticalbias, murphy2005hypotheticalbias, penn2018hypothetical · consumer goods, lab/survey, Western ·
Shave stated WTP; prefer methods where people pay or commit. Same figures as pricing-F12.

**F07 · C · Incentive-aligned WTP methods beat plain questions** against real purchases (BDM and incentive-aligned
conjoint passed; respondents were more price-sensitive under incentive alignment; plain methods may still give the
right demand curve). · miller2011wtp, schmidt2020hypotheticalbias (abstract) · one study, consumer product · Test
prices by actually offering them (price tests where legal, pre-orders) rather than asking.

## Testing

**F08 · C · A "scientific" approach to startup decisions.** RCT, 116 Italian startups, 16 data points over about a
year, 10 training sessions each: those trained to form and rigorously test hypotheses performed better and pivoted
more, with no extra drop-out. Same team's replication (four RCTs, 759 firms): more ideas terminated, non-linear effect
on radical pivots, no revenue effect reported in the abstract. · camuffo2020scientific, camuffo2024replication
(abstract) · one research group, not independent · Write down hypothesis, metric and stopping rule before a test; the
clearest replicated benefit is dropping bad ideas sooner.

**F09 · D · Smoke tests, pre-sales and concierge MVPs: cheap, untested as a method.** Clicks overstate purchase
(F04, F06). Ethical line: disclose that the item is not yet available; never take payment for something that may not
be delivered. · ries2011leanstartup (book not opened; UNVERIFIED in detail), camuffo2020scientific · mainly
software/online; local businesses can use pre-orders, trial menus, waitlists · Use an honest "coming soon / join
waitlist / pre-order with refund" page; read conversions as an upper bound.

**F10 · B · Peeking inflates false positives.** p-values and confidence intervals are "wholly unreliable" if a test is
checked repeatedly and stopped when it looks significant; sequential "always valid" methods allow monitoring; a fixed
horizon with a preset sample avoids the problem. · johari2022alwaysvalid, kohavi2020trustworthy (abstract) · online
experiments · Decide sample size and stop date in advance.

**F11 · C · Small businesses can detect only large effects.** Sample needed grows fast as the effect shrinks and as
variance rises. Individual sales have a coefficient of variation of about 10; across 25 ad experiments (about $2.8M
spend) the median ROI confidence interval was over 100 percentage points wide; informative ad experiments can need
over 10 million person-weeks. At Bing most experiments fail and winners move key metrics about 0.1-1.0%.
Illustration (standard formula, recomputed by the verifier): 3.0% → 3.6% conversion at 80% power, 5% significance
needs about 13,900 visitors per variant. · lewis2015unfavorable (abstract), kohavi2014sevenrules (full) · large US
firms · Test only big changes, pick a primary metric close to the action, or use qualitative evidence instead.

**F12 · C · Twyman's law, novelty effects, sample-ratio mismatch.** Results that look too good are usually errors;
check that the traffic split matched the design; novelty and primacy effects are uncommon in practice (mainly
recommendation systems), so run about two weeks to check. · kohavi2020trustworthy (chapter list),
kohavi2014sevenrules (full) · large online platforms · When a tiny change gives a huge win, look for a tracking bug.

## Measuring marketing

**F13 · B · Advertising returns are hard to measure even with experiments.** Median ROI interval over 100 points
(Lewis & Rao). eBay: paid-search returns a fraction of non-experimental estimates; brand-keyword ads no measurable
short-term benefit; benefits concentrated in new or infrequent users; average returns negative because frequent users
got most of the spend. · lewis2015unfavorable, blake2015paidsearch (abstract) · large US firms, digital ads,
short-term outcomes; eBay a well-known brand · Don't treat platform-reported conversions as incremental; hold out a
region, period or audience when spend matters.

**F14 · B · Observational attribution often fails to match experiments.** 15 Facebook RCTs (500 million
user-experiment observations); in 663 experiments, median experimental lift 29% (upper funnel), 18% (mid), 5% (lower);
double machine learning estimated 83%, 58%, 24% and propensity matching 173%, 176%, 64%. · gordon2019comparison,
gordon2022closeenough (abstract, preprints) · US, Facebook, large advertisers · Treat last-click and ROAS dashboards as
correlational; trust a simple holdout more.

**F15 · C · Geo experiments and holdouts.** Randomly assigned, non-overlapping regions with different ad conditions
estimate incrementality without user tracking (Google). Marketing mix modelling not researched (UNVERIFIED). ·
vaver2011geo (abstract) · needs several comparable regions; intervals wide at modest spend · Multi-branch business:
switch ads off in matched branches for a few weeks and compare. Single location: a time-based on/off test is a rough
substitute (inference).

**F16 · B · NPS's claimed superiority was not replicated.** 21 Norwegian firms, 15,500+ interviews: no clear
superiority. 93 firms, 18 industries: top-2-box satisfaction best predicted retention; the best metric varies by
industry; combining metrics helps. · reichheld2003onenumber, keiningham2007longitudinal, dehaan2015feedback (abstract)
· large organisations, mostly consumer · Use NPS as one trend line; combine with retention and repeat-purchase data.

**F17 · C · A narrow NPS link to sales growth.** Seven US sportswear brands, five years: only a brand-health NPS from
all potential customers predicted sales growth; a customer-only NPS did not; the authors agree academic concerns are
valid. · baehre2022nps (abstract) · one category, large brands · If you track NPS, survey potential customers too.

**F18 · D · Leading indicators a small business can track.** Repeat-purchase or rebook rate, referral count,
enquiry-to-sale conversion, lead response time, waitlist or pre-order commitments. Chosen because they are behavioural
and close to revenue; none is tested for small-business growth. B2B: pipeline stage conversion, quotes sent. ·
dehaan2015feedback, webb2006intention · inference · Track a few behavioural counts weekly, judge 8-12-week trends,
treat single weeks as noise.

## Frameworks (D)
- **The Mom Test** (fitzpatrick2013momtest): ask about specifics in the past, don't pitch, listen (F01).
- **Lean Startup** (ries2011leanstartup): build-measure-learn, MVPs, smoke tests, pivot; the testing mindset has one
  RCT behind it (F08); the tactics are untested (F09).
- **NPS** (reichheld2003onenumber): mixed support (F16, F17).

## Myths (details in `marketing-myths`)
- **research-and-measurement-M01 · X · "NPS is the one number you need and it predicts growth."** Superiority not
  replicated (F16). Narrow true version: a brand-health NPS from potential customers predicted sales growth for seven
  US sportswear brands (C, F17).

## Differences by business type (from the notes)
- **B2C vs B2B:** almost every experiment is B2C and online; B2B committees and few units weaken both surveys and tests.
- **Products vs services:** WTP and ad studies are product-based; services suit concierge tests and rebooking metrics
  (framework only).
- **Small vs large:** all quantitative evidence is from firms with millions of users; for small firms most tests are
  underpowered (F11), so commitments and interviews are the realistic tools.
- **New vs established:** new ventures: interviews and cheap tests (F01, F08, F09); established firms: holdouts and
  retention data (F13-F16). No Iran-specific evidence.
