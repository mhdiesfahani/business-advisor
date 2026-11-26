# Ethics, dark patterns and law: research notes
_Agent: domain 16. Compiled 2026-11-26. Verified by V3 2026-11-26; cross-domain check V8b. Sources: 27. Findings: A 0, B 2, C 4, D 9, X 2 (myths). F09 regraded D to B by V8a (cross-domain consistency)._

Legal and platform facts carry `last_verified: 2026-11-26` in the sources file; each finding states the source's own date.

## Scope and what's thin
Covered: dark-pattern taxonomy and prevalence, the effect-versus-backlash experiments, regulator positions in the US and EU (dated), platform ad rules (Meta, TikTok), Iran's consumer and e-commerce laws, and one manipulation-ethics frame. Grades for legal items are "D" only because they are official or legal facts, not empirical findings; they are the strongest source type for what is currently allowed.
Thin: (1) the empirical effect evidence is basically one research team (Luguri and Strahilevitz), US adults, hypothetical or one-shot settings. No source I opened measures long-run revenue, churn or brand trust for real businesses. (2) Almost nothing empirical on Iran or on small businesses. (3) Many primaries could not be opened: EUR-Lex blocked automated fetching, so EU texts were read through secondary copies or summaries; the FTC staff-report PDF could not be text-extracted (read via its press release); the Eighth Circuit opinion, the 2026 ANPRM notice and the DFA proposal were read through law-firm or news pointers. Iranian laws were read via Persian legal-text sites, not the official gazette. Treat all of these as "verify before relying" and not legal advice. A lawyer in the target country decides.
- **Verifier (V3, 2026-11-26):** most of the blocked primaries were opened: DSA Art. 25 and the Omnibus Directive via the EU Publications Office (cellar) copy; the EU sweep press release IP/23/418 via the Commission press-corner API; the 2026 FTC ANPRM, the Feb 2026 conforming rule and the fees rule via the Federal Register API; the Digital Fairness Act proposal, its annex and the Commission Q&A from commission.europa.eu; the Luguri & Strahilevitz 2019 draft full text. Iranian laws could not be checked against an official source (rc.majlis.ir reachable, but the law pages were not located).

## Findings

### ethics-and-dark-patterns-F01: Dark patterns are common on shopping sites and some are sold as turnkey plugins
- **Claim:** A crawl of about 11K shopping sites (53K product pages) found 1,818 dark-pattern instances across 15 types in 7 categories; 22 third-party providers offered them as ready-made tools. An EU sweep (Jan 2023) found 148 of 399 retail sites used at least one of three checked patterns (fake countdown timers 42, steering 54, hidden information at least 70). An EU 2022 behavioural study reported 97% of popular sites and apps used at least one.
- **Grade:** B
- **Sources:** [mathur2019darkpatterns] (abstract), [eu2023sweepdarkpatterns] (full press release, 30 Jan 2023), [eu2022behaviouralstudy] (publication page summary; added by verifier)
- **Effect size:** counts above; prevalence only, not effect on sales.
- **Boundary conditions:** archival crawl of English-language shopping sites (US-centred, years c. 2018); EU sweep 2022-23, retail sites in EU/Norway/Iceland.
- **Axes:** B2C vs B2B: B2C only, B2B not studied · products vs services: product pages (retail); services not covered · small/local vs large: crawl was of popular sites; small sites unknown · new vs established: not reported.
- **Caveats / contrary evidence:** Prevalence is not proof of effectiveness or legality. The two EU studies measure different things and are not directly comparable.
- **Verifier:** Mathur et al. abstract re-opened (arXiv): figures confirmed, plus 183 sites using patterns deceptively. IP/23/418 read in full: 148/399 sites, 42 fake timers, 54 steering, 70 hidden information, 23 hiding subscription terms; 27 of 102 apps. The 97% figure is not in that press release; it is from the 2022 Commission behavioural study (Lupiáñez-Villanueva et al., DG JUST), confirmed on its Publications Office page and now cited separately. (V-V3)
- **Practical implication:** Competitors using these tactics is not a signal they are safe or profitable; they are also the exact practices regulators now sweep for.

