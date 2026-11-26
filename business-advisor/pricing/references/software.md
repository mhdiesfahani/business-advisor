# Pricing software, subscriptions, memberships and tiers

Also covers recurring service plans sold like software (website plans, maintenance plans, memberships). Honest
summary: **no field evidence on annual vs monthly billing, tier-page layouts, or freemium conversion benchmarks**
(F16, F17, F33). What exists is mechanism evidence.

## What the evidence says
- **Flat fees beat metered on adoption** without raising churn; much of the revenue comes from under-users.
  [B | lambrecht2006paying, dellavigna2006gym | B2C ISP, gyms] (bmo-F01)
- **Monthly auto-renewing kept gym members enrolled longer than annual** (about 17% relative, mostly slow
  cancelling). [C | dellavigna2006gym | 3 US gyms, ~2000] (bmo-F02). Auto-renewal retention is not satisfaction.
- **Prepaid value fades:** the pull of a payment weakens with time, so annual prepaid value feels smallest at renewal.
  [C | gourville1998payment, soman2001decoupling] (bmo-F03, F27)
- **Plan length changes which levers work** (one content provider). See bmo-F04 in `business-models-and-offers`.
- **Freemium:** free-tier habits can raise conversion but also anchor people in free use; premium-side habits support
  conversion and retention. [C | kreimer2026freemium | one B2C subscription] (F16). Adding a second paid version
  lifted sales of the existing paid product in one randomised field test (bmo-F08).
- **Moving free to paid costs reach**, and that loss has to be priced in (bmo-F05).
- **Tiers and the middle option:** middle options gain share in lab work, but least when options trade price against
  quality, which is what tier pages do; meta-analyses disagree. [B | neumann2016extremeness, cai2026contexteffects]
  (F32). Decoys only possibly work when plans are compared on numbers side by side. [B | yang2014moreevidence] (F07)
- **Zero price:** free attracts far more than a tiny price when trying it costs little (F09, B).
- **LTV:** a single average retention rate misleads lifetime value for subscriptions (bmo-F13); "LTV:CAC above 3" is a
  rule of thumb, not a tested threshold (bmo-F15, bmo-M04).

## Practical guidance [J unless graded]
1. **Plans:** two or three, clearly different by who they are for, one marked as recommended. Name the buyer
   ("for a single shop", "for a chain"), not just the feature count.
2. **Billing period:** offer monthly and annual. Annual helps cash flow; monthly may retain as well or better
   (bmo-F02, C). Never quote an industry "annual uplift".
3. **Annual and prepaid plans:** report the value delivered during the year (usage, results), because prepaid value
   fades by renewal (bmo-F03, C).
4. **Usage limits** (messages, articles, seats): set them so most customers never hit them; the flat-fee feeling is
   part of what they buy (bmo-F01, B).
5. **Free tier or trial:** make the free experience build a habit that points at the paid benefit (F16, C). If free
   use is a complete substitute, conversion suffers.
6. **Cancellation:** as easy as sign-up. Friction signs up more people but is a legal and trust risk (bmo-F11;
   `ethics-and-dark-patterns`).
7. **Measure:** cohort retention by start month and plan, not one average churn number (bmo-F13).

## Testing
Plan and price tests need volume. With fewer than a few thousand relevant visitors a month, compare whole offers over
time with a written decision rule, or ask for commitments, rather than A/B test page details
(research-and-measurement-F11, C).
