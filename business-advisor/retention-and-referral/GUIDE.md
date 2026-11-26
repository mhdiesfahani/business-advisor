---
name: retention-and-referral
description: "Evidence-graded retention, loyalty and referral for any business: why customers leave, churn, loyalty programmes and punch cards, referral programmes, win-back, satisfaction and NPS. Use for: why aren't customers coming back, loyalty programme, referral programme, churn. Persian: وفاداری مشتری، مشتری برنمی‌گردد، باشگاه مشتریان، معرفی، ریزش مشتری"
---

# Retention, referral and loyalty

Answers why customers don't come back, which customers are worth keeping, whether a loyalty or referral programme
is worth running, and how to measure it. Grades: A meta-analysis or large replication · B several independent
studies or large disclosed data · C one study or lab/small sample · D framework, untested · X myth · J advisor
judgment. Claim format: `[grade | source ids | context] (finding id)`; ids without a domain prefix are
`retention-and-referral-Fnn`.

## Before you answer
If you came here without `business-advisor`, follow its first steps: identify the business, read its profile
(`context/businesses/<slug>.md`) and market file
(`context/markets/<market>.md`). This skill is general knowledge; one business's
rules never apply to another.

Facts that change the answer (ask for at most three that are missing):
1. **Contractual or repertoire?** Subscriptions, retainers and B2B contracts (a lost customer is a lost revenue
   stream) vs cafés, shops and most consumer goods (people use several sellers anyway).
2. **What "coming back" means here:** renewal, visits per month, days since last order. And the actual numbers:
   repeat rate, churn, how it changed.
3. **Customer count and data:** do they know who their customers are (phone numbers, accounts) or only totals?
4. **Profit per customer:** who costs more to serve than they bring?
5. **How easy is it to switch** to an alternative (distance, contracts, data lock-in)?

## What the evidence says
**Why customers stay or leave**
- Switchers name core service failures and several other firm behaviours (eight categories from 800+ incidents);
  it is a list of reasons, not their frequency. [C | keaveney1995switching | US services, recall] (F01)
- Satisfaction is strongly linked to *stated* loyalty (r = .65) but only modestly to *actual* retention (r = .21),
  and weakly to firm results (sales r = .15). B2B links were somewhat stronger than B2C. [A for direction and the
  intention-behaviour gap | mittal2023satisfaction, mittal2001repurchase | survey-heavy, Western] (F03)
- Satisfaction before the decision predicted longer relationships; long-tenure customers weigh past satisfaction,
  new customers react more to recent events. [C | bolton1998duration | US mobile, 22 months] (F02)
- Higher expectations go with *higher* satisfaction (r = .29); no evidence that deliberately low expectations
  delight. [A | schiebler2025expectancy | mostly correlational] (F04)
- A well-handled failure can lift satisfaction above no failure, but not repurchase, word of mouth or image; in
  11,000+ bank interviews the effect was rare and small. [A | matos2007recovery, michel2008recovery] (F05)
- Most customers are inert, not loyal (71% inertia vs 6% disloyal in one energy market); switching costs and
  relationship quality decide switching. [C | wieringa2007switching | Dutch utility] (F13)

**Whom to keep, and how to intervene**
- Long-lived customers are not automatically profitable: at one service firm about 40% of profitable customers were
  unlikely to buy again and almost as many loyal customers were unprofitable; loyal corporate clients paid 5-7%
  less. [C | reinartz2000longlife, reinartz2002mismanagement | 4 firms, same authors] (F08)
- 10-35% of cross-buying customers were unprofitable and caused 39-88% of customer losses. [C | shah2012crossbuying |
  5 firms] (F12)
- Targeting those most likely to churn is not the best use of a retention budget; targeting those whose behaviour an
  offer changes did better. [C | ascarza2018retentionfutility | two field experiments] (F06)
- Proactively recommending a cheaper, better plan *raised* churn (10% vs 6% in control) by waking inert customers.
  [C | ascarza2016perils | one large field experiment] (F16)
- No study tests onboarding directly. [C inference from bolton1998duration] (F15)

**Loyalty programmes** (full detail in `consumer-and-local-marketing`)
- Programmes raise behavioural loyalty on average; attitudinal loyalty is harder to move; design and industry
  matter. [A | belli2022loyalty | 429 effects, many member-vs-non-member] (consumer-and-local-marketing-F11)
- Light and moderate buyers changed behaviour most; heavy buyers claimed rewards without buying more.
  [C | liu2007loyalty | one convenience-store programme] (consumer-and-local-marketing-F13)
- People buy faster as they near a reward (goal gradient). [B | kivetz2006goalgradient, kopalle2012loyalty | café,
  hotel chain] (consumer-and-local-marketing-F15). Pre-stamped cards raised completion. [C | nunes2006endowed;
  the 34% vs 19% figures UNVERIFIED] (consumer-and-local-marketing-F16)

**Referral**
- Referred bank customers churned less (hazard about 18% lower; survival 82.0% vs 79.2% at 33 months) and were worth
  about 16-25% more over six years. [C | schmitt2011referral | one German bank, not randomised] (F09)
- Rewards raise referral, most to weak ties and for weaker brands; recipients discount rewarded referrals unless
  both sides are rewarded or the reward is symbolic. [C | ryu2007penny, verlegh2013receiver | lab, Western] (F10)
- Customers worth most as buyers are not the same as those worth most as referrers. [C | kumar2010referral | field
  experiments, 2 industries] (F11)