### ethics-and-dark-patterns-F02: There are workable taxonomies, but no single agreed definition
- **Claim:** Gray et al. (CHI 2018) sorted practitioner-identified dark patterns into five categories: nagging, obstruction, sneaking, interface interference, forced action. Mathur, Kshirsagar and Mayer (CHI 2021) found no shared definition and proposed normative lenses (from psychology, economics, ethics, law) for deciding when a design is "dark".
- **Grade:** C
- **Sources:** [gray2018darkpatterns] (abstract; categories via secondary summaries, paper full text not read), [mathur2021whatmakes] (abstract)
- **Effect size:** not applicable (conceptual/qualitative). Corpus size ~118 patterns comes from a secondary summary only.
- **Boundary conditions:** qualitative content analysis; US/academic HCI.
- **Axes:** thin on all four axes.
- **Caveats / contrary evidence:** Categories overlap with legal ones but are not legal tests.
- **Verifier:** Mathur 2021 abstract re-opened; author order corrected (Mathur, Kshirsagar, Mayer per CrossRef). Gray et al. metadata confirmed; ACM full text blocked, so the five categories remain secondary-sourced. (V-V3)
- **Practical implication:** Use the taxonomy as a checklist for audits; use the law (below) for what is actually prohibited.

### ethics-and-dark-patterns-F03: In a US online experiment, dark patterns raised acceptance a lot
- **Claim:** Luguri and Strahilevitz, Study 1 (n=1,963, census-weighted, fake identity-theft-protection plan): acceptance was 11.3% control, 25.8% mild dark pattern, 41.9% aggressive. Counting dropouts as rejections: 11.3%, 25.4%, 37.2%. Study 1 also found price ($2.99 vs $8.99) made no significant difference to acceptance. Study 2 (published version; n=3,777 per the researcher, not re-seen by the verifier) found hidden information, trick questions and obstruction most effective, loaded language and bandwagon (social proof) moderately effective, and a "must act now" urgency message did not increase purchases of a costly service; it replicated that price was largely irrelevant once dark patterns were used.
- **Grade:** C
- **Sources:** [luguri2021shining] (Study 1: full text of the Aug 2019 draft; Study 2: published abstract via Chicago Unbound)
- **Effect size:** acceptance 73/644 control, 155/600 mild, 217/518 aggressive (draft Table 3); χ²(2, N=1762)=142.16. Study 2 effect sizes not seen.
- **Boundary conditions:** US adults via Dynata panel, 2019-2020, online survey with a sham product; price $2.99 vs $8.99 per month; services (subscription); B2C.
- **Axes:** B2C vs B2B: B2C only · products vs services: a subscription service · small/local vs large: not tested (unknown brand in some arms) · new vs established: not tested; Iran/non-Western: not tested.
- **Caveats / contrary evidence:** Panel respondents are not shoppers spending their own money in a store; no refund, churn or complaint data.
- **Verifier:** Study 1 figures confirmed in the 2019 draft (the draft gives dropout-adjusted 25% and 37%; the 25.4/37.2 decimals are presumably from the published version). Added the null price effect and the Study 2 results from the published abstract; the urgency null result matters for the fake-timer advice. Grade C kept: one research team, hypothetical sham product. (V-V3)
- **Practical implication:** The tactics do move one-shot conversion. That is exactly why they are tempting, and it is not an argument for them (see F04, F05).
- **Verifier:** Study 2 abstract re-opened via OpenAlex: hidden information, trick questions and obstruction most effective; loaded language and bandwagon effects "moderately"; "must act now" messages did not raise purchase of a costly service; price immaterial when dark patterns were used. Reconciled with the scarcity meta-analyses (persuasion-science-F07) and with pricing in research/contradictions-b.md. (V-V8b)

### ethics-and-dark-patterns-F04: Aggressive dark patterns caused measurable backlash; mild ones mostly did not (in the same experiment)
- **Claim:** In Study 1, the aggressive arm had more aggravation, more spontaneous anger in comments, far more dropout (65 vs 9 in mild) and lower perceived freedom to refuse. The mild arm did not differ from control on mood or anger, but still lowered perceived freedom and interest in future research. Anger was concentrated among people who resisted and declined, not those who accepted.
- **Grade:** C
- **Sources:** [luguri2021shining] (abstract level)
- **Effect size:** spontaneous anger in comments: 5.7% control, 6.1% mild, 12.8% aggressive (control vs mild not significant); dropouts 9 mild vs 65 aggressive (2019 draft).
- **Boundary conditions:** same as F03; backlash measured as mood and willingness to continue a survey, not purchases, reviews or churn.
- **Axes:** as F03; evidence for local/small business is absent.
- **Caveats / contrary evidence:** "Backlash" here is short-term affect. Do not read it as proven long-term brand damage; I found no field study of that in what I opened.
- **Verifier:** Backlash figures confirmed and added from the 2019 draft full text. (V-V3)
- **Practical implication:** The honest claim is "aggressive tactics annoy people and drive abandonment in the lab; long-run business cost is unmeasured", not "dark patterns always backfire".

