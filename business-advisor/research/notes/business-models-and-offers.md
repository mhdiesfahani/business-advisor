# Business models, offers and unit economics: research notes
_Agent: domain 4. Compiled 2026-11-26. Verified by V5b 2026-11-26. Sources: 39 (3 added by verifier; V8a split one bundled Federal Register id into two and added one). Findings: A 2, B 4, C 13, D 4, X 4 (myths)._

## Scope and what's thin
Covered: flat-rate and subscription behaviour, billing/prepayment, free pricing and freemium, servitization and the service paradox, CLV and unit-economics limits, guarantees and signalling, returns, choice overload, productisation, and the Hormozi-style offer framework.
Tool limits in this run: OpenAlex, Crossref and Semantic Scholar rate-limited me and web search was exhausted, so most sources are **abstract level only**. Effect sizes are given only where the abstract stated them. Elsevier and Springer full texts were not reachable. Two sources (Janakiraman 2016, Schulz 2015) and the productisation review were seen as metadata only, so I cite them as pointers and state no findings from them.
Thin or empty: retainer vs project billing, marketplaces, usage-based pricing for services, productised services, lock-in and "rent" perception of subscriptions, and anything on small web/AI studios or Iranian SMEs. The literature is mostly US/EU, B2C or large manufacturers. Ramanujam & Tacke, *Monetizing Innovation* was **not opened** (its official domain now redirects to an unrelated site), so it is not cited.
**Verifier (V5b) on gaps:** nothing in this file is evidence about retainer vs project billing, productised services, lock-in or switching costs, marketplaces, small studios or agencies, or Iranian businesses. Every recommendation on those topics is judgment (grade D) and must be labelled so. The servitization thresholds come from large listed manufacturers; the "free vs paid" use evidence comes from development-economics health products.

## Findings

### bmo-F01: Customers often pick flat-rate contracts that cost them more, and this does not hurt the seller
- **Claim:** In billing-plan choice, many users prefer a flat rate even when pay-per-use would be cheaper. The flat-rate bias is more regular and persistent than the opposite bias. Lambrecht and Skiera report it did not significantly raise churn, so it raised short- and long-run profit; the opposite (pay-per-use bias) raised churn. In US health clubs, members on a flat fee of over $70 a month attended about 4.3 times a month, paid over $17 per expected visit when a 10-visit pass cost $10, and forwent about $600 over their membership; 80% of monthly members would have done better paying per visit.
- **Grade:** B
- **Sources:** [lambrecht2006paying] (full text opened), [dellavigna2006gym] (full text opened)
- **Effect size:** Gym: 4.3 visits/month, >$17 per visit vs $10, ~$600 forgone (7,752 members, 3 clubs, 3 years). Lambrecht and Skiera (10,882 customers of one European internet service provider, transactional + survey data): on their first criterion, 46-48% of customers on the relevant tariffs showed a flat-rate bias vs 6-9% a pay-per-use bias.
- **Boundary conditions:** B2C; internet access (one European ISP, 3 data sets) and gyms (US); archival plus survey; consumers' usage is uncertain and they like insurance against bills.
- **Axes:** B2C vs B2B: both studies are consumer; no B2B evidence seen · products vs services: services with variable usage · small/local vs large: large providers · new vs established: not tested.
- **Caveats / contrary evidence:** Lambrecht and Skiera attribute the bias to insurance, "taxi meter" and overestimation effects. Not evidence that businesses should hide usage. Earlier telephone-tariff work is mixed: Kridel et al. (1993) found ~65% of flat-rate choosers would have saved on measured service, but Miravete (2002) found the reverse pattern (12% wrongly on flat rate vs 67% wrongly on measured service) (both as summarised inside [lambrecht2006paying]; not opened separately). So the flat-rate bias is common but not universal.
- **Practical implication:** Fixed monthly or annual fees are easier to sell than metered ones, but the revenue relies partly on customers who under-use, which is a retention risk once they notice.
- **Verifier:** Opened both full texts; confirmed figures, added the ISP context and prevalence figures, the 80% figure and the contrary Miravete result reported in Lambrecht's own review. Grade B kept (two independent large field datasets) (V-V5b)

### bmo-F02: Monthly auto-renewing contracts kept members enrolled longer than annual ones in one gym dataset, largely through slow cancelling
- **Claim:** Members who started on an auto-renewing monthly contract were about 17% (relative) more likely to still be enrolled around month 14-15 than members who started on an annual contract, even though monthly members paid more for the right to cancel. The authors explain this mainly by overconfidence: members overestimate future attendance and how promptly they will cancel. The average lag between last visit and cancellation was over two full months.
- **Grade:** C
- **Sources:** [dellavigna2006gym] (full text opened)
- **Effect size:** Survival with the annual contract 39.8%; starting on the monthly contract raised it by 4.8 percentage points (no controls) to 6.6 points (with controls), i.e. ~17% relative. "Survival" counts renewal into either flat-rate contract. Mean lag from last attendance to cancellation: 2.31 full months.
- **Boundary conditions:** 3 US health clubs, 7,752 members, 3 years (data from the late 1990s-early 2000s); B2C; consumption-based service with auto-renewal.
- **Axes:** B2C vs B2B: B2C only · products vs services: service · small/local vs large: chains · new vs established: n/a.
- **Caveats / contrary evidence:** Single dataset. High-attendance users sorted into the annual contract, which biases against the monthly result. The extra "retention" partly reflects members paying while not attending, so it is not a sign of delivered value, and that kind of inertia is the target of cancellation rules (see F11 and Do-not-use).
- **Practical implication:** Do not assume a yearly-only plan retains better than a monthly option, and do not read auto-renewal retention as satisfaction; track usage alongside renewals.
- **Verifier:** Opened the full text. The "17%" is a relative increase in survival (~6.6 points on a ~40% base), not percentage points; added the cancellation lag and sorting caveat; removed the implication that monthly plans retain better "when the service is actually used", which the data do not show (V-V5b)

