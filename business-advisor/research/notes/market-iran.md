# Market context (Iran main, US baseline): research notes
_Agent: domain 14. Compiled 2026-11-26. Verified by V7 2026-11-26. Sources: 54. Findings: A 0, B 9, C 16, D 0, X 2 (myths)._

## Scope and what's thin
Covered: Iranian inflation (now read at the SCI primary source), FX (news), price-setting studies, 2025-2026 internet shutdowns and platform blocks, channel usage, trust, eNAMAD and e-commerce law, and a short US baseline (BLS, Pew, FTC, SBA). Thin: cbi.ir and IMF databases still refuse automated access (WAF "Request Rejected" / Akamai 403), so CBI inflation and IMF forecasts are second-hand. amar.org.ir does load once the certificate check is skipped (V7). No Iranian marketplace (Divar, Digikala, Torob, Snapp) usage data, no verified payment-rail limits, no verified VAT rate, no peer-reviewed marketing-effectiveness studies for Iranian SMEs. Iranian peer-reviewed marketing studies are mostly cross-sectional PLS-SEM surveys; only one in an international journal was usable (Hajli). Many figures are war-time and volatile. Context files: `context/markets/iran.md`, `context/markets/us.md` (carry per-claim grades and dates).

## Findings

### market-iran-F01: SCI inflation is about 89% year-on-year in Oct 2026
- **Claim:** SCI reported year-on-year (point-to-point) inflation of 88.7% for Mehr 1405 (23 Sep-22 Oct 2026; 89.8% the month before), 12-month-average inflation of 76.8% (73.6% the month before), monthly 4.4%; urban 85.5% vs rural 107.0% year-on-year.
- **Grade:** B
- **Sources:** [sci2026cpimehr1405] (full), [sci2026cpitimeseries] (full), [iranintl2026inflationoct] (full; pointer)
- **Effect size:** n/a (official statistic)
- **Boundary conditions:** Iran, Mehr 1405; consumer basket, base 1400=100; official statistic read at source.
- **Axes:** B2C vs B2B: consumer CPI only, no producer data used here (SCI publishes a PPI, not read) · products vs services: food and beverages +112.6% y/y; education +23.5% m/m (see F24 for goods vs services) · small/local vs large: not covered · new vs established: not covered
- **Caveats / contrary evidence:** outlets confuse "annual" and "point-to-point" labels; CBI publishes lower numbers (F02).
- **Practical implication:** Quote inflation with its definition, month and source.
- **Verifier:** Upgraded C to B: all figures confirmed in the SCI Mehr 1405 report and xlsx series at amar.org.ir. Urban/rural/food figures were not in the Iran International article; re-sourced to SCI. Mehr runs 23 Sep-22 Oct, not calendar October. (V-V7)

### market-iran-F02: SCI and CBI disagree; terminology varies
- **Claim:** For 22 May-21 Jun 2026, SCI gave 88.6% y/y and 62.0% 12-month average; CBI gave 83.1% and 57.7% (gap 5.5 and 4.3 points). Trading Economics labels SCI's year-on-year figure (87.9%, Tir 1405 / July) as "annual".
- **Grade:** C
- **Sources:** [euronews2026iraninflationjune] (full), [sci2026cpitimeseries] (full), [tradingeconomics2026iraninflation] (full)
- **Effect size:** gap 5.5 pts y/y, 4.3 pts average (one month only)
- **Boundary conditions:** Iran, 2026; archival. SCI side read at source; CBI side only via Euronews.
- **Axes:** thin across all four axes.
- **Caveats:** Euronews attributes the gap to basket, weights and sampling. The claim that CBI covers urban households only is not in Euronews and is UNVERIFIED. cbi.ir still blocked. Trading Economics still showed July as latest on 26 Nov 2026 (stale).
- **Practical implication:** Present a range and name the definition.
- **Verifier:** SCI numbers confirmed at source (Khordad 1405: 88.58% y/y, 62.02% 12-month); CBI numbers confirmed only as reported by Euronews. Gap is one month's evidence, not a general "4-5 points" rule. (V-V7)

