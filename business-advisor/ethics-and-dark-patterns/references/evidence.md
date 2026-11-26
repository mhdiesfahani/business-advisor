# Ethics and dark patterns evidence (all findings)

Compact copy of `research/notes/ethics-and-dark-patterns.md` as verified on 2026-11-26 (V3, V8a, V8b). Format:
claim as verified · sources (read level) · size · limits · use. Ids are `ethics-and-dark-patterns-Fnn`. Grades for
official facts are normalised per the skill spec (opened, dated official text = B for the fact); the notes file still
shows D for several of them. Full dated legal detail: `law-by-region.md`.

## Effects and prevalence

**F01 · B · Dark patterns are common; some are sold as plugins.** Crawl of about 11K shopping sites (53K product
pages): 1,818 instances, 15 types, 7 categories; 183 sites used them deceptively; 22 third-party providers sold them.
EU sweep (Jan 2023): 148 of 399 retail sites used at least one of three checked patterns (fake timers 42, steering 54,
hidden information at least 70; 23 hid subscription terms); 27 of 102 apps. EU 2022 behavioural study: 97% of popular
sites and apps used at least one. · mathur2019darkpatterns (abstract), eu2023sweepdarkpatterns (full press release),
eu2022behaviouralstudy (publication page) · English-language shopping sites about 2018; EU/Norway/Iceland 2022-23;
the two EU studies measure different things · Competitors using these is not a sign they are safe or profitable; they
are what regulators sweep for.

**F02 · C · Taxonomies exist; no agreed definition.** Gray et al. 2018: nagging, obstruction, sneaking, interface
interference, forced action (categories via secondary summaries; full text blocked). Mathur, Kshirsagar & Mayer 2021:
no shared definition; normative lenses from psychology, economics, ethics and law. · gray2018darkpatterns,
mathur2021whatmakes (abstract) · qualitative, US academic HCI · Use the taxonomy as an audit checklist; use the law for
what is prohibited.

**F03 · C · Dark patterns raised one-shot acceptance in a US experiment.** Study 1 (n = 1,963, census-weighted, sham
identity-theft plan): 11.3% control, 25.8% mild, 41.9% aggressive (dropouts as rejections: 11.3%, 25.4%, 37.2%);
73/644, 155/600, 217/518; χ²(2, N = 1762) = 142.16. Price ($2.99 vs $8.99 a month) made no significant difference.
Study 2: hidden information, trick questions and obstruction most effective; loaded language and bandwagon moderately;
"must act now" did not raise purchase of a costly service; price immaterial once dark patterns were used. ·
luguri2021shining (Study 1 full 2019 draft; Study 2 abstract) · US Dynata panel, 2019-2020, sham subscription; no
refund, churn or complaint data · They move one-shot conversion, which is why they tempt; not an argument for them.

**F04 · C · Aggressive patterns caused backlash; mild ones mostly did not.** Aggressive arm: more aggravation, anger in
comments 12.8% vs 6.1% mild vs 5.7% control (control vs mild not significant), dropouts 65 vs 9, lower perceived
freedom to refuse. Mild arm still lowered perceived freedom and interest in future research. Anger concentrated among
those who declined. · luguri2021shining · short-term affect, not purchases, reviews or churn · Honest claim:
aggressive tactics annoy people and drive abandonment in the lab; long-run business cost is unmeasured.

**F05 · C · Regulators treat the tactics as unlawful whether or not they convert.** A tactic that lifts conversion can
still create refund, penalty and platform-ban liability; no source quantifies the net outcome. · luguri2021shining,
ftc2022darkpatterns, eu2023sweepdarkpatterns · US and EU; enforcement uneven, many small businesses never examined ·
Advise on ethics first, legal exposure second; say long-run revenue data are missing.

## Official facts (normalised grades; dates in law-by-region.md)

**F06 · B (fact) · FTC 2022 staff report** names four families: disguised ads and misleading practices (incl. fake
countdown timers), hard-to-cancel subscriptions, buried terms and junk fees, tricking people into sharing data; cites
allegations (fake "from" lines, a children's app's cancellation, "no hidden fees" with fees in tooltips, data defaults)
and suits over items added to carts. · ftc2022darkpatterns (press release; PDF not extracted) · US, not binding ·
Fake timers, disguised ads, hidden fees and cancellation mazes are in the FTC's stated sights.

**F07 · B (fact) · US reviews rule (16 CFR 465), effective 21 Oct 2024:** bans fake reviews (incl. AI-generated when
known), sentiment-conditioned incentives, undisclosed insider reviews, fake independent sites, review suppression,
buying or selling fake social indicators. Civil penalties for knowing violations; no private right of action. ·
ftc2024reviewsrule (full), ftc2023endorsementguides · Never write, buy or sentiment-incentivise a review; never buy
followers; ask every customer, show all reviews, disclose free products.

**F08 · B (fact) · FTC Endorsement Guides (2023):** honest experience; clear and conspicuous disclosure of material
connections; selective solicitation and suppression problematic; fake likes deceptive; advertisers train and monitor
influencers. Guides are not law; s.5 enforces. · ftc2023endorsementguides (partly read) · Label paid or gifted posts;
keep proof for any testimonial.