### ethics-and-dark-patterns-F05: Regulators treat the tactics as unlawful whether or not they convert
- **Claim:** Because enforcement targets deception and obstruction directly (F06-F12), a tactic that lifts conversion can still create refund, penalty and platform-ban liability. No opened source quantifies the net business outcome.
- **Grade:** C (reasoned from F03 plus official sources; the net-revenue question is untested)
- **Sources:** [luguri2021shining], [ftc2022darkpatterns], [eu2023sweepdarkpatterns]
- **Effect size:** not reported.
- **Boundary conditions:** US and EU only.
- **Axes:** thin on all.
- **Caveats / contrary evidence:** Enforcement is uneven; many small businesses are never examined. That is a risk estimate, not an ethical argument.
- **Practical implication:** Advise on ethics first and legal exposure second; say plainly that long-run revenue data is missing.

### ethics-and-dark-patterns-F06: FTC 2022 staff report names four recurring tactic families
- **Claim:** The FTC staff report "Bringing Dark Patterns to Light" (15 Sept 2022) groups examples into: disguised ads and misleading practices (including fake countdown timers); hard-to-cancel subscriptions; buried terms and junk fees; tricking people into sharing data. It cites enforcement allegations (iCloudworx fake "from" lines, ABCmouse cancellation, LendingClub "no hidden fees" with fees in tooltips, Vizio data defaults). Also notes suits over products added to carts without consent.
- **Grade:** D (official position; allegations, not findings)
- **Sources:** [ftc2022darkpatterns] (press release read; PDF could not be text-extracted)
- **Effect size:** not applicable.
- **Boundary conditions:** US federal; staff report is not binding law.
- **Axes:** B2C vs B2B: consumer focus · products vs services: both · small vs large: applies to any seller · new vs established: n/a.
- **Caveats / contrary evidence:** Statute names (FTC Act s.5, ROSCA, TILA, EFTA) come from a fetch note on the PDF, not from the text I read.
- **Practical implication:** Fake timers, disguised ads, hidden fees and cancellation mazes are in the FTC's stated sights.

### ethics-and-dark-patterns-F07: US rule bans fake and bought reviews and fake followers (effective 21 Oct 2024)
- **Claim:** The FTC Rule on Consumer Reviews and Testimonials (16 CFR 465; announced 14 Aug 2024; effective 21 Oct 2024) prohibits: fake or false reviews and testimonials (including AI-generated, when known or should have been known); incentives conditioned on a sentiment; undisclosed insider reviews; company-controlled sites posing as independent; review suppression by threats or false accusation; and buying or selling fake social-media indicators (bot followers, views) to misrepresent influence. Civil penalties for knowing violations; no private right of action.
- **Grade:** D (official, dated)
- **Sources:** [ftc2024reviewsrule] (full Q&A page, dated Nov 2024; press release 14 Aug 2024), [ftc2023endorsementguides]
- **Effect size:** not applicable. Per-violation dollar amount not on pages I read (UNVERIFIED).
- **Boundary conditions:** US commerce; applies to B2B and B2C businesses as sellers.
- **Axes:** B2C vs B2B: both can be covered · products vs services: both · small vs large: applies to all, platforms hosting reviews generally not liable for users' reviews · new vs established: n/a.
- **Caveats / contrary evidence:** Rule's section on indicators applies to knowing or negligent misuse ("knew or should have known"); read the exact text. The Q&A says AI-generated stock avatars are not "consumer reviews" and the rule has no blanket ban on AI avatars in marketing.
- **Verifier:** Press release and Q&A re-opened: 14 Aug 2024 announcement, 16 CFR Part 465, effective 21 Oct 2024, six prohibited practices, civil penalties for knowing violations, no private right of action, hosts generally not liable: all confirmed. (V-V3)
- **Practical implication:** Never write, buy, or incentivise-by-sentiment a review; never buy followers. Honest alternative: ask every customer, show all reviews, disclose free products.