### bmo-F03: The pull of a prepayment fades with time, so yearly prepaid value is "forgotten" before renewal
- **Claim:** When costs come well before benefits, people gradually adapt to the historic cost ("payment depreciation"), weakening its sunk-cost pull on later consumption.
- **Grade:** C
- **Sources:** [gourville1998payment] (abstract)
- **Effect size:** Not seen (abstract reports evidence across several experiments).
- **Boundary conditions:** Lab experiments with consumer transactions; B2C; direction only.
- **Axes:** B2C vs B2B: B2C lab · products vs services: both · small/local vs large: n/a · new vs established: n/a.
- **Caveats / contrary evidence:** [schulz2015advance] studies advance payment and satisfaction (title only seen; findings not read). No B2B or renewal-invoice test found.
- **Practical implication:** A yearly fee paid once feels most acceptable right after payment and least acceptable at renewal. Send value reminders during the year, not only an invoice at the end. (The renewal-timing advice is an inference; the experiments measured consumption of a prepaid benefit, not renewal.)
- **Verifier:** Abstract re-opened; metadata and direction confirmed. Replication search could not be completed (OpenAlex, Semantic Scholar and CrossRef all rate-limited; web search budget exhausted); no replication or failure found. Grade C kept (V-V5b)

### bmo-F04: Plan length changes which marketing levers work (one content provider)
- **Claim:** For an online content firm moving to paid, price promotions worked better for new monthly than yearly subscriptions, while email and search referrals worked better for yearly subscriptions.
- **Grade:** C
- **Sources:** [pauwels2008free] (abstract)
- **Effect size:** Not seen.
- **Boundary conditions:** One US online content provider; B2C; archival time series.
- **Axes:** B2C vs B2B: B2C · products vs services: digital content · small/local vs large: one mid-size firm · new vs established: business-model switch of an established site.
- **Caveats / contrary evidence:** Single firm; no billing-frequency experiment. I found **no experimental evidence on yearly-only vs monthly options for services** (gap).
- **Practical implication:** Offer a monthly option as an entry door and a yearly option as the committed default; do not assume one billing frequency suits both acquisition and retention.

### bmo-F05: Moving a free offer to fee costs reach, and that loss has to be priced in
- **Claim:** Charging for part of formerly free content reduced free subscribers and weakened search and email referral traffic; growth in free subscribers before the move helped the transition's success.
- **Grade:** C
- **Sources:** [pauwels2008free] (abstract)
- **Effect size:** Not seen.
- **Boundary conditions:** One online content provider; B2C.
- **Axes:** B2C vs B2B: B2C · products vs services: digital content · small/local vs large: small-mid · new vs established: established site changing model.
- **Caveats / contrary evidence:** Different from freemium by design (the firm removed free content).
- **Practical implication:** Introducing a charge later is harder than starting with one; if a free offer is planned to become paid, plan the transition from the start.

### bmo-F06: "Free" is over-valued in choices compared with a tiny positive price
- **Claim:** Lowering a cheaper option from a small positive price to zero shifted many more participants to it, as if free added benefit beyond saved cost. A field regression-discontinuity study of Swedish prescription-drug choices found the same direction: when patients' copay for the cheapest equivalent drug fell to zero, fewer chose the non-cheapest drugs than the price change alone would predict. Affect is the likely driver in the lab work (single study; mechanism grade C).
- **Grade:** B (for "a zero price shifts choice more than the price difference implies"); C for the mechanism
- **Sources:** [shampanier2007zero] (abstract), [ching2021zeroprice] (abstract; added by verifier)
- **Effect size:** Lab: "dramatically" more choose the cheap option; numbers not seen. Field: the zero-price effect cut choice shares of non-cheapest drugs by 12-13% (full sample), 39-48% (new diagnoses) and 23-25% (switchers).
- **Boundary conditions:** Lab, consumer products, one-shot choices (Shampanier); Swedish patients choosing between therapeutically equivalent drugs (Ching).
- **Axes:** B2C vs B2B: B2C; B2B not tested · products vs services: products · small/local vs large: n/a · new vs established: n/a.
- **Caveats / contrary evidence:** Shows demand for free; says nothing about later paid conversion or commitment.
- **Practical implication:** A free first deliverable will win attention; whether it leads to a paying relationship is a separate question that these studies cannot answer.
- **Verifier:** Added an independent field study opened at abstract level (found while checking for replications), so the direction of the zero-price effect is now supported by lab and field evidence; grade raised to B for the choice shift only (V-V5b)

