# Cross-domain contradictions: psychology and execution cluster
_Verifier V8b. Compiled 2026-11-26. Domains: persuasion-science, copywriting, pricing, content-and-social,
visual-identity, naming, ethics-and-dark-patterns, research-and-measurement (with pointers into
brand-vs-activation, business-models-and-offers, consumer-and-local-marketing and market-iran where they touch
the same phenomenon). Finding ids refer to `research/notes/<domain>.md`; grades are the grades now in those notes
(after V1-V7 and the V8b fixes listed in `research/verification/V8b.md`)._

**How to read this.** Each section gives the two sides with finding ids and grades, why they differ, which side
tends to win for which kind of business, and one line of advisor guidance. "Which wins" statements are labelled
**evidence (grade)** when a graded finding supports them and **judgment** when they are V8b's reasoning from the
findings. Almost everything here is Western, B2C and lab-heavy; for Iran, B2B, services and small local firms the
honest default is "untested", and most "which wins" lines for those groups are judgment.

## Contents
1. [Scarcity and urgency](#1-scarcity-and-urgency)
2. [Defaults and pre-selected options](#2-defaults-and-pre-selected-options)
3. [Anchoring and reference prices](#3-anchoring-and-reference-prices)
4. [Framing: message valence vs price-change framing](#4-framing-message-valence-vs-price-change-framing)
5. [Price endings: charm, left digit, precise vs round](#5-price-endings-charm-left-digit-precise-vs-round)
6. [Choice overload vs decoys, compromise and tiers](#6-choice-overload-vs-decoys-compromise-and-tiers)
7. [Fluency vs distinctiveness (names, logos, type)](#7-fluency-vs-distinctiveness-names-logos-type)
8. [Emotional vs rational appeals](#8-emotional-vs-rational-appeals)
9. [Negativity: clicks vs shares](#9-negativity-clicks-vs-shares)
10. [Social proof: norms, reviews, UGC, "bandwagon"](#10-social-proof-norms-reviews-ugc-bandwagon)
11. [Sponsorship disclosure](#11-sponsorship-disclosure)
12. [Repetition: truth effect vs wear-out](#12-repetition-truth-effect-vs-wear-out)
13. [Stated intention vs real behaviour (an evidence-base contradiction)](#13-stated-intention-vs-real-behaviour)
14. ["Test it" vs statistical power](#14-test-it-vs-statistical-power)
15. [Does price matter under interface pressure?](#15-does-price-matter-under-interface-pressure)
16. [NPS](#16-nps)
17. [Cross-cutting pattern: who is most moved by cues](#17-cross-cutting-pattern-who-is-most-moved-by-cues)
18. [Checked and consistent (no contradiction found)](#18-checked-and-consistent)

---

## 1. Scarcity and urgency
- **Topic:** Do "limited stock" and "act now / deadline" cues increase buying?
- **Side 1:** persuasion-science-F07 (**B** for stated intention): two meta-analyses, Barton et al. δ=0.31 (k=193) and Ladeira et al. d=0.28; time-based cues 0.34-0.40; only 24 of Barton's effect sizes measured behaviour; weak bias checks, so d≈0.3 is an upper bound. persuasion-science-M07 (**X** for "scarcity always works").
- **Side 2:** ethics-and-dark-patterns-F03 (**C**): Luguri & Strahilevitz Study 2, a census-weighted US sample making a consequential sign-up choice, found a "must act now" message did **not** raise purchase of a costly service, while hidden information, trick questions and obstruction did. ethics-and-dark-patterns-M02 (**X**): fake timers/scarcity are a legal risk (FTC 2022 report, EU sweep, DFA proposal: F06, F11, F12; Iran F14).
- **Why they differ:** (a) outcome: stated intention in student vignettes vs an actual (sham-product) sign-up; (b) cue content: the meta-analyses mostly test *supply* or *deadline* information about an attractive product, Luguri tests a bare pressure message on a dubious costly service; (c) bias correction: the scarcity meta-analyses have none of the modern kind, and nudge-type effects shrank sharply when corrected (persuasion-science-F14, **A**).
- **Which wins for whom:** Real, verifiable scarcity (a sold-out batch, a fixed event date) is information and plausibly helps, most for *experiences* (supply-based cue strongest, F07 planned contrast) and for *lesser-known brands* (intention effect about twice as large, F07) — **evidence (B, intention only)**. Bare urgency wording on a *costly service* probably does little — **evidence (C, one study)**. For B2B, no evidence; committee buying and longer cycles make a pressure message less plausible — **judgment**. For Iran, misleading-advertising law applies (ethics-and-dark-patterns-F14, **D**); in high inflation, "price goes up on date X" is often simply true and is honest scarcity — **judgment** (pricing-F19/F20 show frequent price changes, **B/C**).
- **Advisor guidance:** State real limits and real dates plainly; never fake them; do not expect urgency wording alone to sell an expensive service.

## 2. Defaults and pre-selected options
- **Topic:** Should a business pre-select options?
- **Side 1:** persuasion-science-F09 (**A**): defaults shift choices, d=0.68 (58 studies), consumer settings larger; Maier's bias-corrected "structure" estimate 0.12 with wide interval. Original practical line recommended a "pre-ticked plan". business-models-and-offers-F04 suggests a yearly plan as "the committed default" (**C**, one provider).
- **Side 2:** ethics-and-dark-patterns Do-not-use list: "sneak-into-basket / preselected add-ons" is a dark pattern (FTC report, DFA proposal: F06, F12, **D**). EU Directive 2011/83/EU Art. 22 (added to ethics-and-dark-patterns-F11 by V8b, **D**, official): consent to any extra payment cannot be inferred from a default the consumer must untick; the consumer can reclaim it. persuasion-science's own Do-not-use list already excluded "hidden pre-ticked extras".
- **Why they differ:** Same mechanism, different object. Defaults *among options the buyer is already choosing* (plan A vs plan B, tip level, delivery speed) vs defaults that *add a charge* the buyer did not ask for. The meta-analysis does not separate them; the law does.
- **Which wins for whom:** For choosing between alternatives, defaults are the best-supported nudge — **evidence (A, with bias uncertainty)**. For extra paid items, the ethics/legal side wins everywhere selling to EU consumers — **evidence (D, legal text)** — and in Iran forced bundling is restricted (ethics-and-dark-patterns-F14, **D**). Subscriptions: an auto-renew default is lawful only with clear disclosure and easy exit (ethics-and-dark-patterns F09/F11; V8a owns the current US status). B2B: untested — **judgment:** defaults in quotes (pre-filled scope options) are common and acceptable if visible.
- **Advisor guidance:** Pre-select the option that serves most buyers among choices they are making anyway; never pre-tick anything that adds money. (persuasion-science-F09 rewritten accordingly.)

## 3. Anchoring and reference prices
- **Topic:** Does showing a higher number first raise what people pay?
- **Side 1:** persuasion-science-F13 (**A**): anchoring on numeric estimates is large (Many Labs d≈1.2-2.4; Schley & Weingarten large after bias correction); practical line called a genuine reference price "well grounded".
- **Side 2:** pricing-F36 (**A** for "moderate, heterogeneous, smaller than first reported"): WTP anchoring r=0.267, random anchors r=0.205, I²=88%, an upper bound; a large replication of a famous WTP-anchoring study failed (Maniadis et al.). The meta-analysis is about arbitrary or given numbers, not list or "was" prices. pricing-F24 (**C**, figures UNVERIFIED): loyal customers who later saw lower prices ordered less, so a visible reference price can also hurt. Legal side: EU "was" price = lowest price of the previous 30 days (ethics-and-dark-patterns-F11, **D**).
- **Why they differ:** Trivia-estimate anchoring (huge) and valuation anchoring (moderate) are different outcomes; and an arbitrary anchor carries no information, while a real list price or a premium tier does, so the lab effect is neither the floor nor the ceiling for real reference prices.
- **Which wins for whom:** For pricing advice, pricing-F36's "moderate and uncertain" wins — **evidence (A)**. Likely strongest where buyers lack price knowledge: new categories, one-off services, B2B custom quotes — **judgment** (pricing-F36 marks this as inference). Established businesses with repeat customers face the downside in pricing-F24 — **evidence (C)**. Iran: under high inflation, old reference prices go stale within weeks, so "was" prices mislead quickly — **judgment** from pricing-F19/F20 and market-iran inflation findings.
- **Advisor guidance:** Show a real higher option or a real prior price; expect a moderate pull, not the lab's; never invent a "was" price.

## 4. Framing: message valence vs price-change framing
- **Topic:** Does how you frame the same facts change behaviour?
- **Side 1:** persuasion-science-F10 (**A** for "differences are tiny"): gain vs loss framing in health messages, r=.03 and r=−.04. persuasion-science-F11/F12/M06: loss aversion about 1.1-2, contested; "2x" is a myth (**X**). Practical lines: don't expect loss framing to move results.
- **Side 2:** pricing-F35 (**C**): the *reason* given for a price rise changes judged fairness enormously (82% unfair for a post-storm rise vs 21% for passing on a cost rise); pricing-F21 (**B**): money illusion replicated (Cramér's V 0.28 vs 0.26 original); pricing-F11 (**A** for "direction depends on moderators"): partitioned vs all-in prices.
- **Why they differ:** Different kinds of framing. Valence framing (say "gain X" vs "avoid losing X") changes almost nothing on average. Justification and attribution framing (why the price moved, nominal vs real terms, what the surcharge is for) changes perceived fairness a lot, at least in stated judgments.
- **Which wins for whom:** Message copy: valence framing is not worth effort — **evidence (A)**. Price changes, especially for established firms with regulars and in high-inflation markets (Iran): explaining the cost reason matters — **evidence (C, stated fairness; behaviour not measured)**. B2B: buyers with domain knowledge show less loss aversion (persuasion-science-F12, **B**), so loss-framed sales copy is even less likely to work — **judgment**.
- **Advisor guidance:** Don't agonise over gain vs loss wording; do explain every price rise by its real cost cause.

## 5. Price endings: charm, left digit, precise vs round
- **Topic:** Should prices end in 9, be precise, or be round?
- **Side 1:** pricing-F04 (**A** for "small, heterogeneous, possibly near zero after bias correction"): purchases g=0.13, CI to 0.01. pricing-F18 (**A**): price image g=0.28, perceived quality g=0.00. pricing-F05 (**C**): $9 endings helped new items, less with "Sale" cues. pricing-M02 (**X**).
- **Side 2:** pricing-F06 (**B**): left-digit bias is large in scanner data (a 1-cent rise from .99 acts like >20 cents). copywriting-F02 (**C**): in negotiated sales, precise asks anchor counteroffers, but in a seller's market round asks did better (+0.6% price). pricing-F18 caveat: the "round prices feel right for emotional purchases" effect failed a preregistered replication (preprint).
- **Why they differ:** Averages vs thresholds (the effect lives where the left digit changes); fixed-price retail vs negotiated prices; lab averages vs one market's archival data.
- **Which wins for whom:** Fixed-price retail and menus: only left-digit crossings matter, small effect — **evidence (A/B)**. Negotiated deals (B2B quotes, property, custom services): precision vs roundness depends on who will counter — **evidence (C)**. Premium positioning round prices: untested — **UNVERIFIED**. Iran: prices in toman with many zeros and frequent revisions; left-digit logic applies to the leading digits only, and frequent repricing (pricing-F19/F20) makes elaborate ending strategies hard to keep — **judgment**.
- **Advisor guidance:** Avoid crossing a left digit when you can (4.95 not 5.05); otherwise pick endings for readability, and use precise numbers only when the buyer will bargain down.

## 6. Choice overload vs decoys, compromise and tiers
- **Topic:** Add options (decoys, a third tier) or cut them?
- **Side 1:** persuasion-science-F17 (now **A** for "no reliable average; conditional and variable", B for the specific moderators) and M01 (**X**: jam study as a rule); business-models-and-offers-F20 (**A**, same claim): overload appears with complex sets, hard tasks, uncertain preferences.
- **Side 2:** pricing-F07 (**B**): decoys fragile outside numeric displays (11 of 91 attempts reliable); pricing-M01 (**X**); pricing-F32 (**B**): middle options gain in lab, weakest for price-quality trade-offs (the tier case), two meta-analyses disagree; pricing-F08 (**C**).
- **Why they differ:** They are not opposite laws; both literatures are conditional and lab-based. Overload is about the *number and complexity* of options; decoy/compromise effects are about the *structure* of a small set. Neither has a field test of real tier pages.
- **Which wins for whom:** For novices and complex offers (a construction package, a web-studio retainer, an unfamiliar 3D-print service), fewer, clearer packages with one recommended — **evidence (A/B, conditional)**. Decoys work, if at all, when options are compared on numbers side by side (software plans, data packages) — **evidence (B)**; for menus, pictured products and services described in words, assume no decoy effect — **evidence (B)**. Established buyers with clear preferences tolerate long menus — **evidence (A, preference uncertainty moderator)**.
- **Advisor guidance:** Offer two or three clear packages with a recommended one for unsure buyers; don't add a fake "decoy" and don't cut a menu regulars use.

## 7. Fluency vs distinctiveness (names, logos, type)
- **Topic:** Should brand elements be easy and familiar, or unusual and ownable?
- **Side 1 (easy wins):** copywriting-F03 (**B**): easy-to-process text judged truer and liked more; copywriting-F04 (**A**, bias-corrected g=0.37 for factual statements); naming-F04 (**C**): easy-to-pronounce names liked more; naming-F05 (**C**): real-word names recalled better; visual-identity-F04 (**C**): descriptive logos raise evaluations of unfamiliar brands; copywriting-F05 and visual-identity-F09 (**A**): hard-to-read type does not make people think harder.
- **Side 2 (distinct wins):** naming-F08 (**D**, legal): descriptive marks are weak, coined/arbitrary strong; naming-M01 (**X**): "a name must describe what you do"; naming-F06 (**C**): suggestive names hinder later repositioning; visual-identity-F01 (**D**) / brand-growth-F16 (**D**): distinctive assets judged on uniqueness; naming-F05: coined names marginally better on recognition.
- **Why they differ:** Different outcomes: liking, truth and recall today (fluency) vs legal protection, ownability and flexibility later (distinctiveness). Fluency research uses lab ratings; distinctiveness rests on law and a framework. Note "fluent" is not "descriptive": a coined word can be easy to say.
- **Which wins for whom:** New, unknown local businesses gain most from fluency and descriptive cues in the *logo and tagline* — **evidence (C, visual-identity-F04: weaker for familiar brands)**. The *name* should still be protectable and easy to say; coined or arbitrary but pronounceable resolves most of the conflict — **judgment** built on naming-F04/F08. Established brands gain little from added descriptiveness and risk loyal customers with redesigns (visual-identity-F03, **C**). Iran and bilingual names: fluency must be checked in both Persian and Latin script and with both audiences (naming-F12/F13, **C**); Iran is first-to-file (naming-M04) — **evidence (D)**.
- **Advisor guidance:** Make the name easy to say and protectable, and let the logo and tagline do the describing while the business is unknown.

## 8. Emotional vs rational appeals
- **Topic:** Do emotional or informational messages work better?
- **Side 1 (emotion):** content-and-social-F08 (**C**) and F09 (**B**): high-arousal emotion drives sharing; informational content and prominent branding lower sharing. brand-vs-activation-F08 (**B**, abstract UNVERIFIED): emotional appeals beat rational and fear appeals on persuasion measures; brand-vs-activation-F09 (**C**): emotion builds brand, rational drives short-term response, B2B too. copywriting-F09/F10 (**A**): narrative persuades a little (r≈.17-.23).
- **Side 2 (information):** content-and-social-F10 (**C**): informative, brand-central ads improve brand evaluation and purchase more, emotional ones are shared more; content-and-social-F09: emotional ads were shared more on general platforms than on LinkedIn, and informational ads the reverse. copywriting-M01 (**X**): "buy on emotion, justify with logic" is not what Damasio showed; brand-vs-activation-M02 (**X**) same slogan. copywriting-F12 (**A**): fear appeals d=0.29, only with efficacy.
- **Why they differ:** Outcome (sharing vs brand evaluation vs purchase), audience mindset (general feed vs professional platform), time horizon (IPA long-term brand effects vs short-term response), and measurement (persuasion scores, shares, award-case self-reports).
- **Which wins for whom:** Reach and sharing on consumer platforms: emotion — **evidence (B)**. Conversion of people already in the market (a café's menu page, a quote request page): clear information with the brand visible — **evidence (C)**. B2B: conflicting — on LinkedIn, sharing tilts relatively toward information (Tellis, **B** as part of F09) while IPA B2B cases rate emotion nearly as important for long-term effects (**C**); **judgment:** B2B buyers need both, information at the decision point and a memorable identity over time. Small local firms rarely run long brand campaigns, so the short-term informational side matters more day to day — **judgment** (brand-vs-activation-F12, **C**, says the databases say little about small advertisers).
- **Advisor guidance:** Decide whether a piece is for reach (lead with a feeling) or for conversion (lead with clear facts, brand visible); never sell the "buy on emotion" slogan as science.

## 9. Negativity: clicks vs shares
- **Topic:** Does negative wording help?
- **Side 1:** copywriting-F07 (**B**): on Upworthy each negative word raised CTR about 2.3%.
- **Side 2:** content-and-social-F08 (**C**): positive articles were shared more than negative ones, though high-arousal negative emotions (anger, anxiety) also drove sharing and sadness reduced it; copywriting-F08 (**C**, preprint): across 398 news platforms negativity had no average effect; credibility-seeking readers saw it as manipulative.
- **Why they differ:** Click vs share (clicking a negative headline is private; sharing is a public signal about oneself), one publisher's enjoyment-seeking audience vs many platforms, 2008-2015 data.
- **Which wins for whom:** For trust-seeking purchases (financial services, currency exchange, construction, B2B), negativity is more likely to read as manipulation — **evidence (C)**. For entertainment-style content, arousal (positive or negative) travels — **evidence (C)**. Nobody tested sales.
- **Advisor guidance:** Use energy, not alarm; for businesses that sell trust, avoid negative bait entirely.

## 10. Social proof: norms, reviews, UGC, "bandwagon"
- **Topic:** How much does "others are doing it" sell?
- **Side 1 (works):** ethics-and-dark-patterns-F03 (**C**): bandwagon messages "worked moderately well" at getting sign-ups in Luguri Study 2 (manipulative context). content-and-social-F11 (**A**, intention): influencers beat brand posts on engagement and intention. consumer-and-local-marketing-F07 (**C**): reviews move book sales, one-star more than five-star.
- **Side 2 (small or conditional):** persuasion-science-F04 (**B**): descriptive-norm letters cut energy use about 2%, and later sites did less well; persuasion-science-F03 (**C**): the famous hotel-towel "same room" advantage did not replicate. content-and-social-F14 (**A**, survey associations): firm-generated content is not weaker than UGC for loyalty. consumer-and-local-marketing-F08 (**B**) and F10 (**C**): reviews are manipulated and J-shaped, so averages mislead. visual-identity-F14 (**C**): trust seals work as perceived-security cues, and a homemade seal beat most real ones in surveys.
- **Why they differ:** "Social proof" covers different things: descriptive norms in public-interest messages (small), product reviews at the moment of choice (real, text matters), influencer endorsements (intention, A), and fabricated popularity counters (a dark pattern). Field effects at scale are small; lab and intention effects larger.
- **Which wins for whom:** Local service businesses and hospitality: genuine reviews and responding to them (consumer-and-local-marketing-F09, **C**: +0.12 stars, +12% reviews) are the social proof with field evidence — **evidence (C)**. New businesses with few reviews: real counts and specific testimonials; never invented numbers (FTC reviews rule, ethics-and-dark-patterns-F07, **D**) — **evidence (D, legal)**. Iran: generalised trust is low (market-iran-F16, **C**) and institutional trust links to social-commerce intention (market-iran-F17, **C**), so official signals (eNAMAD, market-iran-F18) may carry more than peer counts — **judgment**. B2B: case studies and references, untested here — **judgment**.
- **Advisor guidance:** Collect and show real reviews and real numbers; expect small effects; never fabricate popularity.

## 11. Sponsorship disclosure
- **Topic:** Does labelling a post as paid hurt it?
- **Side 1:** content-and-social-F13 (**A**): Eisend et al. — disclosure lowers brand attitude and credibility and raises resistance.
- **Side 2:** content-and-social-F13 (same finding): Liu & Zhao 2025 — overall effects on attitudes and intention not significant; content-and-social Do-not-use (as originally worded) said effects are "small or null". ethics-and-dark-patterns-F08 (**D**): disclosure is legally required in the US; Iran E-Commerce Law Art. 53 (ethics-and-dark-patterns-F14, **D**).
- **Why they differ:** Different meta-analytic samples and outcomes; credibility drops consistently, attitude and intention effects are mixed.
- **Which wins for whom:** Everyone: law decides, not the effect size — **evidence (D, legal)**. The cost of disclosing is at most a modest credibility loss — **evidence (A)**. (Do-not-use wording fixed by V8b to match F13.)
- **Advisor guidance:** Always disclose clearly; the persuasion cost is small and the legal and trust cost of hiding it is not.

## 12. Repetition: truth effect vs wear-out
- **Topic:** Is repeating a message good?
- **Side 1:** copywriting-F04 (**A**): repetition raises belief in factual statements (bias-corrected g=0.37), not reliably for opinion statements (**C**).
- **Side 2:** persuasion-science-F06 (**A**): mere exposure follows an inverted U for visual stimuli; brand-vs-activation-F13 (**A** for "returns diminish and can turn down; no fixed number") and brand-vs-activation-M01 (**X**: "rule of 7"); content-and-social-F04 (**D**): Instagram stops recommending identical reposts.
- **Why they differ:** Truth judgments of single statements vs liking of repeated stimuli vs ad exposure frequency vs platform distribution rules. Short-delay lab studies vs ad wear-out.
- **Which wins for whom:** Repeating one checkable claim ("open until 2 a.m.", "delivery in 48 hours") across touchpoints helps belief — **evidence (A, lab)**. Repeating the same creative unchanged wears out and, on Instagram, loses distribution — **evidence (A for wear-out; D for platform)**. Evaluative boasts ("best coffee in town") don't gain credibility by repetition — **evidence (C)**.
- **Advisor guidance:** Repeat the same few factual claims, in fresh executions; no magic exposure count.

## 13. Stated intention vs real behaviour
- **Topic:** Several A/B-graded "effects" in this cluster are measured on intention; the measurement domain says intention is a weak proxy.
- **Side 1:** persuasion-science-F07 (scarcity, **B** on intention), content-and-social-F11 (influencers, **A** on intention), content-and-social-F14 (**A**, survey associations), pricing-F32 and pricing-F07 (lab choices).
- **Side 2:** research-and-measurement-F04 (**A**): a d=0.66 change in intention produced d=0.36 in behaviour; research-and-measurement-F06 / pricing-F12 (**A**): hypothetical WTP overstates real WTP by about 21% on average; research-and-measurement-F05 (**C**).
- **Why they differ:** The grade attaches to the claim as measured; advisors tend to read "A for intention" as "A for sales".
- **Which wins for whom:** For everyone, discount intention-based effects by roughly half before treating them as sales effects — **judgment** anchored on research-and-measurement-F04 (**A**, health-behaviour heavy). The discount is likely larger for costly, considered purchases (B2B, construction, high-ticket services) where the act is far from the stated intention — **judgment**.
- **Advisor guidance:** When a finding is graded on intention, say so, and expect the sales effect to be smaller.

## 14. "Test it" vs statistical power
- **Topic:** Many practical lines say "test it" or "A/B test"; the measurement domain says small businesses can detect only large effects.
- **Side 1:** "test it / A/B test" in persuasion-science-F01, F09, F10, F12, F13, F17; pricing-F04, F05, F07, F18, F32; visual-identity-F14, F16, M02; copywriting-F01; naming-F12.
- **Side 2:** research-and-measurement-F11 (**C**): roughly 14,000 visitors per variant to tell 3.0% from 3.6% conversion; ad experiments need millions of person-weeks; at Bing, winning tests move metrics 0.1-1%. research-and-measurement-F10 (**B**): peeking inflates false positives. research-and-measurement-F13/F14 (**B**): even large firms struggle to measure ad returns. copywriting already notes small sites cannot power headline tests.
- **Why they differ:** The domain researchers wrote "test it" as the honest alternative to a myth; the measurement researcher computed what testing requires.
- **Which wins for whom:** Large e-commerce or apps with tens of thousands of weekly visitors: A/B testing is the right tool, with preset sample sizes — **evidence (B/C)**. Small local firms, B2B with few deals, new businesses: the effects in this cluster (g≈0.1-0.3, r≈.03) are undetectable; "test it" should mean (a) test only big changes (offer, price level, channel), (b) use before/after with a holdout period or a second branch, (c) use behavioural commitments and interviews (research-and-measurement-F01, F09, **D**) — **evidence (C) + judgment**. V8b added power caveats to pricing-F04, persuasion-science-F09/F12, visual-identity-F14/M02.
- **Advisor guidance:** Before saying "test it", check the traffic; under a few thousand conversions-relevant visitors a month, choose on evidence and honesty, and test only big changes.

## 15. Does price matter under interface pressure?
- **Topic:** pricing treats price level as a main lever; one ethics study found it immaterial.
- **Side 1:** pricing-F03 (**A**): price signals quality; pricing-F12/F36 (**A**): WTP is real but overstated and anchorable.
- **Side 2:** ethics-and-dark-patterns-F03 (**C**): in both Luguri studies, tripling the price ($2.99 vs $8.99 a month) made no significant difference to acceptance once dark patterns were used.
- **Why they differ:** A sham, low-salience add-on service in a survey, where people never really compared value, vs pricing research where price is the focal attribute.
- **Which wins for whom:** For normal purchases, pricing evidence holds — **evidence (A)**. The ethics result is a warning that high-pressure flows produce acceptance unrelated to value, which shows up later as regret, refunds or churn (not measured) — **judgment**.
- **Advisor guidance:** If conversion seems insensitive to price, check whether the flow is pushing people rather than persuading them.

## 16. NPS
- **Topic:** Is NPS the one metric to track?
- **Side 1:** research-and-measurement-F17 (**C**): an all-potential-customer brand-health NPS predicted sales growth for seven US sportswear brands.
- **Side 2:** research-and-measurement-F16 (**B**) and M01 (**X**): NPS's superiority not replicated (21 Norwegian firms; 93 firms in 18 industries found top-2-box satisfaction best for retention).
- **Cross-domain check:** no other domain in this cluster (or retention-and-referral) recommends NPS, so there is no cross-domain contradiction; the within-domain dispute is already logged.
- **Which wins for whom:** Small businesses: repeat-purchase and rebook rates are closer to revenue (research-and-measurement-F18, **D**) — **judgment**. Large brands that want an NPS should survey potential customers, not only current ones — **evidence (C)**.
- **Advisor guidance:** Track repeat behaviour first; treat NPS as one trend line at most.

## 17. Cross-cutting pattern: who is most moved by cues
Across domains, cue effects are consistently larger when the buyer knows little about the brand or product: scarcity on intention for low-familiarity brands (persuasion-science-F07, **B**), descriptive logos for unfamiliar brands (visual-identity-F04, **C**), $9 endings for new items (pricing-F05, **C**), price as a quality signal for unfamiliar products (pricing-F03, **A**), choice overload with preference uncertainty (persuasion-science-F17, **A/B**), loss aversion lower with domain knowledge (persuasion-science-F12, **B**). **Judgment:** new and small businesses, and first-time buyers of a category, are where presentation cues matter most; experienced B2B buyers and regulars of an established shop are where they matter least, and where a cue that feels like a trick costs most (persuasion-science-F12; visual-identity-F03, **C**; pricing-F24, **C**).

## 18. Checked and consistent
- **Attention span:** copywriting-M03 and content-and-social-M01 agree (no traceable 8-second source; retention against same-length videos matters).
- **"7 ± 2":** copywriting-M02 and visual-identity-M03 agree (Cowan about 4 chunks; menu length is a different problem). Source id unified to `cowan2001magical`.
- **Hypothetical WTP bias:** pricing-F12 and research-and-measurement-F06 give the same 21% / 1.35 figures at grade A; source ids unified.
- **Disfluent fonts:** copywriting-F05 and visual-identity-F09 now both grade the null at A.
- **Loss aversion:** only persuasion-science states a coefficient; no domain in this cluster repeats "2x" (b2b-sales "2x" figures are about a different claim).
- **Nudges (Mertens d=0.43 corrected) and charm (g=0.13):** each quoted only in its home domain, with the corrected figures.
- **anderson2010stickiness:** figures stay UNVERIFIED in pricing-F24 and are not quoted anywhere else.
- **Within-domain disagreements** (influencer size, decoy meta-analyses, red effects, rebrand effects, NPS, observational ad measurement) are logged in each domain's "Open disagreements" and not repeated here.