### ethics-and-dark-patterns-F08: FTC Endorsement Guides (2023 revision) require disclosure of material connections
- **Claim:** Endorsements must reflect honest experience; payment, free product or employment links must be disclosed clearly and conspicuously where viewers see them (vague hashtags, buried comments or platform tools alone may not be enough); selective solicitation and suppression of negative reviews are problematic; fake "likes" are deceptive for buyer and seller. Advertisers should train and monitor influencers. The Guides are not law themselves but violations can be pursued under s.5.
- **Grade:** D (official)
- **Sources:** [ftc2023endorsementguides] (abstract-level, first 100K characters)
- **Effect size:** n/a
- **Boundary conditions:** US.
- **Axes:** affects any business using creators or testimonials, B2C and B2B.
- **Caveats / contrary evidence:** Exact year-by-year content of the 2023 revision beyond this FAQ not read.
- **Practical implication:** Label paid or gifted posts; keep proof for any testimonial.

### ethics-and-dark-patterns-F09: US subscription law: ROSCA applies; the 2024 click-to-cancel rule was vacated; a new rulemaking began in 2026
- **Claim:** ROSCA (15 USC 8403) requires, for online negative-option sales, clear disclosure of material terms before collecting billing data, express informed consent, and simple cancellation. The FTC's 2024 "click-to-cancel" amendments to the Negative Option Rule were vacated in full by the Eighth Circuit on 8 July 2025 on procedural grounds (missing preliminary regulatory analysis). On 12 Feb 2026 the FTC formally restored the pre-2024 text of the rule to conform to the court decision (Federal Register 2026-02866). An ANPRM (announced 11 March 2026 per law-firm alerts; published 13 March 2026, FR 2026-04952; comments closed 13 April 2026) asks whether to amend the rule, including how cancellation mechanisms should work and whether B2B transactions should be covered. No proposed or final rule has followed as of 26 Nov 2026; the only later Federal Register items are housekeeping (Aug 2026 regulatory agenda; a 14 Oct 2026 Paperwork Reduction Act notice, FR 2026-20971, on the rule "as written before courts vacated" the 2024 rule). The 2024 requirements are not in force. The 1973 rule, s.5 and state auto-renewal laws still apply; FTC reported five new cases and six settlements since Jan 2025.
- **Grade:** B for the regulatory status (official records read at source; aligned with business-models F11, market-iran F23 and context/markets/us.md); legal text, not an empirical effect
- **Sources:** [rosca2010usc8403], [law2025clicktocancel], [law2026negoptionanprm], [ftc2026negoptionanprm] (full Federal Register text; added by verifier), [ftc2026conformingrule] (abstract; added by verifier), [ftc2026negoptionpra] (full; added by V8a), [ftc2026negativeoption] (FTC rule page; added by V8a)
- **Effect size:** n/a
- **Boundary conditions:** US; B2C subscriptions; ANPRM asks about B2B coverage but this is only a question.
- **Axes:** B2C vs B2B: mostly consumer · products vs services: subscriptions and memberships · small vs large: applies to any seller · new vs established: n/a.
- **Caveats / contrary evidence:** Law-firm sources differ on whether the FTC will re-propose a rule of the same scope.
- **Verifier:** ANPRM opened on the Federal Register: ROSCA's three duties, the "five cases, six settlements since January 2025" line and the B2B question all confirmed. The court decision is Custom Communications, Inc. v. FTC, 142 F.4th 1060 (8th Cir. 2025), vacatur for failure to issue a preliminary regulatory analysis (per the FTC's Feb 2026 rule); the 8 July 2025 day is from law-firm alerts, opinion itself not opened. Added the Feb 2026 conforming rule. (V-V3)
- **Verifier:** Cross-domain consistency (V8a, FTC lines only). Federal Register API and the FTC rule page rechecked 26 Nov 2026: no step after the ANPRM except a PRA notice (14 Oct 2026) and the Aug 2026 regulatory agenda. The same status sentence and the same source ids now appear in business-models F11, market-iran F23 and context/markets/us.md; those files dropped the bundled id federalregister2026negativeoption in favour of this file's [ftc2026conformingrule] and [ftc2026negoptionanprm]. Grade changed from D to B for the status claim so the same fact carries one grade across domains. (V-V8a)
- **Practical implication:** Even without the vacated rule, "easy to sign up, hard to cancel" remains actionable. Offer cancellation by the same channel as sign-up.

