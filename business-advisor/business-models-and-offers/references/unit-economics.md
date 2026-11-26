# Unit economics: LTV, CAC, payback, churn

For "is this model viable?", "what can I spend to get a customer?", "what is a customer worth?". Honest summary:
the well-known benchmarks are practitioner guidelines (F15, D; M04, X), and the LTV research needs more customers and
history than most small firms have (F13).

## What the evidence says
- **Retention dominates value in customer-based firms:** in a five-firm model, 1% better retention raised value
  about 5%, against 1% for margin and 0.1% for acquisition cost. [C | gupta2004valuing, gupta2006modeling] (F12)
- **One average churn rate misleads:** cohort retention rises over time as poor-fit customers leave, so a single
  rate understates the value of the remaining base. [C | fader2010customer] (F13)
- **Tenure is not profit:** long-life customers were not necessarily profitable in a noncontractual retailer.
  [C | reinartz2000longlife] (F14). Loyal corporate clients paid 5-7% less than newer ones
  (retention-and-referral-F08, C).
- **LTV:CAC > 3 and payback < 12 months** come from one SaaS practitioner who calls them "only guidelines".
  [D | skok2013saas] (F15)
- "5x cheaper to retain" and "5% more retention = 25-95% more profit" are untraceable (retention-and-referral-M01,
  M02, X).

## Simple, honest calculations [J: arithmetic, not evidence]
- **Contribution per customer per period** = revenue − direct costs − cost to serve (support hours × hourly cost,
  materials, fees).
- **Payback (months)** = acquisition cost per customer ÷ monthly contribution per customer. Use the real cost of
  getting a customer: ad spend, sales time, free work, discounts.
- **Expected lifetime (periods)** ≈ 1 ÷ churn rate per period, if churn is roughly constant. Because early churn is
  heavier (F13), month-one churn overstates later churn: compute it per cohort once you have a few cohorts.
- **LTV** ≈ contribution per period × expected lifetime. With fewer than about 30-50 customers, give a range (low,
  likely, high), not a point [J].
- **Cash test:** can the business fund the payback period for the number of customers it plans to add? If payback is
  9 months and you add 10 customers a month, you are funding 90 customer-months of acquisition before they repay.

## How to use it
- Recurring models: track churn by cohort and contribution per customer first (F12, F13).
- One-off models (cafés, shops, projects): use repeat rate and gross margin per order; "LTV" mostly means "how often do
  they come back" (`retention-and-referral`).
- High inflation: compute in real terms or re-price often; a 12-month payback at 4% monthly inflation loses a lot of
  value in nominal contracts (`pricing/references/inflation.md`) [J].
- Use any ratio as a sanity check, not a target (F15).

## Mistakes
- Treating LTV:CAC 3 as proof the model works (M04).
- LTV from tenure alone, ignoring cost to serve (F14).
- Extrapolating first-month churn forever (F13).
- Leaving free work, discounts or the founder's sales time out of CAC [J].