### bmo-F07: In development-health field experiments, paying did not itself make people use a product more; whether price screens for need is contested
- **Claim:** Two randomised field experiments with two-stage pricing found no consistent sunk-cost effect: the price a household actually paid did not raise its use of the product. Only one of them tested free distribution: in Kenya, pregnant women who got free bed nets were no less likely to use them than those who paid subsidised prices, and uptake fell 75% when the price rose from 0 to $0.75. The two disagree on screening: in Zambia (water disinfectant, positive prices only) higher prices screened for higher-use households, while in Kenya women paying more were no sicker (measured by anaemia), i.e. no screening on need.
- **Grade:** B for "the act of paying does not raise use" (two field RCTs); C for "free items are used as much as paid ones" (one RCT, imprecise); contested for screening
- **Sources:** [cohen2010free] (full text opened), [ashraf2010higher] (abstract)
- **Effect size:** Uptake -75% from $0 to $0.75 (Kenya). Usage: no significant difference between free and paid; Cohen and Dupas say the usage sample was small because uptake was low at higher prices, limiting precision. Other sizes not seen.
- **Boundary conditions:** Randomised field experiments in Kenya (insecticide-treated bed nets at 20 prenatal clinics, prices up to about 90% subsidised) and Zambia (door-to-door sale of a water purification product); low-income consumer households; health products with large public benefits; **not a business or business-service context**.
- **Axes:** B2C vs B2B: B2C only · products vs services: physical health products · small/local vs large: n/a · new vs established: n/a.
- **Caveats / contrary evidence:** Transferring this to B2B services (e.g. a free website build) is a **big leap**: the products are cheap, heavily subsidised, need-driven health goods; business buyers also spend time and attention and face procurement logic, none of which these studies model. Cohen and Dupas note the Zambian product lasts about a month and was not offered free, which may explain the different findings.
- **Practical implication:** Do not cite "people only value what they pay for" as evidence; equally, do not cite these studies as proof that free business services get used. Whether a price filters out poor-fit clients is unsettled, so qualify clients directly before giving work away.
- **Verifier:** Corrected a misattribution: the original said "in two field experiments free products were used as much as charged ones", but Ashraf et al. did not include a zero price (confirmed in Cohen and Dupas' full text). Split the grade, added the screening disagreement and the precision caveat, and strengthened the B2B-transfer warning (V-V5b)

### bmo-F08: Adding a second paid version can lift sales of the existing paid product in freemium (one randomised field test)
- **Claim:** In a randomised field experiment with a content provider offering free PDFs and paid paperbacks, titles with an additional paid version (e-book or hardcover) sold more paperbacks; the effect was stronger for popular or cheaper titles, and the e-book's effect was larger when its price was closer to the paperback's. Customer-level analysis showed compromise and attraction effects.
- **Verifier:** Abstract re-opened. The added option was not always higher-priced (the e-book could be cheaper), so the title was narrowed from "higher-priced option" to "second paid version" (V-V5b)
- **Grade:** C
- **Sources:** [gu2018freemium] (abstract); [kumar2014freemium] (HBR pointer; only the intro was opened, no conversion data seen)
- **Effect size:** Not seen.
- **Boundary conditions:** Online book provider; B2C; one field experiment.
- **Axes:** B2C vs B2B: B2C · products vs services: products · small/local vs large: not stated · new vs established: not stated.
- **Caveats / contrary evidence:** No general freemium conversion benchmark verified here. Industry conversion benchmarks were not used because their method could not be checked.
- **Practical implication:** In a free-plus-paid structure, a clear premium tier can make the mid tier look better; test it, don't assume it.

### bmo-F09: Moving into services is associated with slightly better performance on average, but results vary widely
- **Claim:** Two meta-analyses of the servitization literature find a small positive average correlation between service strategy and firm performance, with very high heterogeneity: results depend on how servitization and performance are measured, on industry and on region. When servitization is measured as the share of revenue from services, the pooled correlation is not significant.
- **Grade:** A (for "small positive average association, highly heterogeneous, not causal")
- **Sources:** [wang2018servitization] (full text opened; 41 articles), [faramarzi2023servitization] (abstract summary via RePEc; 85 studies, 379 effect sizes)
- **Effect size:** Wang et al.: pooled r = 0.179 (95% CI 0.127-0.230), I² = 96.3%; financial performance r = 0.156. By measure: service orientation 0.305, service offering 0.179, service breadth 0.125, **service revenue 0.087 (CI -0.032 to 0.203, n.s.)**. Not significant in non-traditional-manufacturing industries or in "global" samples. Faramarzi et al.: positive overall effect; pooled size not seen.
- **Boundary conditions:** Mostly manufacturers, B2B, Western and Asian samples; observational, largely survey-based.
- **Axes:** B2C vs B2B: B2B-dominated · products vs services: product firms adding services · small/local vs large: mostly large/listed · new vs established: established manufacturers.
- **Caveats / contrary evidence:** Correlational; survivorship and selection. Wang et al. tested publication bias only with a funnel plot and fail-safe N, which are weak checks. The non-significant result for service revenue share fits the non-linear pattern in F10.
- **Practical implication:** A product firm adding paid services can be worth it, but the average is small and hides firms that lose money.
- **Verifier:** Opened Wang et al. in full and added the pooled effect, heterogeneity and the non-significant revenue-share result; claim narrowed to "small, heterogeneous association". Faramarzi et al. is JAMS 52(4), 2024 (online 2023); its "random-effects/heterogeneity" detail could not be re-seen and was removed (V-V5b)

### bmo-F10: The "service paradox": in large firms, returns from services lag until services reach scale
- **Claim:** Manufacturers that expand service offerings often do not get the returns they expect at first. In 477 publicly traded manufacturers (1990-2005), firm value (Tobin's q) stayed flat or fell slightly as service sales grew, until services reached a critical mass of roughly 20-30% of sales, after which the effect turned increasingly positive; effects were stronger for services related to the core business and when slack resources existed, and weaker when core products were in high-growth industries. In prepackaged software firms (1990-2006), service share and operating margin formed a convex curve: rising services went with falling margins until services were a majority of sales, after which more services helped. Among 129 bankrupt manufacturers, servitized ones had faced more bankruptcy risks (mostly internal) than non-servitized ones.
- **Grade:** B
- **Sources:** [fang2008service] (abstract), [suarez2013services] (abstract), [benedettini2015servitized] (abstract; 129 bankrupt firms: 75 servitized, 54 not), [gebauer2005service] (metadata only on re-check; abstract not reachable)
- **Effect size:** Threshold 20-30% of sales for firm value (Fang et al., large US-listed manufacturers); ~50% of sales for operating margin (Suarez et al., software). Others direction only.
- **Boundary conditions:** Publicly traded manufacturers and software firms; archival; US-heavy. The 20-30% threshold comes from **large listed manufacturers** and measures stock-market value, not profit or cash.
- **Axes:** B2C vs B2B: B2B · products vs services: product firms adding services · small/local vs large: large; **no evidence on small studios** · new vs established: established.
- **Caveats / contrary evidence:** Benedettini's sample is bankrupt firms only (no healthy comparison group). Meta-analysis (F09) is positive on average. Findings come from industrial firms; applying them to a web studio selling build plus care plans is an inference.
- **Practical implication:** Expect a dip in profit while a recurring-service line is being built and staffed; plan cash for it and keep the service tied to the core product. Do not quote "20-30%" as a threshold for a small firm.
- **Verifier:** Confirmed the 20-30% threshold is from Fang, Palmatier and Steenkamp (2008, J Marketing; 477 listed manufacturers; outcome Tobin's q). Suarez et al. is published in Management Science 59(2), 2013; metadata corrected. Gebauer et al.'s abstract could not be re-opened, so its sample detail ("30+ equipment makers") is UNVERIFIED and it no longer carries any claim. Grade B kept on Fang + Suarez + Benedettini (V-V5b)

### bmo-F11: Cancellation friction and "dark patterns" sign up more people but are a legal and trust risk
- **Claim:** In two large US experiments, mild dark patterns more than doubled sign-ups to a dubious service and aggressive ones roughly quadrupled them; aggressive patterns caused backlash, mild ones did not; less-educated people were more susceptible; hidden information, trick questions and obstruction worked best. US regulation (last_verified 2026-11-26): the FTC announced a final "Click-to-Cancel" amendment to its Negative Option Rule on 16 Oct 2024 (published 15 Nov 2024); the Eighth Circuit vacated it on 8 Jul 2025 on procedural grounds; on 12 Feb 2026 the FTC published a final rule restoring the rule as it stood before the 2024 amendment (FR 2026-02866). On 13 Mar 2026 the FTC published an advance notice of proposed rulemaking (announced 11 Mar; FR 2026-04952; comments closed 13 Apr 2026). No proposed or final rule has followed as of 26 Nov 2026; the only later Federal Register items are housekeeping (Aug 2026 regulatory agenda; a 14 Oct 2026 Paperwork Reduction Act notice, FR 2026-20971, on the rule "as written before courts vacated" the 2024 rule). So the 2024 click-to-cancel requirements are **not in force** federally; the older prenotification negative-option rule, ROSCA and state auto-renewal laws are.
- **Grade:** C (experiments); regulatory status B (official records read at source, dated)
- **Sources:** [luguri2021shining] (abstract), [ftc2026negativeoption] (full page), [ftc2026conformingrule] (abstract), [ftc2026negoptionanprm] (full), [ftc2026negoptionpra] (full; added by V8a)
- **Effect size:** >2x (mild), almost 4x (aggressive) likelihood of signing up.
- **Boundary conditions:** US adults, representative-sample online experiments; B2C. Other US federal and state auto-renewal laws, and EU or Iranian rules, were not checked here; **re-check status before advising** (stale after 90 days).
- **Axes:** B2C vs B2B: B2C; B2B rules differ · products vs services: subscription services · small/local vs large: all sellers to US consumers · new vs established: n/a. Iranian law not researched here.
- **Caveats / contrary evidence:** Short-term sign-ups are not retention or lifetime value.
- **Practical implication:** Make cancelling as easy as signing up. Do not use obstruction as a retention tool.
- **Verifier:** The original said the Feb 2026 notice "proposed revising" the rule and that status was unclear. The Federal Register shows the Feb 2026 action was a final rule restoring the pre-2024 text after courts vacated the 2024 rule (an Oct 2026 FTC notice also refers to the rule "as written before courts vacated the final rule promulgated on November 15, 2024"). Status corrected; Luguri and Strahilevitz is J Legal Analysis 13(1), 2021 (V-V5b)
- **Verifier:** Cross-domain consistency. The status wording is now identical in business-models F11, market-iran F23, context/markets/us.md and ethics-and-dark-patterns F09, checked against the Federal Register API and the FTC rule page on 26 Nov 2026. The "Oct 2026 FTC notice" V5b mentions is the 14 Oct 2026 PRA notice (FR 2026-20971): housekeeping, not a rulemaking step, so V7's "no rulemaking step since the ANPRM" and V5b's reading agree. The bundled id `federalregister2026negativeoption` is split into [ftc2026conformingrule] and [ftc2026negoptionanprm], the ids ethics-and-dark-patterns already used; `luguri2021shining` is merged into [luguri2021shining] (same paper, published 2021). (V-V8a)

### bmo-F12: In a model of five customer-based firms, retention moved value far more than margin or acquisition cost
- **Claim:** In a valuation of five public firms using publicly available data (not subscription businesses as such), a 1% improvement in retention, margin, or acquisition cost raised firm value by about 5%, 1%, and 0.1%. A 1% retention gain mattered about five times more than a 1% change in discount rate. A later review lays out CLV models for segmentation and for allocating spend on acquisition, retention and cross-selling.
- **Grade:** C
- **Sources:** [gupta2004valuing] (abstract), [gupta2006modeling] (abstract)
- **Effect size:** 5% / 1% / 0.1% per 1% change; five firms only.
- **Boundary conditions:** Five US firms (customer-based, public data), model assumptions, not an experiment.
- **Axes:** B2C vs B2B: both unspecified · products vs services: services with retention data · small/local vs large: large listed · new vs established: established with history.
- **Caveats / contrary evidence:** Elasticities depend on the model; F13-F14 show retention is not a single number.
- **Practical implication:** For recurring-revenue offers, churn is the first number to track; acquisition cost is usually the smaller lever.
- **Verifier:** Both abstracts re-opened and figures confirmed. Title narrowed: the five firms are not described as subscription firms in the abstract. Gupta et al. 2006 has eight authors (Kumar, Lin, Ravishanker and Sriram added to metadata). Grade C kept (V-V5b)

### bmo-F13: A single average retention rate misleads LTV for subscriptions
- **Claim:** At cohort level, retention typically rises over time because heterogeneous customers sort themselves; ignoring this gives a downward-biased estimate of the residual value of the customer base.
- **Grade:** C
- **Sources:** [fader2010customer] (abstract)
- **Effect size:** Not seen.
- **Boundary conditions:** Contractual (subscription) settings; model with customer-level heterogeneity.
- **Axes:** B2C vs B2B: not stated · products vs services: contracts · small/local vs large: needs enough customers to estimate cohorts · new vs established: needs history.
- **Caveats / contrary evidence:** Small firms with a few dozen clients cannot fit these models; I found no study of CLV methods for micro-businesses.
- **Practical implication:** Early churn is heavier than later churn; do not extrapolate month-one churn forever, but with few clients treat any LTV as a rough range.

### bmo-F14: Long-lasting customers are not necessarily the most profitable ones
- **Claim:** In a three-year catalog-retailer dataset (noncontractual), long-life customers were not necessarily profitable, challenging the usual expectations about lower serving costs, higher prices and rising profit.
- **Grade:** C
- **Sources:** [reinartz2000longlife] (abstract)
- **Effect size:** Not seen.
- **Boundary conditions:** One large US catalog retailer, 3 years, daily records; B2C; noncontractual.
- **Axes:** B2C vs B2B: B2C · products vs services: products · small/local vs large: large · new vs established: established.
- **Caveats / contrary evidence:** The abstract says "especially in a contractual relationship" long relationships are generally beneficial; this study is outside that setting.
- **Practical implication:** Measure margin per customer, not just tenure. A long-term maintenance client who needs heavy support can lose money.
- **Verifier:** Id `reinartz2000profitability` merged into [reinartz2000longlife], the id retention-and-referral uses for the same paper (DOI 10.1509/jmkg.64.4.17.18077); claim and grade C match retention-and-referral F08. (V-V8a)

### bmo-F15: LTV:CAC of 3 and payback under 12 months are practitioner rules of thumb, not tested thresholds
- **Claim:** The 3:1 ratio and ~12-month CAC recovery come from a SaaS practitioner's guidelines, which the author calls "only guidelines." He gives no sample or method; the 12-month figure came from his own illustrative model.
- **Grade:** D
- **Sources:** [skok2013saas] (full page)
- **Effect size:** n/a
- **Boundary conditions:** Venture-backed SaaS, c.2013, B2B-weighted.
- **Axes:** B2C vs B2B: SaaS · products vs services: software · small/local vs large: growth SaaS · new vs established: built for firms financing growth.
- **Caveats / contrary evidence:** Applying it to a cafe, a print farm or a studio is extrapolation. Payback and cash flow matter more where cash is tight (advisor's reasoning, not tested).
- **Practical implication:** Use LTV:CAC as a sanity check only, and compute simple payback in months from real margins.

### bmo-F16: Service guarantees: their return is under-researched, and one study suggests design matters more than having one
- **Claim:** A synthesis of 109 articles (1985-2008) found little empirical work on guarantees' internal and operational effects and on return on guarantee investment. A stock-market event study found that merely announcing a guarantee did not raise firm value; guarantees specific in scope or automatically invoked did better than unconditional or customer-invoked ones, moderated by firm size.
- **Grade:** C (the "design matters" part rests on one event study of investor reactions; the "under-researched" part is a review's statement)
- **Verifier:** Downgraded from B: the design claim comes from a single event study that measures stock-market reaction, not customer behaviour; the review supports only the "under-researched" part. Hogreve and Gremler is J Service Research 11(4), 2009 (online 2008); Meyer et al. is 17(2), 2014 (V-V5b)
- **Sources:** [hogreve2008twenty] (abstract), [meyer2013guarantees] (abstract), [hart1988guarantees] (HBR intro only, as framework)
- **Effect size:** Not seen.
- **Boundary conditions:** Review across industries; event study on announcements by listed firms; US-heavy.
- **Axes:** B2C vs B2B: mixed · products vs services: services (higher perceived risk) · small/local vs large: listed firms; small-firm effect untested · new vs established: not tested.
- **Caveats / contrary evidence:** Stock returns measure investor view, not customer conversion. This contradicts the framework claim that guarantees should be unconditional [hart1988guarantees]: only the intro of that article was opened, so I do not state its criteria.
- **Practical implication:** Offer a guarantee that is specific, easy to invoke and that you can afford; a vague blanket promise is not shown to pay.

### bmo-F17: A guarantee helps a merely "good" provider more than an outstanding one
- **Claim:** In a before-after hotel experiment, adding a guarantee reduced perceived risk and improved expected quality for both, with strong positive effects for the good provider and only marginal ones for the outstanding provider; no effect on purchase intent for the outstanding provider.
- **Grade:** C
- **Sources:** [wirtz2000reputation] (abstract)
- **Effect size:** Not seen.
- **Boundary conditions:** Experiment, hotel industry, consumers; sample size and country not in abstract.
- **Axes:** B2C vs B2B: B2C · products vs services: service · small/local vs large: not stated · new vs established: reputation moderates; **a new business without reputation resembles the "good" case (inference)**.
- **Caveats / contrary evidence:** Single experiment with a hypothetical scenario.
- **Practical implication:** New and unknown businesses have the most to gain from risk reversal; established, trusted ones less.

### bmo-F18: Warranties act as quality signals in lab experiments, depending on conditions
- **Claim:** Consumer responses to warranty length and scope were generally consistent with signaling theory, with conditions determining whether stronger warranties raise perceived quality. A later review classifies marketing signals and says a signal works when mimicking it is costly for low-quality sellers.
- **Grade:** C
- **Sources:** [boulding1993warranties] (abstract), [kirmani2000nopain] (abstract)
- **Effect size:** Not seen.
- **Boundary conditions:** Lab, consumer products; the review spans empirical work across marketing variables.
- **Axes:** B2C vs B2B: B2C lab · products vs services: products · small/local vs large: n/a · new vs established: unobservable quality matters most for new sellers (theory, not tested here).
- **Caveats / contrary evidence:** The "costly to fake" condition (my reading of signaling theory, not quoted from the abstract) means a guarantee only signals if refunds are actually honoured.
- **Practical implication:** A guarantee builds trust only if it is visible, specific and honoured.

### bmo-F19: Product returns are not necessarily harmful to future business
- **Claim:** Customer-level data showed returns are inevitable but "by no means evil", relating to later customer buying. Direction only. A meta-analysis of return-policy leniency exists [janakiraman2016returns], but I only saw its metadata and make no claim from it.
- **Grade:** C
- **Sources:** [petersen2009returns] (abstract), [janakiraman2016returns] (metadata only)
- **Effect size:** Not seen.
- **Boundary conditions:** One large retailer's customers (US), B2C products.
- **Axes:** B2C vs B2B: B2C · products vs services: products · small/local vs large: large · new vs established: established.
- **Caveats / contrary evidence:** Cost of returns for tangible goods differs from refunds for services; for a 3D-print farm, refunds mean wasted material.
- **Practical implication:** Do not fear a return policy automatically, but price in your refund rate; check the leniency meta-analysis before advising on length of window.

### bmo-F20: Too many or too complex options hurt choice only under certain conditions
- **Claim:** A meta-analysis of 99 observations (N = 7,202) found choice overload is more likely with complex choice sets, difficult tasks, uncertain preferences and an effort-minimising goal; with those moderators the effect of assortment size is significant, contradicting earlier meta-analytic findings of no average effect. A later multilevel re-analysis of the same literature found choice overload varies substantially by outcome measure and moderator, with interactions among them.
- **Grade:** A (for "conditional and highly variable"; not for "more options hurt")
- **Sources:** [chernev2015overload] (abstract), [mcshane2018choiceoverload] (abstract; added by verifier)
- **Effect size:** Not seen.
- **Boundary conditions:** Mostly lab, B2C consumer choices.
- **Axes:** B2C vs B2B: B2C · products vs services: both · small/local vs large: n/a · new vs established: n/a. Relevant to offer design: complex packages, add-ons and plan tables are the "complex set / uncertain preferences" case.
- **Caveats / contrary evidence:** Lab-heavy; no test on service proposals. Chernev et al. say four overload measures are interchangeable; McShane and Böckenholt find the measures differ in variation, so that point is contested.
- **Verifier:** Abstract re-opened; added the 2018 re-analysis found in the replication check, which supports "conditional" and contests the interchangeable-measures point. Grade A kept for the narrow claim (V-V5b)
- **Practical implication:** For new buyers who are unsure what they need, show a small number of clear packages with one recommended; don't claim a fixed number like "three is best".

### bmo-F21: JUDGMENT, NOT EVIDENCE: "free build plus paid yearly maintenance" for a web studio
- **Claim:** I found **no study** testing free-up-front plus recurring-fee service models for web studios or similar service firms. Everything below is the advisor's inference from F01-F08, F10 and F13, not evidence, and must be presented to a business as reasoning:
  1. Free (zero price) draws demand strongly [shampanier2007zero][ching2021zeroprice], and in one development-health field study free items were not used less [cohen2010free], so "free = disrespected" is not supported. Whether price screens out poor-fit buyers is contested (yes in [ashraf2010higher], no in [cohen2010free]); free clients may include more poor-fit ones.
  2. Turning a free offer into fees later loses reach and is hard [pauwels2008free]; here the fee comes immediately after the free build, so the first renewal is the conversion point.
  3. Revenue depends on retention (F12); a prepaid year's value fades before renewal [gourville1998payment]; flat plans work partly because some customers under-use [lambrecht2006paying][dellavigna2006gym], which is fragile once usage is visible.
  4. A service line may dip in value before it pays [fang2008service]; that evidence is from large listed manufacturers and measures stock-market value.
  5. Customers may perceive the fee as "rent" on something they feel they should own: **no verified source found**; plausible but untested here.
  6. Lock-in: I opened no source on lock-in or switching costs; the risk that locked customers feel trapped and leave at first opportunity is not evidenced here.
- **Grade:** D (advisor reasoning from linked findings; not tested)
- **Sources:** as cited above
- **Effect size:** n/a
- **Boundary conditions:** Evidence from B2C consumers, manufacturers and online content; none on small web/AI studios or Iranian clients.
- **Axes:** B2C vs B2B: B2B buyers have procurement and budget logic that the lab studies miss · products vs services: services · small/local vs large: small · new vs established: new studios benefit from the free hook but lack renewal history.
- **Caveats / contrary evidence:** Could work well in practice; this is a gap, not a refutation.
- **Practical implication:** Treat it as an experiment: track renewal rate, support hours per client, and cash per client over 12-18 months before scaling; give the monthly option alongside yearly; qualify clients before building free.
- **Verifier:** Grade D confirmed and title relabelled "JUDGMENT, NOT EVIDENCE". Point 1 corrected (only one study tested free use; screening contested); point 4 narrowed to what Fang et al. measured (V-V5b)

### bmo-F22: Productised services: only a review pointer, no verified findings
- **Claim:** A literature review of productisation exists [harkonen2015productisation] (metadata only). I verified no finding about standardised service packages, and found no peer-reviewed test of "productised service" pricing.
- **Grade:** D
- **Sources:** [harkonen2015productisation] (metadata only)
- **Effect size:** n/a
- **Boundary conditions:** n/a
- **Axes:** thin across all four axes.
- **Caveats / contrary evidence:** Adjacent evidence: servitization (F09-F10) and choice overload (F20).
- **Practical implication:** Standardising a service into a fixed scope and price is a sound operational idea, but this domain has no evidence on whether it raises sales.

### bmo-F23: Retainer vs project billing and marketplace models: no usable evidence found
- **Claim:** I did not locate peer-reviewed comparisons of retainer vs project pricing for agencies and studios, nor of marketplace economics for small firms within this run. Advice here must be labelled framework or reasoning.
- **Grade:** D
- **Sources:** none
- **Effect size:** n/a
- **Boundary conditions:** n/a
- **Axes:** thin.
- **Caveats / contrary evidence:** Search was limited by tool constraints; this is "not found", not "does not exist".
- **Practical implication:** Do not cite statistics for retainer or marketplace models; hand to pricing or platform agents if they have evidence.

## Frameworks (grade D)
- **Hormozi value equation** ($100M Offers, 2021; [hormozi2021offers], publisher blurb only; I could not open the book or the lesson text). As widely summarised, it says value rises with dream outcome and perceived likelihood of achievement and falls with time delay and effort/sacrifice. I did not verify the wording from a primary source. Research links: perceived risk reduction has support from guarantee and warranty studies (F16-F18); effort-minimising goals raise overload risk (F20). I found **no empirical test of the equation as a formula**. Useful as a checklist for diagnosing a weak offer; not a predictive model.
- **Hart's unconditional service guarantee** (HBR 1988; [hart1988guarantees]; intro only opened). Contradicted in part by event-study evidence that scope and invocation process matter (F16).
- **LTV:CAC 3:1, payback under 12 months** ([skok2013saas]): see F15.
- **Freemium** pointer ([kumar2014freemium]); no conversion data verified.
- **Ramanujam & Tacke, Monetizing Innovation:** not opened, not used.

## Differences by business type
- **B2C vs B2B:** Nearly all behavioural findings (F01-F07, F11, F20) are consumer studies; servitization and service-paradox findings (F09-F10) are B2B manufacturers. Direct B2B services evidence is thin.
- **Products vs services:** Guarantee research stresses services carry more perceived risk (stated in [meyer2013guarantees] abstract). Recurring fees and cancellation issues apply to services; physical goods face return costs (F19).
- **Small/local vs large:** Almost every quantitative source is large listed firms, large retailers or chain gyms. Small-business unit economics, retainers and CLV methods for few customers are essentially unresearched here.
- **New vs established:** Reputation moderates guarantee value (F17); CLV models need history (F13); a new business has no history. Evidence on new businesses specifically is thin.
- **Non-Western/Iran:** No source covers Iranian markets. Kenyan and Zambian field studies (F07) are the only non-Western evidence and concern health products.

## Open disagreements
- Servitization: positive on average in two meta-analyses [wang2018servitization][faramarzi2023servitization] vs a dip or negative effect at low service share and higher bankruptcy-risk findings [fang2008service][benedettini2015servitized][gebauer2005service].
- Longer relationships: expected to be profitable in contractual settings but not necessarily in noncontractual ones [reinartz2000longlife].
- Yearly vs monthly: yearly commitment is often assumed to retain better; one gym dataset shows the reverse [dellavigna2006gym]; Pauwels and Weiss show different levers per plan length [pauwels2008free].
- Does charging increase use? Field evidence says no sunk-cost effect [ashraf2010higher][cohen2010free]; lab payment-depreciation work says prepayment's pull decays [gourville1998payment]. These are compatible but not tested in business-service settings.
- Does price screen for need? Yes for a water disinfectant in Zambia [ashraf2010higher]; no (measured by anaemia) for bed nets in Kenya [cohen2010free]. Cohen and Dupas suggest product life and the absence of a free arm in Zambia may explain the difference.
- Flat-rate bias: common in internet-access and gym data [lambrecht2006paying][dellavigna2006gym], but an earlier telephone study reported more pay-per-use bias (Miravete 2002, as summarised in [lambrecht2006paying]).

## Myths (grade X)
### bmo-M01: "People only value what they pay for, so don't give things away"
- **Popular version:** Free things are treated as worthless and wasted; charging makes people use them.
- **What the evidence says:** In two randomised field experiments the price actually paid did not raise use (no consistent sunk-cost effect). In the one that tested free distribution, free bed nets were used as much as paid ones (imprecise estimate). Both concern cheap health products for low-income households.
- **Grade:** X for the sunk-cost mechanism ("paying makes people use it"); for business services the honest status is **untested**, not disproven.
- **Sources:** [cohen2010free], [ashraf2010higher]
- **Narrower true version:** Price may screen for higher-need buyers, but the two studies disagree (grade C, contested); evidence is on health products, not business services.
- **Verifier:** Corrected "in two experiments free items were used as much as paid ones" (only Cohen and Dupas tested a zero price) and "price did filter for need" (contested); screening grade lowered from B to C (V-V5b)

### bmo-M02: "Long-term customers are always the most profitable"
- **Popular version:** Retention length reliably equals profit.
- **What the evidence says:** In one large noncontractual catalog dataset, long-life customers were not necessarily profitable.
- **Grade:** X (as a universal rule)
- **Sources:** [reinartz2000longlife]
- **Narrower true version:** Contractual relationships are generally expected to benefit from length (per the abstract's framing); measure margin per customer (grade C).
- **Verifier:** Abstract re-opened and confirmed; note the counter-evidence is one retailer's data (grade C), so this is X only as a universal rule (V-V5b)

### bmo-M03: "Always offer an unconditional guarantee"
- **Popular version:** Unconditional guarantees lift sales and value.
- **What the evidence says:** An event study found merely offering a guarantee did not raise firm value; specific and automatically-invoked ones did better.
- **Grade:** X (as a universal rule only); the counter-evidence is itself weak: one event study of stock-market reactions (grade C). There is no evidence that unconditional guarantees hurt customer conversion.
- **Sources:** [meyer2013guarantees], [hogreve2008twenty]
- **Narrower true version:** Guarantees reduce perceived risk, most for lesser-known providers (grade C) [wirtz2000reputation].
- **Verifier:** Kept as a myth because "always" is unsupported, but labelled the strength of the counter-evidence honestly (V-V5b)

### bmo-M04: "A healthy business has LTV:CAC above 3 and payback under 12 months"
- **Popular version:** A universal benchmark.
- **What the evidence says:** It is a practitioner guideline with no disclosed data; its author calls it a guideline.
- **Grade:** X (as an established threshold)
- **Sources:** [skok2013saas]
- **Narrower true version:** A rough sanity check for venture-funded SaaS (grade D).
- **Verifier:** Kept as X in the "misquoted" sense: the thresholds are not disproven, they are untested guidelines that get repeated as established benchmarks. [skok2013saas] is a practitioner blog, graded D, usable only as a framework pointer (V-V5b)

## Do-not-use list
- **Obstructed cancellation, hidden terms, trick questions** to hold subscribers: they raise sign-ups in experiments but hidden information, trick questions and obstruction are the patterns most likely to cause regret [luguri2021shining]; aggressive versions produce consumer backlash. US federal rules changed: the 2024 click-to-cancel amendment was vacated by the Eighth Circuit (8 Jul 2025), the pre-2024 rule was restored on 12 Feb 2026, and an advance notice of new rulemaking was published on 13 Mar 2026 with no proposed rule since (as of 26 Nov 2026) [ftc2026negativeoption][ftc2026conformingrule][ftc2026negoptionanprm][ftc2026negoptionpra]; ROSCA and state auto-renewal laws still apply; deceptive enrolment and cancellation practices remain an enforcement risk under other laws not checked here. Honest alternative: one-click cancel, reminder before renewal, pause option, a value summary.
- **Fake or vague guarantees** (refund terms that are impractical to claim): they undermine the signalling value described in F18 and, in the event study, scope and ease of invocation drove value [meyer2013guarantees]. Alternative: a specific, narrow promise you will honour.