**Growth context**
- Loyalty differences between brands are small and follow size (double jeopardy). [B | ehrenberg1990doublejeopardy,
  graham2017doublejeopardy, romaniuk2021b2bdj | mostly FMCG panels, some B2B] (brand-growth-F02);
  "loyalty is the main growth lever" is a myth (brand-growth-M01, X). Loyalty strategies showed weak growth effects
  in IPA cases. [C | lombardo2020loyaltylie | secondary, sponsor-linked] (F14)

## How to apply it
"Why aren't customers coming back?" diagnostic [J, built on F01, F03, F06, F13]:
1. **Measure first:** repeat or renewal rate by month or cohort, not a feeling. Is it actually falling, or is new
   traffic just rising?
2. **Ask the leavers:** a short structured question with a few categories to lapsed customers (F01). Don't assume
   price.
3. **Check the core:** service failures and inconsistency are among the reasons switchers name (F01 lists reasons, not how often each occurs). Fix delivery before
   adding programmes.
4. **Check profitability:** which leavers matter (F08, F12)?
5. **Then pick a lever:** a programme (light buyers), a referral ask, a win-back offer, each tested against a
   holdout group that gets nothing (F06, F16).

Load the reference for the business type:
| Business | Load |
|---|---|
| Subscriptions, retainers, maintenance plans, B2B accounts, anything renewed | `references/recurring.md` |
| Cafés, restaurants, shops, salons, any repeat-visit local business | `references/local-repeat.md` |
| Designing a referral programme or a referral ask, any business | `references/referral.md` |

## Contradictions to explain
- **Programmes vs double jeopardy vs retention economics** (contradictions-a §3): programmes lift behavioural
  loyalty (A) but loyalty is not the growth lever in repertoire categories (B), and retained customers are not
  automatically profitable (C). Repertoire businesses: grow buyer numbers and use a programme to make light buyers
  come more often, measured against a control. Contractual businesses: churn and profit per customer are
  first-order. Never quote 5x or 25-95%.
- **Market orientation vs relationships in services** (contradictions-a §9): relationship marketing links more
  strongly to performance in services and B2B (b2b-sales-F07, A) while market orientation links more weakly in
  services (positioning-and-niche-F14, A). For service firms, client-by-client care is the better bet [J; neither
  tests the trade-off].
- **NPS** (contradictions-b §16): NPS's claimed superiority did not replicate (research-and-measurement-F16, B;
  M01, X); one brand-health NPS on all potential customers predicted growth for seven sportswear brands
  (research-and-measurement-F17, C). Small businesses: track repeat behaviour first (research-and-measurement-F18,
  D); NPS at most as one trend line.

## Common mistakes
- **Reading satisfaction scores as retention.** Intentions run far ahead of behaviour (F03, A: .65 vs .21). Track
  actual repeat.
- **Reading "hasn't left" as loyalty.** Most are inert (F13, C); a competitor or a reminder can move them.
- **Mass "we can save you money" or check-in campaigns.** Contact can wake inert customers and raise churn (F16, C).
  Test on a random subset with a no-contact control.
- **Spending the retention budget on the highest churn risks.** Target those an offer changes (F06, C).
- **Loyalty discounts for everyone who stayed long.** Many long-tenure customers are unprofitable or would stay
  anyway (F08, C; consumer-and-local-marketing-F13, C).
- **Judging a loyalty card by member vs non-member spend.** Members self-select (consumer-and-local-marketing-M01, X).
- **Under-promising on purpose to "delight".** No contrast effect found; higher expectations go with higher
  satisfaction (F04, A). Promise what you reliably deliver.
- **Counting on service recovery to build loyalty.** It doesn't lift repurchase or WOM (F05, A).
- **Quoting "5x cheaper to retain" or "5% retention = 25-95% profit."** Untraceable (M01, M02, X).
- **Cutting acquisition to "just retain".** Growth mostly comes from more buyers (F14, C; brand-growth-F02, B).

## When this doesn't apply
- Evidence is Western, B2C and from large service firms with databases (banks, telecoms, utilities, catalogues).
  Small and local firms, B2B retainers and Iran: no study found; transfers are J.
- Uplift targeting and referral-value models (F06, F11) need customer-level data and randomised tests; most small
  firms can only run simple holdout tests.
- Referral reward findings are lab-based and culture-specific norms were not studied (F10).

## Do not use
Full list: `ethics-and-dark-patterns`.
- **Fake "limited" referral deadlines or hidden reward terms.** Deceptive and a consumer-law risk. Disclose the
  reward to the recipient (F10).
- **Planned failures to stage a heroic recovery.** Doesn't lift repurchase or WOM (F05).
- **Obstructed cancellation as a retention tactic.** Legal and trust risk (bmo-F11).
- **Fake reviews or incentivised reviews presented as organic** to look loved: see `consumer-and-local-marketing`.
- **Quoting 5x or 25-95% as fact in pitches** (M01, M02).

## Where the evidence is thin
No study found on: onboarding (F15); B2B retainer and key-account retention; small and local businesses; Iranian
customers; referral culture in Iran ("referrals beat ads in Iran" is judgment only, market file). Most single
studies come from the same few research groups. Effect sizes for most meta-analyses were not seen.

## References
- `references/evidence.md`: every finding (F01-F16, M01-M02) with sizes and limits.
- `references/recurring.md`, `references/local-repeat.md`, `references/referral.md`: guidance by type.
- Loyalty programme detail: `consumer-and-local-marketing`. Offer and billing design: `business-models-and-offers`.
  Metrics and tests: `research-and-measurement`.
- Deep notes with verifier comments: `research/notes/retention-and-referral.md`;
  full citations: `research/sources.jsonl`.
