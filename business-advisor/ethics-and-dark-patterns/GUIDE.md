---
name: ethics-and-dark-patterns
description: "Persuasion vs deception: the canonical do-not-use list, plus dated law (EU, US, Iran) and platform rules on dark patterns, fake reviews, discounts, subscriptions and ads. Use for: is this legal, is this ethical, dark pattern, fake scarcity, can I use this tactic, cancellation flow. Persian: اخلاق در بازاریابی، الگوی فریبنده، تبلیغات گمراه‌کننده، قانون حمایت از مصرف‌کننده"
---

# Ethics and dark patterns

Answers whether a tactic is persuasion or deception, what the law and the ad platforms say about it (dated), and
what the honest alternative is. **This skill holds the canonical do-not-use list**; every other skill points here.
Grades: A meta-analysis or large replication · B several independent studies or large disclosed data, or an opened,
dated official text (for the fact it states) · C one study or lab/small sample, or a secondary report of an official
text · D framework, untested · X myth · J advisor judgment. Claim format: `[grade | source ids | context] (finding
id)`; ids without a domain prefix are `ethics-and-dark-patterns-Fnn`. Not legal advice: a lawyer in the target
country decides.

## Before you answer
If you came here without `business-advisor`, follow its first steps: identify the business, read its profile
(`context/businesses/<slug>.md`) and market file
(`context/markets/<market>.md`). This skill is general knowledge; one business's
rules never apply to another.

Facts that change the answer (ask for at most three that are missing):
1. **Where the buyers are:** EU, US, Iran or elsewhere. The law that applies follows the buyer, not only the seller.
2. **B2C or B2B:** nearly all rules and evidence are consumer-facing.
3. **Channel:** Meta (Instagram), TikTok, own website, messaging apps, marketplaces; each platform has its own rules.
4. **What the tactic touches:** a claim (stock, deadline, review, number), a price or fee, a default, a subscription or
   renewal, a sponsorship.

## What the evidence says
- **Dark patterns are common.** A crawl of about 11K shopping sites found 1,818 instances across 15 types, some sold
  as ready-made plugins; an EU sweep (Jan 2023) found 148 of 399 retail sites using at least one of three checked
  patterns (fake timers 42, steering 54, hidden information at least 70). [B | mathur2019darkpatterns,
  eu2023sweepdarkpatterns, eu2022behaviouralstudy | B2C retail, about 2018-2023] (F01). Prevalence is not proof of
  effectiveness or legality.
- **They raise one-shot acceptance.** In a US online experiment, acceptance of a sham add-on went from 11.3% (control)
  to 25.8% (mild) and 41.9% (aggressive); price ($2.99 vs $8.99 a month) made no significant difference. In a second
  study, hidden information, trick questions and obstruction worked best, while a "must act now" message did **not**
  raise purchase of a costly service. [C | luguri2021shining | US panel, sham product, one team] (F03)
- **Aggressive versions cause backlash** (anger in comments 12.8% vs 5.7% control; 65 vs 9 dropouts); mild ones
  mostly did not, but still lowered perceived freedom to refuse. Backlash was short-term affect, not measured churn.
  [C | luguri2021shining] (F04)
- **No source measures long-run revenue, refunds, churn or brand trust** for real businesses using them. "Dark
  patterns always increase revenue" is a myth; the narrow truth is a short-run lab lift. [X] (M01)
- **Regulators target the tactics whether or not they convert,** so a lift can still bring refunds, penalties and
  platform bans. [C | luguri2021shining, ftc2022darkpatterns, eu2023sweepdarkpatterns | US, EU] (F05)
- **Fake timers and fake scarcity are a legal risk,** not "just marketing": the FTC lists fake countdown timers, the
  EU sweep flagged them, and the EU Digital Fairness Act proposal would blacklist false availability claims. [X for
  the popular claim] (M02)
- **Taxonomy:** nagging, obstruction, sneaking, interface interference, forced action. No single agreed definition
  exists. [C | gray2018darkpatterns, mathur2021whatmakes] (F02)
- **The ethical line:** manipulation is influence that does not sufficiently engage a person's capacity for reflective
  choice. [D | sunstein2016manipulation] (F15)
- **Law, dated** (details and grades in `references/law-by-region.md`, last_verified 2026-11-26):
  - **US:** fake and bought reviews and fake followers banned since 21 Oct 2024 (F07, B). Paid links must be
    disclosed (F08, B). The 2024 click-to-cancel rule was vacated in July 2025 and is not in force; ROSCA's
    disclosure, consent and simple-cancellation duties still apply (F09, B).
  - **EU:** an announced discount is measured against the lowest price of the previous 30 days; consent to an extra
    payment cannot be inferred from a pre-ticked box (F11, B). A Digital Fairness Act blacklisting ten dark patterns
    was proposed on 11 Nov 2026 and is not yet law (F12, B for what the proposal says).
  - **Iran:** consumer and e-commerce laws ban misleading advertising, forced bundling and hidden pre-contract
    information, and give at least seven working days to withdraw from distance sales. [C | iran1388consumerlaw,
    iran1382ecommerce | read on legal-text sites, not the gazette] (F14)
  - **Platforms:** Meta bans deceptive pricing and fake engagement networks; TikTok bans exaggerated results,
    ad/landing price mismatch and misleading before-and-after claims (F13, B for pages as read).