### ethics-and-dark-patterns-F10: US junk-fee rule is narrow (tickets and short-term lodging)
- **Claim:** The FTC final Rule on Unfair or Deceptive Fees (Federal Register 10 Jan 2025) was narrowed to live-event tickets and short-term lodging and requires total-price display and truthful fee disclosure. It is codified at 16 CFR Part 464 and took effect 12 May 2025 (Federal Register record). In 2026 the FTC opened two further fee rulemakings, both at an early stage: rental housing fees (proposal published 13 March 2026) and an ANPRM on fees in online food delivery (16 April 2026; comments closed 18 May 2026). Whether the 2025 rule has been challenged was not checked.
- **Grade:** D
- **Sources:** [ftc2025feesrule] (Federal Register abstract and dates), [ftc2026fooddeliveryfees] (Federal Register abstract; added by verifier)
- **Effect size:** n/a
- **Boundary conditions:** US; two industries. Drip pricing in other sectors falls under general s.5 deception.
- **Axes:** services-heavy rule; others thin.
- **Caveats / contrary evidence:** The earlier date disagreement is resolved: the Federal Register gives 12 May 2025.
- **Verifier:** Effective date and scope confirmed from the Federal Register API; 2026 follow-on rulemakings added. (V-V3)
- **Practical implication:** Show the total price up front everywhere; it is required by rule for tickets and lodging and is the safe default elsewhere.

### ethics-and-dark-patterns-F11: EU law already covers dark patterns through DSA Art. 25, the UCPD and the Omnibus Directive
- **Claim:** DSA Art. 25 (Regulation 2022/2065) bars online platforms from designing interfaces that deceive or manipulate users or materially distort free, informed choice (para 1); it does not apply to practices already covered by the UCPD or GDPR (para 2); the Commission may issue guidelines on prominence of choices, repeated asking, and making ending a service harder than subscribing (para 3). The Commission's UCPD Notice (17 Dec 2021) addresses dark patterns, reviews and influencer marketing; the Omnibus Directive 2019/2161 applied from 28 May 2022 and added, among other things, fake-review rules and a price-reduction rule (new Art. 6a of Directive 98/6/EC: the "prior price" is the lowest price applied in a period of at least 30 days before the reduction; Member States may vary this for perishable goods and products on the market under 30 days). For infringements subject to coordinated CPC action, Member States must make the maximum fine at least 4% of the trader's annual turnover in the Member States concerned.
- **Grade:** D (official legal texts)
- **Sources:** [eu2022dsa], [eu2021ucpdguidance], [eu2019omnibus], [eu2011crdart22] (added by V8b)
- **Effect size:** n/a
- **Boundary conditions:** EU consumers; DSA Art. 25 targets online platforms (not every shop), UCPD covers all B2C traders.
- **Axes:** B2C vs B2B: consumer law · products vs services: both · small vs large: DSA obligations for platforms; UCPD for all · new vs established: n/a.
- **Caveats / contrary evidence:** Scholars argue the DSA/UCPD split is fragmented (a Cambridge article was only seen in a search snippet).
- **Verifier:** DSA Art. 25 (all three paragraphs) and the Omnibus Directive (Art. 6a, the 4% fine recital, application from 28 May 2022) read in the official text via the EU Publications Office; the 4% fine is no longer UNVERIFIED. The UCPD Notice was not re-opened. (V-V3)
- **Practical implication:** Any business selling to EU consumers should treat fake discounts (compare only to the 30-day lowest price) and fake reviews as unlawful.
- **Verifier:** Added Consumer Rights Directive 2011/83/EU Art. 22 (text read via the UK National Archives copy of the EU directive; later EU amendments to this article not checked): before the consumer is bound, the trader must obtain express consent to any extra payment beyond the main price, and if consent was inferred from a default option the consumer had to reject, the consumer is entitled to a refund of that payment. This is the EU legal basis for the "preselected add-ons" row of the Do-not-use list and limits the default advice in persuasion-science-F09. (V-V8b)

