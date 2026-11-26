---
name: business-models-and-offers
description: "Evidence-graded business models and offers: packages, guarantees, free vs paid, subscriptions vs projects, retainers, adding services to products, unit economics (LTV, CAC, payback). Use for: is this a good offer, should I give it free, business model, package my service. Persian: مدل کسب‌وکار، پیشنهاد فروش، آفر، پکیج، گارانتی، اشتراک"
---

# Business models and offers

Answers how to structure what a business sells and how it gets paid: one-off vs recurring, free entry vs paid,
packages, guarantees, adding services to a product, and which unit-economics numbers to trust. Grades: A
meta-analysis or large replication · B several independent studies or large disclosed data · C one study or
lab/small sample · D framework, untested · X myth · J advisor judgment. Claim format:
`[grade | source ids | context] (finding id)`; ids without a domain prefix are `bmo-Fnn`.

## Before you answer
If you came here without `business-advisor`, follow its first steps: identify the business, read its profile
(`context/businesses/<slug>.md`) and market file
(`context/markets/<market>.md`). This skill is general knowledge; one business's
rules never apply to another.

Facts that change an offer or model answer (ask for at most three that are missing):
1. **How money comes in:** one-off sale, project, subscription, retainer, usage; B2C or B2B.
2. **Cost to serve and cash:** margin per customer or job, support load, and how long the business can wait for
   cash (payback matters more than ratios when cash is tight).
3. **How risky the purchase feels:** new or unknown seller, unfamiliar category, high ticket. Risk reducers help
   most here.
4. **Customer count and history:** a few dozen clients or thousands; months of data or none. It decides whether
   LTV and churn models mean anything.
5. **Is there a free entry** (free build, trial, sample, free tier), and what happens after it.

## What the evidence says
**Recurring fees and billing**
- Customers often choose a flat fee even when paying per use would be cheaper (46-48% showed a flat-rate bias vs
  6-9% the reverse at one ISP; 80% of gym monthly members would have done better per visit), and this did not raise
  churn. Part of the revenue comes from under-users. [B | lambrecht2006paying, dellavigna2006gym | B2C ISP, US gyms]
  (F01)
- Monthly auto-renewing members were about 17% (relative; about 6.6 points on a 39.8% base) more likely to still be
  enrolled at month 14-15 than annual members, largely through slow cancelling (2.3 months from last visit to
  cancel). Not a sign of satisfaction. [C | dellavigna2006gym | 3 US gyms, ~2000] (F02)
- The pull of a prepayment fades with time, so a yearly fee feels largest at renewal. [C | gourville1998payment |
  B2C lab] (F03)
- Plan length changed which levers worked: promotions for new monthly subscriptions, email and search referrals for
  yearly. [C | pauwels2008free | one US content site] (F04)
- In a valuation of five public firms, 1% better retention raised value about 5%, against 1% for margin and 0.1%
  for acquisition cost. [C | gupta2004valuing, gupta2006modeling | model, large firms] (F12)
- Cohort retention rises over time as weak-fit customers leave, so one average churn rate misstates LTV.
  [C | fader2010customer | contractual] (F13). Long-lived customers are not automatically profitable.
  [C | reinartz2000longlife | US catalogue, noncontractual] (F14)

**Free and paid**
- A zero price shifts choice far more than the price difference implies (lab; Swedish drug copays: non-cheapest
  choices fell 12-13%). [B for the choice shift | shampanier2007zero, ching2021zeroprice] (F06)
- Paying did not make people use a product more (two field RCTs); free bed nets were used as much as paid ones (one
  RCT, imprecise); uptake fell 75% from $0 to $0.75. Whether price screens out low-need buyers is contested.
  [B no sunk-cost effect; C free use | cohen2010free, ashraf2010higher | Kenya, Zambia, health goods] (F07)
- Making a formerly free offer paid cost free users and referral traffic. [C | pauwels2008free] (F05)
- Adding a second paid version lifted sales of the existing paid product in a freemium field test.
  [C | gu2018freemium | online books] (F08)