## How to apply it
**The 60-second check** for any tactic [D/J, from F15 and the symmetry rule]:
1. **Would the customer still choose it if they saw exactly what you did and why?** If not, don't use it (F15).
2. **Is every claim true, current and provable?** Stock, deadline, numbers, reviews, "was" prices, results.
3. **Is leaving, refusing or changing as easy as joining, accepting or starting?** (ROSCA, DSA Art. 25(3), DFA
   proposal; symmetry rule, D)
If all three pass, it is persuasion and the other skills decide whether it works. If one fails, use the honest version
in the table below.

| Task | Load |
|---|---|
| Is this legal in market X? Dates, articles, platform rules | `references/law-by-region.md` |
| Audit a funnel, checkout, signup or cancellation flow | `references/audit.md` |
| A finding not summarised here, or its limits | `references/evidence.md` |

## Do-not-use list (canonical)
Why it matters even where enforcement is weak: legal exposure (L), platform bans (P), and lost trust (T). Trust is
costliest in small, referral-driven markets where one exposed trick travels by word of mouth [J; no study measures
it]. Long-run revenue effects are unmeasured (M01).

| Tactic | Why it deceives | Risk | Honest alternative |
|---|---|---|---|
| Fake scarcity, fake low stock, "only 2 left" | Invents a fact about availability | L: FTC deception (F06), DFA blacklist proposal (F12), Iran Consumer Law Art. 7 and E-Commerce Art. 50 (F14). T | Real stock, real production limits, real dates |
| Fake countdown timers, false "price goes up tomorrow" | No real deadline, or it resets | L: FTC 2022 report (F06), EU sweep flagged 42 sites (F01); urgency didn't even raise purchases in the one test (F03) | A real deadline that ends, stated as a date. In high inflation a true "new prices from date X" is honest |
| Invented reviews, testimonials, numbers or cases; reviews bought or rewarded only if positive; suppressed bad reviews | False statements of experience | L: US reviews rule since 21 Oct 2024 (F07), EU Omnibus (F11), Iran Art. 7/50 (F14). T | Ask every customer; publish all reviews; show real counts; disclose free products |
| Fake social-proof notifications, bought followers, likes or views | Fabricated popularity | L: US rule on fake indicators (F07), DFA "popularity claims" (F12). P: Meta inauthentic behaviour (F13) | Show real recent orders or nothing; grow real audience |
| Fake "was" prices, inflated reference prices, permanent "sale" | Invents a saving | L: EU 30-day lowest-price rule (F11), Iran Art. 7/50 (F14). P: Meta deceptive pricing (F13). See pricing-F36 | A real prior price, or a real higher option |
| Hidden costs, drip pricing, fees revealed at checkout | Total price shown late | L: US fees rule for tickets and lodging, general deception elsewhere (F10); Iran E-Commerce pre-contract cost disclosure (F14). See pricing-F11 | The all-in price up front |
| Shrinking pack or portion to hide a price rise | Hides a price change | Deception concern (pricing-F22). T | State the rise and its cost reason |
| Confirmshaming ("No, I don't want to save money") | Guilt wording on the decline option | Gray "interface interference" (F02); DFA blacklist item 56 (F12) | Neutral "No thanks" |
| Interface interference: refusal, price or renewal terms styled to be missed | Hides information by design | L: DSA Art. 25 (F11); DFA items on less prominent price and renewal terms (F12) | Equal visual weight for yes and no; terms next to the button |
| Roach motel, forced continuity, surprise renewals, hidden subscription terms | Easy to join, hard to leave | L: ROSCA and FTC cases (F09); DSA Art. 25(3) (F11); DFA item 62 and cancellation option (F12); EU sweep found 23 sites hiding subscription terms (F01) | Cancel in the channel you sold in; reminder before renewal and before a trial converts |
| Sneak into basket, pre-ticked paid add-ons | Charges without an active choice | L: EU CRD Art. 22, refund if consent inferred from a default (F11); FTC report on cart additions (F06); Iran forced bundling Art. 3 (F14) | Unticked opt-in; pre-select only among options the buyer is already choosing |
| Disguised ads, undisclosed sponsorship or gifting | Hides who benefits | L: US Endorsement Guides (F08), Iran E-Commerce Art. 53 (F14), DFA influencer labels (F12) | Label "ad" or "paid partnership" plainly |
| Nagging | Repeated prompts wear down refusal | L: DSA Art. 25(3) (F11); DFA item 58 (F12) | Ask once; remember the answer |
| Trick questions, double negatives, false "no other option" | Refusal looks like consent | Worked best in the experiment (F03); DFA item 59 and "no other option" (F12) | Plain yes/no wording; show the real options |
| Bait-and-switch, ad and landing page mismatch | Advertises one thing, delivers another | P: Meta and TikTok rules (F13); L: Iran Art. 7/50 (F14) | Ad and page match on price, offer and result |
| Guaranteed results, misleading before-and-after | Promises an outcome nobody can guarantee | P: TikTok bans exaggerated results and misleading before-and-after; Meta bans guaranteed investment returns (F13) | Real, typical results with conditions stated |
| Fake trust badges, invented awards, certifications or "as seen in" | False credibility signal | Works on stated trust (visual-identity-F14), which is why it tempts. L/P/T | Real address, named people, marks genuinely held (in Iran eNAMAD where held, market-iran-F18) |