**F09 · B (fact) · US subscriptions:** ROSCA's three duties apply; the 2024 click-to-cancel amendments were vacated
(8th Cir., 2025); pre-2024 text restored 12 Feb 2026; ANPRM 13 Mar 2026; no proposed or final rule as of 26 Nov 2026;
five new cases and six settlements since Jan 2025. · rosca2010usc8403, ftc2026conformingrule, ftc2026negoptionanprm,
ftc2026negoptionpra, ftc2026negativeoption (official); law2025clicktocancel, law2026negoptionanprm (law firms) ·
"Easy to sign up, hard to cancel" remains actionable; offer cancellation in the same channel as sign-up.

**F10 · B (fact) · US fees rule (16 CFR 464), effective 12 May 2025,** limited to live-event tickets and short-term
lodging: total price up front, truthful fees. 2026 rulemakings on rental-housing fees and food-delivery fees at an
early stage. · ftc2025feesrule, ftc2026fooddeliveryfees (Federal Register) · Show the total price up front everywhere.

**F11 · B (fact) · EU law already covers dark patterns:** DSA Art. 25 (platforms); UCPD Notice 2021 (all B2C
traders); Omnibus Directive (from 28 May 2022): fake-review rules, 30-day lowest prior price for announced reductions,
fines of at least 4% of turnover for coordinated cases; CRD Art. 22: express consent to extra payments, refund if
inferred from a default. · eu2022dsa, eu2019omnibus, eu2011crdart22 (full official texts), eu2021ucpdguidance
(summary) · Selling to EU consumers: fake discounts and fake reviews are unlawful; never pre-tick paid extras.

**F12 · B (for what the proposal says; not law) · EU Digital Fairness Act proposal, 11 Nov 2026:** replaces the UCPD
with a regulation for all B2C traders; ten blacklisted dark patterns (items 53-62); cancellation option, renewal and
trial reminders, active confirmation before trial conversion, influencer disclosure; fines at least 4% (Member States),
up to 6% worldwide only in Commission-led widespread cases; applies 12 months after entry into force. · eu2026dfa
(full) · Building honestly now avoids rework; the blacklist matches the do-not-use list.

**F13 · B (fact, pages as read) · Platform ad rules:** Meta bans deceptive pricing, unauthorized endorsements,
guaranteed investment returns, fake engagement networks and inauthentic audience building; TikTok bans exaggerated
results, ad/landing price or discount mismatch, fake buttons, misleading before-and-after, unlabelled significantly
AI-altered media. Meta personal-attributes and branded-content pages UNVERIFIED (404). · meta2026prohibitedcommercial,
meta2025inauthentic, tiktok2026misleadingads · Match ad and page; no guaranteed results; never buy engagement;
re-check pages before quoting.

**F14 · C (secondary legal sites) · Iran:** Consumer Rights Protection Law 1388 (invoice and information duties,
forced bundling ban Art. 3, visible prices Art. 5, false advertising ban Art. 7, fines Art. 19) and Electronic Commerce
Law 1382 (pre-contract information Arts. 33-35, seven-working-day withdrawal Art. 37, unfair terms void Art. 46,
misleading advertising ban Art. 50, visible identity Arts. 52-54, ad opt-out Art. 55). Fine amounts and the 17-forms
regulation UNVERIFIED. · iran1388consumerlaw, iran1382ecommerce · not checked against the gazette; enforcement on small
Instagram sellers unknown · Fake discounts, false quality claims, hidden costs and no-refund distance sales are
potentially illegal in Iran regardless of platform rules; a lawyer confirms.

## Ethics frame

**F15 · D · Persuasion vs manipulation (Sunstein 2016):** manipulation is influence that does not sufficiently engage
the capacity for reflective, deliberative choice; an autonomy and dignity harm; hard to regulate as such; a reply
doubts actionable policy follows. · sunstein2016manipulation (abstract) · philosophical and legal argument · Test:
would the customer still choose it if they saw exactly what you did and why?

## Frameworks (D)
- **Persuasion vs manipulation test** (Sunstein 2016; Mathur et al. 2021): persuasion supplies reasons, true
  information and easy choice; manipulation exploits bias, hides information or makes refusal costly.
- **Five-category taxonomy** (Gray et al. 2018): nagging, obstruction, sneaking, interface interference, forced action.
- **Symmetry rule** (synthesis from ROSCA, DSA Art. 25(3), DFA proposal): ending, refusing and changing a choice as
  easy as starting it. Not a source finding by itself.

## Myths (details in `marketing-myths`)
- **ethics-and-dark-patterns-M01 · X · "Dark patterns always increase revenue."** Narrower truth: they can raise
  short-run conversion in lab settings (C).
- **ethics-and-dark-patterns-M02 · X · "Fake countdowns and fake scarcity are just marketing, not a legal risk."**
  Narrower truth: a timer tied to a real, enforced deadline is a genuine deadline (D).

## Differences by business type
- B2C vs B2B: nearly all evidence and law is consumer-facing; B2B ethics evidence none.
- Products vs services: the experiments used a subscription service; subscription and cancellation rules matter most
  for services.
- Small vs large: prevalence studies cover popular sites; enforcement against small sellers undocumented; DSA Art. 25
  targets platforms, UCPD and Iranian laws apply to any seller.
- Iran and non-Western: legal texts only, no behavioural or enforcement evidence.