### market-iran-F03: IMF projection about 68.9% (2026 average), contraction about 6%
- **Claim:** Euronews (30 Jun 2026) cites the IMF at about 68.9% average inflation and about -6.1% real GDP for 2026; the article does not name the WEO edition.
- **Grade:** C
- **Sources:** [euronews2026iraninflationjune] (full)
- **Effect size:** n/a
- **Boundary conditions:** forecast made before most of the H2 2026 deterioration.
- **Axes:** not applicable
- **Caveats:** SCI's 12-month average (76.8%, Mehr 1405) already exceeds it; forecast likely stale. IMF DataMapper and API returned 403 to V7. UNVERIFIED at the IMF.
- **Practical implication:** Do not cite IMF Iran numbers without checking the latest WEO.
- **Verifier:** Removed the researcher's own claims that the figure "matches the April 2026 edition" and that the Oct 2026 WEO shows GDP -7.6%: neither was seen in any opened source. (V-V7)

### market-iran-F04: Wages cover a minority of a basic basket
- **Claim:** The 2026 minimum wage (166.255m rials/month, per ILNA) covered about 37% of an estimated minimum household basket (about 450m rials/month, the figure put by representatives at the Supreme Labour Council meeting of 13 Mar 2026).
- **Grade:** C
- **Sources:** [euronews2026iraninflationjune] (full)
- **Effect size:** 37%
- **Boundary conditions:** Iran, early-mid 2026; the basket is a negotiating figure from labour representatives, not an SCI statistic.
- **Axes:** B2C: demand-side squeeze; others not covered.
- **Caveats:** basket estimate is partisan (wage negotiation) and predates H2 2026 inflation.
- **Practical implication:** Expect trading down and shrinking baskets; price-led offers face a stressed buyer.
- **Verifier:** Basket origin found in the article (Supreme Labour Council, 13 Mar 2026); caveat updated. (V-V7)