### ethics-and-dark-patterns-F12: A Digital Fairness Act was proposed on 11 Nov 2026 and is not yet law
- **Claim:** On 11 Nov 2026 the Commission adopted a proposal for a regulation "on promoting fair business-to-consumer practices in the offline and digital single market" (COM(2026) 1100, 2026/0356(COD)) that repeals and replaces the UCPD with a directly applicable regulation covering all B2C traders, not only platforms. Its Annex I adds a Part III blacklist of ten dark patterns (items 53-62): false availability or popularity claims; persistent scarcity messages through checkout; defaults the consumer must reject or inferred consent to add-ons; presenting refusal as the wrong choice; false impression of no other option; repeated requests after a choice is made; misleading or double-negative choice wording; price or renewal terms shown less prominently; fake notifications that someone contacted you; and making refusal or withdrawal disproportionately harder. Per the Commission Q&A, it also requires a simple, unambiguous cancellation option for digital contracts, reminders before free trials end or subscriptions renew, active confirmation before a trial converts to paid, and clear disclosure by paid influencers. Fines: Member States must set maxima of at least 4% of turnover in the Member States concerned; the Commission could fine up to 6% of worldwide turnover in cases it investigates under the revised CPC Regulation (widespread cases, not SMEs). It would apply 12 months after entry into force. It now goes to Parliament and Council; details can change.
- **Grade:** D (official proposal text, not law)
- **Sources:** [eu2026dfa] (proposal, annex and Q&A read on commission.europa.eu)
- **Effect size:** n/a
- **Boundary conditions:** EU; proposal stage; the earlier "Digital Fairness Fitness Check" (2024) is not separately opened (UNVERIFIED).
- **Axes:** B2C; applies to products and services; thresholds for small firms not seen.
- **Caveats / contrary evidence:** Sources differ on minor-protection details. The 6% figure applies only to Commission-led enforcement in widespread cases, not to every breach.
- **Verifier:** Date and content now confirmed from the Commission's own DFA page ("On 11 November, the Commission adopted..."), the proposal PDF (dated Brussels, 11.11.2026), Annex I Part III and Q&A QANDA/26/2408. Corrected the fine description and replaced the law-firm sourcing. A specific "terminate contract" button was not found in the DFA text searched; the Q&A describes a "cancellation option". (V-V3)
- **Practical implication:** The blacklist matches the do-not-use list below; building honestly now avoids rework.

### ethics-and-dark-patterns-F13: Platform ad rules ban deceptive pricing, fake popularity and false results, but exact pages need re-checking
- **Claim:** Meta Ad Standards name deceptive pricing, unauthorized endorsements and guaranteed investment returns as examples of Prohibited Commercial Practices (undated page; fake urgency and scarcity are not mentioned there); Meta's Inauthentic Behavior standard (latest version 11 Dec 2025) bans networks delivering fake engagement to look authentic and inauthentic audience building. Meta's personal-attributes and branded-content pages could not be opened (404), so those items are UNVERIFIED. TikTok's misleading-content ad policy bars promising or exaggerating results, ad and landing-page mismatch on price or discount, fake buttons and clickbait, misleading before-and-after comparisons, and unlabelled significantly AI-altered media; I could not see TikTok rules on fake engagement or false urgency (page truncated).
- **Grade:** D (official, undated or dated as stated)
- **Sources:** [meta2026prohibitedcommercial], [meta2025inauthentic], [tiktok2026misleadingads]
- **Effect size:** n/a
- **Boundary conditions:** policies change often; Instagram is filtered in Iran, so Iranian users reach it via circumvention tools; I found no source showing Meta enforces differently by country (UNVERIFIED, not searched).
- **Axes:** all business types are subject; local-small thin.
- **Caveats / contrary evidence:** Meta's own ad-standards index did not show the category names I expected, so earlier names ("Unacceptable Business Practices") may be outdated.
- **Verifier:** Meta Prohibited Commercial Practices (no date shown) and Inauthentic Behavior (latest dated version 11 Dec 2025) re-opened; contents confirmed, "guaranteed returns" narrowed to "guaranteed investment returns". TikTok page re-opened: now shows "Last updated: November 2026"; before-and-after, price/discount mismatch and AIGC sections confirmed. (V-V3)
- **Practical implication:** Match price and offer between ad and landing page, avoid guaranteed-result and before/after claims, and never buy engagement.