**Adding services to a product**
- Service strategy has a small positive average association with performance (r = 0.179, I² 96%); measured as
  service share of revenue it is not significant. [A for "small, heterogeneous, not causal" | wang2018servitization,
  faramarzi2023servitization | mostly B2B manufacturers] (F09)
- Firm value stayed flat or fell until services reached about 20-30% of sales in large listed manufacturers; in
  software, margins fell until services were a majority. [B | fang2008service, suarez2013services,
  benedettini2015servitized | large firms] (F10)

**Risk reducers**
- Guarantees: little research on their return; announcing one did not raise firm value, while specific or
  automatically invoked ones did better. [C | hogreve2008twenty, meyer2013guarantees | investor reaction] (F16)
- A guarantee helped a merely good provider much more than an outstanding one. [C | wirtz2000reputation | hotel
  scenario] (F17)
- Warranties signal quality only under some conditions, and only if they are costly to fake. [C |
  boulding1993warranties, kirmani2000nopain | lab] (F18). Returns are not necessarily bad for future buying.
  [C | petersen2009returns | one US retailer] (F19)

**Options, cancellation, benchmarks**
- Choice overload is conditional: it appears with complex sets, hard tasks, unsure buyers and effort-minimising
  goals. [A for "conditional and variable" | chernev2015overload, mcshane2018choiceoverload | mostly lab] (F20)
- Dark patterns more than doubled (mild) or roughly quadrupled (aggressive) sign-ups; aggressive ones caused
  backlash. [C | luguri2021shining | US online experiments] (F11). US status as of 2026-11-26: the 2024
  click-to-cancel amendment was vacated (8 Jul 2025), the pre-2024 negative-option rule was restored (12 Feb 2026),
  an advance notice of new rulemaking followed (13 Mar 2026), no rule since. [B for the dated fact |
  ftc2026negativeoption, ftc2026conformingrule, ftc2026negoptionanprm, ftc2026negoptionpra | last_verified
  2026-11-26] (F11)
- LTV:CAC above 3 and payback under 12 months are a SaaS practitioner's guidelines, not tested thresholds.
  [D | skok2013saas] (F15, M04)

## How to apply it
Diagnose a weak offer with this checklist [D: value equation as widely summarised from hormozi2021offers, wording
not verified; links to evidence in brackets]:
1. **Outcome:** is the result the buyer wants stated in their terms?
2. **Believability:** what makes it likely to work for them? (proof, references, a specific guarantee: F16-F18)
3. **Time to result:** how soon do they see something?
4. **Effort and risk:** what must they do or risk? (fewer, clearer packages for unsure buyers: F20)
5. **Price and payment form:** flat vs metered, monthly vs yearly, free entry (F01-F07; `pricing`).

Load the reference for the situation:
| Situation | Load |
|---|---|
| Subscriptions, memberships, retainers, maintenance or care plans, free-entry-then-paid models | `references/recurring.md` |
| A product firm (manufacturer, shop, print farm) adding services, warranties or returns policy | `references/product-firms.md` |
| Building or fixing an offer: packages, guarantees, risk reversal, bonuses | `references/offer-design.md` |
| LTV, CAC, payback, churn maths, "is this model viable" | `references/unit-economics.md` |

## Contradictions to explain
- **Loyalty and retention economics** (contradictions-a §3): retention value is large in contractual businesses
  (F12, C), yet loyalty is not the growth lever in repertoire categories (brand-growth-F02, B) and long-lived
  customers are not automatically profitable (F14, C). Contractual and recurring models: track churn and profit per
  customer. Repertoire categories: grow buyer numbers.
- **Pure vs hybrid strategy** (contradictions-a §5): Porter's "pick one" is unsettled (positioning-and-niche-F01, A
  for "unsettled"); pure never did worse in one study (positioning-and-niche-F21, C), hybrids with low cost won in
  another (positioning-and-niche-F02, C). Have one clear main reason to choose you, and keep price, product and
  service good enough not to lose the sale [J].