### market-iran-F05: Free-market dollar roughly doubled in 2026; about 2.7m rials in early Nov
- **Claim:** Tehran free-market USD: about 1.35m rials (start of the Iranian year, March 2026), above 2.1m (2 Sep; Euronews body; AP gives 2.2m as the 2 Sep record), above 2.5m (29 Sep, AP), about 2.71-2.74m (2 Nov, black-market figure reported by Trend). From 1.35m to about 2.7m the dollar price roughly doubled, i.e. the rial lost about half its dollar value.
- **Grade:** C
- **Sources:** [euronews2026rialsept] (full), [ap2026rialsep29] (full), [trend2026cbirates] (full), [iranintl2026inflationoct] (full), [euronews2026iraninflationjune] (full)
- **Effect size:** March to early Sept: dollar price +56-63% (1.35m to 2.1-2.2m), rial value -36 to -39%.
- **Boundary conditions:** Tehran open market; news-reported. No rate later than 2 Nov 2026 was verified.
- **Axes:** import/export and exchange businesses most exposed (judgment).
- **Caveats:** Euronews says the rial "lost 60%" / "63%" since March; its own quoted rates do not support that (the rate rose about 56-63%; the rial lost about 36-39%). The 2.72m in Iran International is a conversion, not a quoted market rate.
- **Practical implication:** Date every rate; use a live tracker (Bonbast-type, UNVERIFIED pointer; Bonbast renders by script and could not be read) for current numbers.
- **Verifier:** Corrected the depreciation arithmetic (researcher repeated Euronews' "-60 to -63%" as a loss of rial value); added Trend's 2.71-2.74m black-market figure for 2 Nov. (V-V7)

### market-iran-F06: Official CBI rate is far below the free rate; number of tiers unclear
- **Claim:** CBI official USD 1,879,158 rials on 2 Nov 2026 (the same figure applied in the SANA exchange-centre system, per Trend) vs about 2.71-2.74m free market the same day: free about 44-46% above official. Euronews (2 Sep) said the free rate was "more than double" the official rate, without naming which official rate.
- **Grade:** C
- **Sources:** [trend2026cbirates] (full), [euronews2026rialsept] (full)
- **Effect size:** n/a
- **Boundary conditions:** news; cbi.ir blocked.
- **Axes:** n/a
- **Caveats:** "More than double" probably refers to another (preferential) official rate; not verified. Reports of 3-4 parallel rates seen only in undated snippets: UNVERIFIED.
- **Practical implication:** Ask which rate applies to a given transaction; never assume one.
- **Verifier:** Confirmed the CBI figure and found the same-day black-market figure in the same source, so the 45% gap no longer mixes dates. (V-V7)

### market-iran-F07: Iranian store prices change often; frequency rises with inflation
- **Claim:** Refah chain stores, 84m monthly price observations (about Nov 2000-Oct 2017): prices lasted no more than 2.52 months on average and at least 47.34% of goods changed price each month; frequency has a positive threshold relation with inflation, weakening beyond 18%; liquidity, GDP growth and FX growth also raise frequency and size. Authors: stickiness weak.
- **Grade:** C
- **Sources:** [madanizadeh2021refah] (abstract; full text scanned for data period)
- **Effect size:** as above; coefficients not seen
- **Boundary conditions:** one retail chain (groceries and household goods), Persian-language journal; data Aban 1379-Mehr 1396 (17 years).
- **Axes:** B2C retail only; products > services; large chain, not small shops; no new vs established.
- **Caveats:** one retailer; pre-2018 data, before the 2018+ and 2026 inflation regimes.
- **Practical implication:** Frequent repricing is normal for Iranian retail; do not recommend static price lists.
- **Verifier:** Abstract confirmed on EconPapers; data period added from the full text; removed the unsourced "state-linked cooperative" label. (V-V7)

### market-iran-F08: Depreciation matters for price changes mainly at high levels; expectations matter
- **Claim:** SCI price quotes 2006-2022: short-run inflation moves frequency and size more than depreciation; FX effects are stronger over longer horizons; depreciation has a nonlinear effect on frequency (significant only at high depreciation); no nonlinearity on size; expected inflation matters independently.
- **Grade:** C
- **Sources:** [aziminia2025pricingfx] (abstract)
- **Effect size:** direction only; size not seen
- **Boundary conditions:** urban CPI quotes 2006-2022 (before the 2026 shock); working paper (ERF WP 1809, 5 Dec 2025).
- **Axes:** B2C consumer goods; others not covered.
- **Caveats:** not peer reviewed.
- **Practical implication:** Pricing should follow expected cost and FX, not only past prices.
- **Verifier:** Abstract confirmed; added the longer-horizon and size results. (V-V7)

### market-iran-F09: 2026 shutdowns were long and near-total
- **Claim:** Shutdown 1 from 8 Jan 2026 (traffic near zero until 21 Jan, brief returns 21 and 25 Jan, fuller recovery from 27 Jan; about 19-20 days); shutdown 2 from 28 Feb 2026 (traffic well under 1% of previous levels); partial return from 26 May (87 days); traffic about 40% of the 2026 peak on 26 May; on 28 May NetBlocks gave connectivity about 86% of pre-cutoff, Kentik traffic about 40%; Kentik still below pre-shutdown levels on 23 Jul 2026. A near-total nationwide shutdown also occurred in June 2025.
- **Grade:** B
- **Sources:** [cloudflare2026iranrestored] (full), [ioda2026tieredinternet] (full), [ap2026shutdownreturn] (full), [filterwatch2026julysurvey] (full), [freedomhouse2025iran] (abstract)
- **Effect size:** traffic under 1% of prior levels at start of shutdown 2
- **Boundary conditions:** measured traffic and probing; national.
- **Axes:** n/a
- **Caveats:** NetBlocks 86% vs Kentik 40%: they measure different things (device reachability vs data volume). Filterwatch reports local outages after airstrikes and power cuts in July 2026 but no new nationwide shutdown.
- **Practical implication:** Channel concentration risk is first-order for any online-dependent Iranian business.
- **Verifier:** All dates and figures confirmed at the opened sources; added June 2025 shutdown (Freedom House) and the measurement-difference note. (V-V7)

### market-iran-F10: Access is tiered: national network for most, "Internet Pro" for some
- **Claim:** On 14 Apr 2026 the government unveiled "Internet Pro", selective unfiltered access for state actors and authorized businesses; the public had the National Information Network, on which Google Search and Images (domestic content only) were restored; Google Maps was not on the NIN. A Tehran e-commerce trade group called the tiered system "an abuse of an obvious need of every citizen" (AP, 1 May 2026).
- **Grade:** B
- **Sources:** [ioda2026tieredinternet] (full), [ap2026shutdownbusiness] (full)
- **Effect size:** n/a
- **Boundary conditions:** as of late Apr-May 2026; may have changed.
- **Axes:** access depends on business type and licence (SME vs large not documented).
- **Caveats:** "Internet Pro" details rest on IODA alone; AP corroborates the tiering, not the name. Current state unknown.
- **Practical implication:** Ask the client what access its customers actually have today.
- **Verifier:** Removed [ap2026shutdownreturn] as a source: that article does not mention Internet Pro or the trade group. (V-V7)

### market-iran-F11: Last usable app-level usage numbers are 2024, state-poll, student-heavy
- **Claim:** ISPA (ISNA's polling arm, government-owned): students at government universities (May 2024) daily use Telegram 89.5%, Instagram 85.7%, WhatsApp 66.7%, Eitaa 38.4%, Rubika 29.6%, Bale 20.8%. General population (September poll, year not stated in the report, presumably 2024; n not given): Instagram 56%, Telegram 39.3%, WhatsApp 33.3%, Eitaa and Rubika each above 28%.
- **Grade:** C
- **Sources:** [iranintl2024ispapoll] (full)
- **Effect size:** shares above
- **Boundary conditions:** state-university students; government-owned pollster; before 2026 events; news report of ISPA, not ispa.ir.
- **Axes:** B2C only.
- **Caveats:** the n=2,250 is stated for the poll's news-consumption section, not explicitly for the daily-use figures. GAMAAN 2023 (VPN-based sample) figures were seen only in a search snippet: UNVERIFIED, not used.
- **Practical implication:** Instagram and Telegram were mass channels pre-2026; verify current reach with the client's own data.
- **Verifier:** Article date is 17 Oct 2024; sample-size and poll-year wording narrowed. (V-V7)

### market-iran-F12: Most Iranians use circumvention tools
- **Claim:** 78.6% (June 2025, n=1,203, telephone, commissioned by the Tehran E-Commerce Association) and 74.4% (15-21 Jun 2026, n=4,060, in-person, commissioned by the ICT ministry) of internet users aged 15+ (urban and rural) reported using VPN/circumvention tools.
- **Grade:** C
- **Sources:** [filterwatch2026julysurvey] (full)
- **Effect size:** as above
- **Boundary conditions:** different commissioners and methods; reported by a monitoring NGO; primary survey reports not opened.
- **Axes:** B2C.
- **Caveats:** social-desirability and sampling bias likely on a sensitive, criminalised behaviour (Freedom House 2023 reports penalties announced for illegal VPN use); not a trend.
- **Practical implication:** Foreign-platform marketing reaches users only through VPN; costs and stability limit reach.
- **Verifier:** Source and method confirmed; base is internet users, not all Iranians. (V-V7)

### market-iran-F13: Domestic platforms are used mainly from necessity
- **Claim:** 71.5% use international platforms (alone or with domestic), 24% domestic only (Jun 2026). Interviewees (n=20, 14-25 Apr 2026, purposive) used Bale most; Eitaa and Rubika as emergency substitutes; Soroush Plus rarely. Rubika ad price claim: about 63m tomans (about USD 359) per 15 minutes (May 2026), from unnamed citizens.
- **Grade:** C
- **Sources:** [filterwatch2026julysurvey] (full), [filterwatch2026maylived] (full), [iranintl2026rubika] (full)
- **Effect size:** shares above
- **Boundary conditions:** qualitative sample not representative.
- **Axes:** B2C.
- **Caveats:** ad price unverified by the outlet.
- **Practical implication:** Domestic apps are a fallback, not a proven marketing channel; test small.
- **Verifier:** Removed an implied ranking of Eitaa over Rubika (not in source). (V-V7)

### market-iran-F14: Online-dependent small businesses lost income during the shutdowns
- **Claim:** AP profiles (1 May 2026): an Instagram studio page with 30k+ followers had made no sale in months; sponsors would not pay for content that cannot be posted; Digikala laying off 200 (about 3%). Cost estimate USD 30-40m a day (Afshin Kolahi, Chamber of Commerce member); about 10m people's jobs depend on connectivity (Communications Minister Sattar Hashemi).
- **Grade:** C
- **Sources:** [ap2026shutdownbusiness] (full), [ap2026shutdownreturn] (full)
- **Effect size:** n/a
- **Boundary conditions:** selected cases; estimates from officials.
- **Axes:** hits small online sellers and services; physical retail not covered.
- **Caveats:** anecdotal.
- **Practical implication:** Diversify away from one platform.
- **Verifier:** Confirmed; attributions added. (V-V7)

### market-iran-F15: Search and maps are degraded
- **Claim:** Google Search restored via the national network (Apr 2026); domestic engines (Zarebin, Bertina) judged inferior by interviewees; Neshan's CEO reported -15% daily users and -20% navigation from GPS spoofing (Aug 2025); Google Maps not on the NIN, use rose only via Internet Pro (IODA).
- **Grade:** C
- **Sources:** [ioda2026tieredinternet] (full), [filterwatch2026maylived] (full), [alMonitor2025gpsneshan] (full)
- **Effect size:** as above
- **Boundary conditions:** no share data for search or maps.
- **Axes:** local businesses depend on map presence; no data.
- **Caveats:** company CEO statement.
- **Practical implication:** Local discovery needs domestic map listings (Neshan, Balad) and not only Google; verify with the client.
- **Verifier:** Confirmed. (V-V7)

### market-iran-F16: Generalised trust is low (weak evidence)
- **Claim:** WVS Wave 7 Iran (2020) file: 222 of 1,499 (14.8%) "most people can be trusted", 1,274 (85%) "need to be very careful" (unweighted counts).
- **Grade:** C
- **Sources:** [wvs2020iranwave7] (full)
- **Effect size:** 14.8% vs 85% (unweighted)
- **Boundary conditions:** 2020, pre-war; catalog warns not a population estimate.
- **Axes:** B2C/B2B not separated.
- **Caveats:** generalised trust is not trust in online sellers.
- **Practical implication:** Use verifiable trust signals; do not extrapolate to specific purchase behaviour.

### market-iran-F17: Trust and eWOM relate to social-commerce purchase intention (Iran, cross-sectional)
- **Claim:** Hajli (n=512, urban Iran): institution-based trust influences social-media communication, which is associated with higher social-commerce purchase intention.
- **Grade:** C
- **Sources:** [hajli2019valence] (abstract)
- **Effect size:** direction only; size not seen
- **Boundary conditions:** survey, PLS; Information Technology & People 33(2), online Oct 2019; data year not stated (manuscript received Feb 2018, so data from 2018 or earlier).
- **Axes:** B2C social commerce only.
- **Caveats:** correlational self-report; many other Iranian Instagram studies are lower-tier and unused. Not retracted (OpenAlex).
- **Practical implication:** Trust building is plausible; effect size for any tactic is unknown.
- **Verifier:** Metadata and Iran sample confirmed (CrossRef, OpenAlex); data-date wording corrected; causal wording softened. (V-V7)

### market-iran-F18: Online licensing runs through eNAMAD
- **Claim:** eNAMAD (Electronic Commerce Development Center) grants an electronic trust symbol that verifies the owner's identity and business location; responsibility for the business stays with the owner. A Dec 2017 legal summary says the 19 Feb 2017 executive regulation requires anyone selling goods or services online to hold a business licence, applied for through enamad.ir (documents incl. criminal record and tax compliance certificate; issued within about 15 days).
- **Grade:** C
- **Sources:** [enamad2026about] (abstract), [legalmondo2017iranonline] (full)
- **Effect size:** n/a
- **Boundary conditions:** law-firm summary from 2017; current rules may differ.
- **Axes:** formal online shops vs informal Instagram sellers: treatment not documented.
- **Caveats:** neither source says eNAMAD is mandatory as such or ties it to payment gateways; gateway link seen only in snippets: UNVERIFIED. eNAMAD FAQ and laws pages render by script and could not be read.
- **Practical implication:** Formal sites: get eNAMAD; informal sellers: seek local legal advice.
- **Verifier:** Confirmed; mandatory status remains UNVERIFIED. (V-V7)

### market-iran-F19: E-commerce law exists (2003)
- **Claim:** Electronic Commerce Act adopted 17 Oct 2003, in force 24 Oct 2003 (WIPO Lex).
- **Grade:** C
- **Sources:** [wipo2003iranecommerceact] (abstract)
- **Effect size:** n/a
- **Boundary conditions:** metadata only; article text not read.
- **Caveats:** the researcher's list of contents (consumer protection in distance selling, marketing, data, penalties) is not on the WIPO page and the full-text PDF refused access: UNVERIFIED. Secondary sources give conflicting article numbers.
- **Practical implication:** Cite the law only after reading the text.
- **Verifier:** Narrowed to what WIPO Lex shows. (V-V7)

### market-iran-F20: US inflation was 3.7% (Sept 2026), energy-led
- **Claim:** CPI-U +3.7% y/y Sept 2026 (Aug 3.4%), core +2.6%, energy +20.4%; Oct 2026 release (10 Nov) has no 12-month figures where Oct 2025 data are missing.
- **Grade:** B
- **Sources:** [bls2026cpisept] (full), [bls2026cpioct] (full)
- **Effect size:** as above
- **Boundary conditions:** US urban consumers.
- **Axes:** B2C.
- **Caveats:** none material.
- **Practical implication:** Moderate inflation; no Iran-style repricing advice.
- **Verifier:** Confirmed (gasoline +9.1% is the seasonally adjusted monthly change). (V-V7)

### market-iran-F21: US social media reach
- **Claim:** Pew 2026 (n=5,511, 30 Jan-18 Jun 2026): YouTube 84%, Facebook 70%, Instagram 51%, TikTok 37%, WhatsApp 33%, LinkedIn 31%; strong age gradient.
- **Grade:** B
- **Sources:** [pew2026socialmedia] (full)
- **Effect size:** shares as above (+/-1.8)
- **Boundary conditions:** US adults, "ever use".
- **Axes:** B2C; B2B not covered.
- **Caveats:** mode changes limit trend reading.
- **Practical implication:** Pick channels by audience age.
- **Verifier:** Confirmed. (V-V7)

### market-iran-F22: FTC rules on reviews, endorsements, email are in force
- **Claim:** Fake-review rule (16 CFR 465, effective 21 Oct 2024; no amendment or stay on eCFR as of 24 Nov 2026; FTC cited it in an Apr 2026 proposed consent order); Endorsement Guides (revised 2023); CAN-SPAM up to $53,088 per violating email (Jan 2025 inflation adjustment).
- **Grade:** B
- **Sources:** [ftc2024fakereviewsrule] (full), [ftc2023endorsementguides] (full, first 100k of 108k chars), [ftc2024canspam] (full)
- **Effect size:** n/a
- **Boundary conditions:** US.
- **Axes:** applies to all sizes.
- **Caveats:** penalty adjusts each January; court dockets not checked.
- **Practical implication:** No fake reviews, disclose paid endorsements, honour unsubscribes.
- **Verifier:** Effective date added (eCFR); $53,088 is the 17 Jan 2025 adjustment, not Jan 2024. (V-V7)

### market-iran-F23: Click-to-cancel rule is vacated; FTC restarted rulemaking in 2026
- **Claim:** The FTC's 2024 click-to-cancel amendments (announced 16 Oct 2024, published 15 Nov 2024) were vacated by the Eighth Circuit on 8 Jul 2025 (procedural); on 12 Feb 2026 the FTC published a final rule restoring the pre-2024 text (FR 2026-02866); FTC ANPRM announced 11 Mar, published 13 Mar 2026 (FR 2026-04952), comments closed 13 Apr 2026. No proposed or final rule has followed as of 26 Nov 2026; the only later Federal Register items are housekeeping (Aug 2026 regulatory agenda; a 14 Oct 2026 Paperwork Reduction Act notice, FR 2026-20971). ROSCA (15 U.S.C. 8401-8405) and state laws still apply.
- **Grade:** B
- **Sources:** [fenwick2025clicktocancel] (full), [covington2026negativeoption] (full), [ftc2026conformingrule] (abstract), [ftc2026negoptionanprm] (full), [ftc2026negoptionpra] (full), [ftc2026negativeoption] (full)
- **Effect size:** n/a
- **Boundary conditions:** status as of 26 Nov 2026.
- **Axes:** subscription businesses.
- **Caveats:** an ANPRM is not a proposed rule; a new rule is at least one more stage away.
- **Practical implication:** Make cancellation easy anyway; check ftc.gov for updates.
- **Verifier:** Upgraded C to B with Federal Register records; status re-checked to 26 Nov 2026. (V-V7)
- **Verifier:** "No later negative-option document" was too strong: the Federal Register has a 14 Oct 2026 PRA notice on the rule (FR 2026-20971) and an Aug 2026 regulatory agenda entry, both housekeeping. No rulemaking step after the ANPRM, which also matches the FTC rule page (reopened 26 Nov 2026). Bundled id `federalregister2026negativeoption` split into [ftc2026conformingrule] and [ftc2026negoptionanprm] to match ethics-and-dark-patterns; wording now identical across business-models F11, ethics F09 and us.md. (V-V8a)

### market-iran-F24: Goods inflation far outpaces services inflation in Iran (added by verifier)
- **Claim:** SCI Mehr 1405 (Sep-Oct 2026): goods +119.4% y/y vs services +48.3%; rent +33.4%; hotels and restaurants +108.0%; education +49.9% y/y (but +23.5% in the month); food and beverages +112.6%. 12-month inflation by expenditure decile ranged from 74.8% (top decile) to 85.8% (2nd decile).
- **Grade:** B
- **Sources:** [sci2026cpimehr1405] (full), [sci2026cpitimeseries] (full)
- **Effect size:** as above
- **Boundary conditions:** official CPI, one month; services include rent, which is heavily weighted and slow-moving.
- **Axes:** products vs services: goods-heavy businesses (cafés' inputs, 3D-print materials, imports) face much faster cost rises than service-labour businesses; poorer households face higher inflation.
- **Caveats:** CPI measures consumer prices, not business input costs.
- **Practical implication:** Reprice goods more often than services; expect lower-income customers to be squeezed hardest.
- **Verifier:** Added by verifier (V-V7) from the SCI primary.

### market-iran-F25: Platform block history (added by verifier)
- **Claim:** Telegram has been filtered since April 2018 (Media Court prosecutor order); Instagram and WhatsApp were blocked in September 2022 during the Woman, Life, Freedom protests; the government lifted restrictions on WhatsApp and Google Play in December 2024; YouTube, Facebook, X and TikTok remained blocked (June 2024-May 2025). In Oct 2022 the ICT ministry said selling or using illegal VPNs could bring fines or prison. After the 2026 shutdown AP reported Instagram and YouTube "heavily restricted" (28 May 2026).
- **Grade:** B
- **Sources:** [freedomhouse2023iran] (abstract), [freedomhouse2025iran] (abstract), [ap2026shutdownreturn] (full)
- **Effect size:** n/a
- **Boundary conditions:** Freedom House coverage periods end May 2023 and May 2025; WhatsApp's 2026 status not verified.
- **Caveats:** the "Internet User Protection Bill" was not approved by parliament but parts were implemented by the Supreme Council of Cyberspace (Freedom House 2023); its 2025-2026 status UNVERIFIED.
- **Practical implication:** Do not describe WhatsApp as blocked without a current check; Instagram and Telegram selling depends on VPNs.
- **Verifier:** Added by verifier (V-V7); resolves the Instagram (Sept 2022) and Telegram (April 2018) dates the researcher had marked UNVERIFIED.


## US baseline
_Added 2026-11-26, domain tag `market-us`. Full claims, dates and grades are in `context/markets/us.md`. Verified by V7 2026-11-26._
- Macro and sentiment: UMich final Nov 2026 sentiment 51.5, year-ahead inflation expectations 3.7% [umich2026nov] (B).
- Small business: 36.2m small businesses (99.9% of firms), 45.9% of private-sector employment (SBA Advocacy FAQ, 3 Feb 2026) [sba2026faq] (B).
- Payments: credit 34%, debit 31%, cash 14% of payments (2025 diary, via Pew; remaining 21% derived) [pew2026payments] (B). Stripe 2.9% + 30c and Square 2.6% + 15c in person / 3.3% + 30c online are list prices from official pages [stripe2026pricing, square2026pricing] (B, will change).
- BNPL: CFPB withdrew its 2024 interpretive rule on 12 May 2025 [cfpb2025bnpl] (B).
- ROSCA (15 U.S.C. 8401-8405) is in the US Code [lii2026rosca] (B).
- Legal: TCPA one-to-one consent rule vacated (11th Cir., 2025) and removed by the FCC [goodwin2025tcpa] (C); junk-fees rule limited to tickets and lodging, effective 12 May 2025 [btlaw2025junkfees, federalregister2025junkfees] (B); Made in USA "all or virtually all" [ftc2026madeusa] (B); state privacy count not verifiable (IAPP chart member-only) [iapp2026statetracker] (C).
- Price perception: shrinkflation is counted in CPI and moved aggregate inflation by about 0.01 pt a year [bls2023shrinkflation, gao2025shrink] (B).
- Still not opened: CFPB rule text pages, review-reading share, email/SMS performance.

## Frameworks (grade D)
None used as evidence. Practitioner claims in the context file are tagged "judgment" (dollarised pricing, referral strength).

## Differences by business type
- B2C vs B2B: nearly all data is consumer-side; B2B (import/export, construction) evidence is absent.
- Products vs services: SCI shows goods inflation (119%) far above services (48%) in Oct 2026 (F24); price-setting studies are retail goods.
- Small/local vs large: price-setting is from a chain; trust studies from online consumers; small online sellers appear only in AP anecdotes.
- New vs established: no evidence found.

## Open disagreements
- SCI vs CBI inflation (F02). Official vs free rate gap and Euronews "more than double" (F06). Euronews' stated rial loss vs its own rates (F05). NetBlocks 86% vs Kentik 40% connectivity (F09, different measures). VAT 9% vs 10% (unresolved; see context file).

## Myths (grade X)
### market-iran-M01: "Instagram is blocked, so Iranian businesses don't use it"
- **Popular version:** Filtering means no business use.
- **What the evidence says:** Instagram has been blocked since Sept 2022 [freedomhouse2023iran], yet 2024 ISPA polls show 56% (general) and 85.7% (students) use it [iranintl2024ispapoll], and AP profiles Instagram shops [ap2026shutdownbusiness]; blocked means VPN-dependent, not absent. The 2026 shutdowns did stop it for months.
- **Grade:** X
- **Sources:** [iranintl2024ispapoll], [ap2026shutdownbusiness], [freedomhouse2023iran]
- **Narrower true version:** Instagram selling is fragile and VPN-dependent (grade C).
- **Verifier:** Checked; block date added. (V-V7)

### market-iran-M02: "Inflation in Iran is one figure"
- **Popular version:** "Iran's inflation is X%."
- **What the evidence says:** SCI year-on-year and 12-month-average figures differed by 27 points in June 2026 (88.6 vs 62.0) and 12 points in Oct 2026 (88.7 vs 76.8); SCI and CBI differ (5.5 points y/y in June); rural ran 21 points above urban in Oct 2026; deciles differ by 11 points.
- **Grade:** X
- **Sources:** [sci2026cpimehr1405], [sci2026cpitimeseries], [euronews2026iraninflationjune]
- **Narrower true version:** Report definition, month, source (grade B for SCI figures).
- **Verifier:** Replaced the vague "20-35 points" (which mixed monthly rates with annual ones) with the actual gaps. (V-V7)