### ethics-and-dark-patterns-F14: Iran has a consumer law and an e-commerce law that both prohibit misleading advertising, with fines
- **Claim:** Consumer Rights Protection Law (approved 15 Mehr 1388, about Oct 2009): suppliers must give a sales invoice and information on type, quality, quantity and dates; forced bundling is banned (Art. 3); prices must be displayed visibly (Art. 5); Art. 7 bans false advertising and false information that deceives consumers, with a 2011 cabinet regulation listing 17 forms (per search snippet, UNVERIFIED); Art. 19 sets fine up to twice the loss for violations of Arts. 3 to 8 that cause harm. Electronic Commerce Law (2003, 1382): Art. 33 to 35 pre-contract information (specs, identity, address, all costs, offer validity, terms), Art. 37 at least seven working days to withdraw in distance sales without reason (consumer bears only return cost), Art. 46 voids unfair terms, Art. 50 bans misleading advertising on quantity or quality, Arts. 52 to 54 require clear information and a visible identity of the beneficiary, Art. 55 lets consumers opt out of ads. Fines: Arts. 33 to 37, 165,000,000 to 660,000,000 rials; Arts. 39 and 50 to 55, 330,000,000 to 825,000,000 rials (per a page stating a 1403/2024 cabinet update; UNVERIFIED against the gazette).
- **Grade:** D (legal text read from Persian legal-text sites, not the official gazette)
- **Sources:** [iran1388consumerlaw], [iran1382ecommerce]
- **Effect size:** n/a
- **Boundary conditions:** Iranian jurisdiction; how often and against whom these are enforced for small Instagram sellers is not covered by any source I opened.
- **Axes:** B2C vs B2B: consumer protection; B2B thin · products vs services: both · small vs large: guild and e-commerce enforcement practices unknown · new vs established: n/a.
- **Verifier:** Not re-checked. Official Majlis Research Center site (rc.majlis.ir) was reachable but its search did not return these laws in the time available; all article numbers and fine amounts remain as read from secondary Persian legal sites, UNVERIFIED against the gazette. (V-V3)
- **Caveats / contrary evidence:** I could not check (1) Iranian rules on online ads or e-namad licensing, (2) the Ministry of Culture and Islamic Guidance ad rules, (3) whether Iranian law has any rule on fake countdowns or reviews specifically. All UNVERIFIED and not searched.
- **Practical implication:** Fake discounts, false quality claims, hidden costs and no-refund distance sales are all potentially illegal in Iran independently of Instagram's own rules; an Iranian lawyer should confirm for each business.

### ethics-and-dark-patterns-F15: The ethics line is "does it engage the person's capacity to decide, or bypass it"
- **Claim:** Sunstein (2016) defines manipulation as influence that does not sufficiently engage or appeal to people's capacity for reflective and deliberative choice. He treats it as an autonomy and dignity harm, says the norm is a rule of thumb that can mislead when a well-informed influencer truly cares about the chooser, and notes it is hard to regulate as such. A reply in the same issue (Alba and Zheng) doubts actionable policy follows.
- **Grade:** D
- **Sources:** [sunstein2016manipulation] (abstract)
- **Effect size:** n/a
- **Boundary conditions:** philosophical and legal argument; US.
- **Axes:** none tested.
- **Caveats / contrary evidence:** Definitions contested; see Mathur 2021 [mathur2021whatmakes].
- **Verifier:** Sunstein abstract re-opened (CrossRef): definition, autonomy/dignity and welfarist-heuristic points confirmed. The Alba and Zheng reply was not re-opened. (V-V3)
- **Practical implication:** Test: would the customer still choose it if they saw exactly what you were doing and why? If not, do not use it.

## Frameworks (grade D)
- **Persuasion vs manipulation test (Sunstein 2016, Mathur et al. 2021):** persuasion supplies reasons, true information and easy choice; manipulation exploits bias, hides information, or makes refusal costly. Useful as a pre-launch check; not empirically validated. [sunstein2016manipulation], [mathur2021whatmakes]
- **Five-category taxonomy (Gray et al. 2018):** nagging, obstruction, sneaking, interface interference, forced action. Useful for audits. [gray2018darkpatterns]
- **Symmetry rule of thumb (my synthesis from ROSCA, DSA Art. 25(3) and the DFA proposal):** make ending, refusing and changing a choice as easy as starting it. Not a source finding by itself.

## Differences by business type
- **B2C vs B2B:** Nearly all evidence and regulation is consumer-facing. FTC reviews rule and Endorsement Guides can still touch B2B testimonials; the 2026 FTC ANPRM merely asks whether to cover B2B subscriptions. B2B ethics evidence: none found.
- **Products vs services:** Experiments used a subscription service; crawl used product pages; subscription and cancellation rules matter most for services.
- **Small/local vs large:** Prevalence studies cover popular sites. Enforcement against small sellers is not documented in anything I opened. DSA Art. 25 targets platforms; UCPD and Iranian laws apply to any seller.
- **New vs established:** Nothing tested.
- **Iran and non-Western:** Only legal texts, no behavioural or enforcement evidence.

## Open disagreements
- Whether the FTC will re-propose a click-to-cancel-style rule: law-firm sources differ [law2025clicktocancel], [law2026negoptionanprm].
- Whether "manipulation" can be defined well enough to regulate: Sunstein vs commentators [sunstein2016manipulation].