- **More options or fewer** (contradictions-b §6): fewer, clearer packages with one recommended for novices and
  complex offers (F20, A conditional); decoys only possibly for numeric side-by-side comparisons
  (pricing-F07, B); don't cut a range regulars use.

## Common mistakes
- **"People only value what they pay for, so never give anything free."** Not supported as a mechanism (M01, X;
  F07, B). The real risk of free is poor-fit takers; qualify them directly.
- **Assuming yearly-only plans retain better.** One dataset shows monthly auto-renew kept members longer (F02, C).
  Offer both and track usage, not just renewals.
- **Reading auto-renew retention as satisfaction.** Much of it is inertia (F01 B, F02 C); it turns into churn and
  complaints once people notice.
- **Planning on "LTV:CAC > 3" or "payback < 12 months" as proven targets** (F15 D, M04 X). Compute simple payback
  from real margins and your own cash limits.
- **One average churn number for LTV** (F13, C). Look at cohorts; with few clients give LTV as a range.
- **Treating long tenure as profit** (F14 C, M02 X). Check margin and support cost per customer.
- **A blanket "100% money back, no questions" because gurus say so** (M03, X as a rule). Specific, easy-to-claim,
  affordable guarantees are the better-supported design (F16, C).
- **A product firm adding services and expecting quick profit.** Expect a dip until services reach scale (F10, B,
  large firms); plan cash for it.
- **Ten packages "to give choice".** Overload risk rises with complex offers and unsure buyers (F20, A conditional).
- **Hiding cancellation to protect revenue.** Legal and trust risk (F11); see Do not use.

## When this doesn't apply
- Behavioural findings (F01-F08, F11, F20) are almost all B2C consumers; B2B buyers have procurement and budget
  logic none of these test.
- Servitization numbers (F09, F10) come from large listed manufacturers and stock-market value. Do not quote
  "20-30% of sales" to a small firm.
- Free-vs-paid use evidence (F07) is about cheap health goods for low-income households, not business services.
- Small firms, service studios, agencies and Iranian businesses: no study at all; everything is J or D.

## Do not use
Full list: `ethics-and-dark-patterns`.
- **Obstructed cancellation, hidden terms, trick questions** to hold subscribers: raise sign-ups but cause regret and
  backlash (F11, C); legal risk under rules that still apply (ROSCA, state auto-renewal laws in the US; EU and
  Iranian rules not checked here). Honest version: cancel as easily as sign-up, a reminder before renewal, a pause
  option, a value summary.
- **Fake or vague guarantees** that are impractical to claim: they destroy the signal that makes guarantees work
  (F18, F16). Honest version: a specific, narrow promise you will honour.
- **Quoting "5x cheaper to retain", "25-95% profit" or "LTV:CAC 3" as facts** in pitches (retention-and-referral-M01,
  M02; M04).
- **Auto-renewal without clear notice**, pre-ticked paid add-ons, drip fees: see `pricing` and ethics.

## Where the evidence is thin
No evidence found on: retainer vs project billing for agencies and studios (F23); productised services (F22);
free-build-plus-recurring-fee models (F21); usage-based pricing for services; lock-in and "rent" perception of
subscriptions; marketplace economics for small firms; CLV methods for businesses with a few dozen clients (F13);
anything on Iranian SMEs. Only non-Western evidence: Kenyan and Zambian health-product trials (F07).

## References
- `references/evidence.md`: every finding (F01-F23, M01-M04) with sizes and limits.
- `references/recurring.md`, `references/product-firms.md`, `references/offer-design.md`,
  `references/unit-economics.md`: guidance by situation (table above).
- Pricing levels and price rises: `pricing`. Keeping customers: `retention-and-referral`.
- Deep notes with verifier comments: `research/notes/business-models-and-offers.md`;
  full citations: `research/sources.jsonl`.