**Not deceptive, but a trust risk:** surge pricing on a shortage or a customer's lock-in is judged unfair
(pricing-F35, C). Tie rises to stated costs.

When an owner asks for one of these: don't offer it, explain the risk in one or two lines, and offer the honest
version. Say plainly that conversion data do not show these tactics are free of cost (M01).

## Contradictions to explain
- **Scarcity and urgency** (contradictions-b §1): scarcity cues raise stated intention (B, about d = 0.3, an upper
  bound) but bare urgency did not raise purchase of a costly service (C). Real, verifiable scarcity is information and
  can help, most for lesser-known brands; fake scarcity is out everywhere.
- **Defaults** (contradictions-b §2): defaults among options the buyer is already choosing are the best-supported
  nudge (persuasion-science-F09, A); defaults that add a charge are banned in the EU (F11) and restricted in Iran (F14).
  Pre-select the option that serves most buyers; never pre-tick anything that adds money.
- **Sponsorship disclosure** (contradictions-b §11): disclosure lowers credibility somewhat (content-and-social-F13,
  A), but law decides, not the effect size. Always disclose.
- **Price insensitivity under pressure** (contradictions-b §15): in the dark-pattern experiment tripling the price
  changed nothing (F03, C). If conversion seems not to care about price, check whether the flow pushes rather than
  persuades; the cost may show up later as regret, refunds or churn [J].

## Common mistakes
- **"Competitors do it, so it's safe."** Prevalence says nothing about legality; these are exactly what regulators
  sweep for (F01, B; F05, C).
- **"It converts, so it's worth it."** One-shot lifts are real (F03, C); long-run costs are unmeasured (M01, X) and
  legal exposure exists regardless (F05).
- **Treating a fake deadline as harmless.** Legal risk (M02, X) and it didn't even work in the one test (F03).
- **Assuming the US click-to-cancel rule is in force,** or that its vacatur makes hard cancellation legal. Neither:
  ROSCA still applies (F09, B).
- **Pre-ticking a paid extra because "defaults work".** Defaults work among chosen options; extra charges need active
  consent in the EU (F11, B).
- **Rewarding only positive reviews.** Incentives conditioned on sentiment are banned in the US (F07, B).
- **Asking only happy customers ("review gating").** Not banned as such, but the FTC Endorsement Guides call selective
  solicitation problematic (F08, B) and it skews what buyers see. Ask every customer the same way.
- **Quoting an Iranian article number or fine as certain.** Read from secondary legal sites; UNVERIFIED against the
  gazette (F14, C).
- **Citing a platform rule from memory.** Pages change; re-check the page and date (F13).

## When this doesn't apply
- The evidence on effects is one US research team with sham products (F03, F04); it does not show what happens to a
  real small business over months.
- B2B: almost no rules or evidence; the 2026 FTC notice only asks whether to cover B2B subscriptions (F09). Consumer
  laws (EU Consumer Rights Directive, Iran's Consumer Protection Law) protect consumers, so they generally do not
  cover business buyers. Honesty still applies; the legal exposure is less mapped.
- Markets outside the EU, US and Iran: no law was checked here. Say so and point to a local lawyer.

## Where the evidence is thin
Long-run revenue, churn, refunds and brand trust effects of dark patterns (none); enforcement against small sellers
(none documented); Iran: no behavioural or enforcement evidence, laws read only from secondary sites, no check of
Ministry of Culture ad rules or of rules on fake timers or reviews specifically; B2B (none); Meta's personal-attributes
and branded-content rules (pages not opened).

## References
- `references/law-by-region.md`: US, EU, Iran and platform rules with dates, grades and last_verified.
- `references/audit.md`: step-by-step audit of a funnel, checkout, signup or cancellation flow.
- `references/evidence.md`: every finding (F01-F15, M01-M02) with sizes and limits.
- Deep notes with verifier comments: `research/notes/ethics-and-dark-patterns.md`;
  full citations: `research/sources.jsonl`.