## Myths (grade X)
### ethics-and-dark-patterns-M01: "Dark patterns always increase revenue"
- **Popular version:** Fake urgency, scarcity and hidden steps are free conversion wins.
- **What the evidence says:** They raise one-shot acceptance in a US experiment (11% to 26-42%), but aggressive versions cause anger and dropout, and no source I opened measures long-run revenue, refunds or brand trust. Regulators in the US and EU target them.
- **Grade:** X (as "always"; effect on acceptance is C)
- **Sources:** [luguri2021shining], [ftc2022darkpatterns], [eu2023sweepdarkpatterns]
- **Narrower true version:** Dark patterns can raise short-run conversion in lab settings (grade C).

### ethics-and-dark-patterns-M02: "Fake countdown timers and fake scarcity are just a marketing technique, not a legal risk"
- **Popular version:** Everyone does it, so it's fine.
- **What the evidence says:** The FTC report lists fake countdown timers as a deceptive tactic; the EU sweep checked and flagged them on 42 sites; the DFA proposal would blacklist false availability claims. In the one experiment that tested it, a "must act now" urgency message did not even raise purchases of a costly service [luguri2021shining].
- **Grade:** X
- **Sources:** [ftc2022darkpatterns], [eu2023sweepdarkpatterns], [eu2026dfa]
- **Narrower true version:** A timer tied to a real, enforced deadline is a genuine deadline (honest alternative), not a dark pattern. (grade D)

## Do-not-use list
Law references: US (F06-F10), EU (F11-F12), Iran (F14); check local counsel.
| Tactic | Why deceptive | Legal/platform/trust risk | Honest alternative |
|---|---|---|---|
| Fake scarcity / fake low-stock | Invents a false fact about availability | DFA blacklist proposal (F12); FTC deception (F06); Iran Consumer Law Art. 7, E-Commerce Art. 50 (F14) | Show real stock, or real production limits and real dates |
| Fake countdown timers | Timer resets or has no real deadline | FTC 2022 report; EU sweep flagged 42 sites; urgency did not raise purchases in Luguri Study 2 (F06, F01, F03) | Real deadline that actually ends; state it in dates |
| Invented reviews, numbers, testimonials | False statements of experience | FTC reviews rule since 21 Oct 2024 (F07); EU Omnibus (F11); Iran Art. 7/50 | Ask every buyer; publish all reviews; show real counts |
| Fake social-proof notifications ("12 bought in the last hour") | Fabricated popularity | FTC fake indicators; DFA "popularity claims"; Meta inauthentic behavior (F07, F12, F13) | Show real recent orders or none |
| Hidden costs / drip pricing | Total price revealed late | FTC fees rule (tickets/lodging), s.5, Iran E-Commerce Art. 33 d (F10, F14) | Show total price including fees up front |
| Confirmshaming | Guilt-wording on the decline button | Gray taxonomy "interface interference" (F02); DFA blacklist item 56 (F12) | Neutral "No thanks" |
| Roach-motel cancellation / forced continuity | Easy to join, hard to leave; surprise renewals | ROSCA; FTC cases; DSA Art. 25(3)(c); DFA blacklist item 62 and cancellation-option proposal (F09, F11, F12) | Cancel in the channel you sold in; reminders before renewal |
| Sneak-into-basket / preselected add-ons | Charges without active choice | EU Consumer Rights Directive Art. 22 bars inferring consent to extra payments from pre-ticked defaults (F11); FTC report notes cart additions; DFA draft cites pre-ticked add-ons (F06, F12); Iran forced bundling Art. 3 (F14) | Opt-in checkboxes, unticked |
| Disguised ads / undisclosed sponsorship | Hides who benefits | Endorsement Guides; Iran E-Commerce Art. 53; DFA labels (F08, F12, F14) | Label "ad" or "paid partnership" plainly |
| Nagging | Repeated prompts wear down refusal | DSA Art. 25(3)(b); DFA blacklist item 58 (F11, F12) | Ask once; remember the answer |
| Trick questions | Double negatives so refusal looks like consent | Luguri used it in the aggressive arm; DFA blacklist item 59 (F03, F12) | Plain yes/no wording |
| Bait-and-switch | Advertise one thing, deliver another | Meta/TikTok inconsistency rules; Iran Art. 7/50 (F13, F14) | Ad and landing page match on price, offer and result |

Personal reminder for the advisor: do not offer these even if the client asks; offer the honest alternative and say conversion data does not show they are cost-free.
