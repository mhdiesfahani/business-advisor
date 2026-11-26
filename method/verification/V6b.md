# Verification V6b: visual-identity
_Verifier: Opus. 2026-11-26._

## Summary
- Findings checked: 16 of 16 original (A/B: 3 of 3), plus 1 added. Sources checked: 23 of 23 original (100%); 8 added.
- Outcomes: ok 7 findings, fixed 9 (metadata, wording, read levels, UNVERIFIED tags), upgraded 1 (F07 B → A for the narrow "small/unreliable" claim), downgraded 0, unverified claims kept-but-tagged 4 (Phua title claim, Fogg design-look claim, Persian font studies, Orth wine stimuli), removed 2 claims (Fogg 46.1% figure; M01 "colour shifts brand personality (C)"), added 1 finding (F17) and 8 sources.
- Source outcomes: ok 15, fixed 11, unverified 2 (romaniuk2018distinctive, fogg2003credibility), removed 0; added 8.

## Citation audit
| Finding / source id | Check | Result | Action |
|---|---|---|---|
| F01 romaniuk2018distinctive | exists | book, not opened | kept D, marked unverified |
| F01 phua2026shapeassets | CrossRef | exists; author list wrong (first author Peilin Phua; Byron Sharp co-author); abstract blocked (T&F 403) | authors fixed; title claim stays UNVERIFIED |
| F02 hendersoncote1998logos | OpenAlex abstract | matches | ok; added machado2015logonaturalness (abstract) |
| F03 walsh2010logoredesign | OpenAlex abstract | 632 respondents, Adidas/New Balance, direction confirmed | ok |
| F04 luffarelli2019logo | OpenAlex abstract | six studies, 597 logos, moderators confirmed | ok |
| F05 jonauskaite2020colour | full text (BI/NVA repository copy) | r = .88 confirmed; **Iran is one of the 30 nations**; online survey, ages 15-87, mean 35.4, 1,114 male; 69-490 per nation; author list was truncated (36 authors) | read_level full; sample description and authors fixed |
| F06 elliot2014colorpsych | OpenAlex abstract | "nascent" wording confirmed | ok; type → peer-reviewed (narrative review) |
| F07 wagge2019redromance | OpenAlex abstract | n = 640, CIs match | ok; authors completed |
| F07 peperkoorn2016red | OpenAlex abstract | N = 830 men, 3 studies, null | ok |
| F07 pollet2018redobjects | OpenAlex abstract | 481 participants, NL + China, null | authors completed |
| F07 agthe2023redromance | OpenAlex abstract | N = 281; tests women displaying red, not attractiveness ratings | wording clarified (different hypothesis) |
| F08 hendersongiesecote2004typeface | CrossRef abstract | matches | ok |
| F09 xie2018disfluency | metadata; abstract blocked (Springer) | pooled transfer d +0.026 seen in reanalysis | read_level metadata; numbers sourced to weissgerber2021disfluency |
| F09 meyer2015disfluent | repository abstract (Chapman) | original + 16 replications pooled, no effect | read_level abstract |
| F09 song2008fluency | APS press release only | direction confirmed (Arial vs Brush; exercise and sushi) | read_level secondary; direction only |
| F10 chahine2012readingarabic | Leiden repository page | 72 subjects, Beirut, eye tracking, short vowels confirmed | ok; added elbardawil2023naskhsigns |
| F11 orth2008package | OpenAlex abstract | matches; canonical DOI is jmkg.72.3.064 | DOI normalised; wine stimuli still UNVERIFIED |
| F12 lindgaard2006fiftyms | OpenAlex abstract | 3 studies; 50 ms vs 500 ms ratings highly correlated | UNVERIFIED removed for this part |
| F12 fogg2003credibility | CrossRef metadata | exists (DUX 2003, 10.1145/997078.997097); ACM/abstract blocked | 46.1% removed; design-look claim UNVERIFIED |
| F13 stanford2002webcredguidelines | page | 10 guidelines, 3 years, 4,500+ people, non-peer-reviewed report noted; updated June 2002 | ok |
| F14 baymard2023trustseals | page | 7 surveys, Norton first 2023, Comodo 2.3%, homemade seal beat SSL seals except Norton, no sample sizes, no conversion data, Symantec disclosure; "any icon helps" is from usability testing | ok; caveat strengthened |
| F15 cowan2001magical4 | Semantic Scholar abstract | matches | ok |
| F16 nngroup2014menudesign | page | no item cap, no studies; author Page Laubheimer, dated 2024-06-07 | metadata fixed |

## Replication audit
| Claim | Searched for | Found | Effect on grade |
|---|---|---|---|
| Red raises attractiveness (F07, M01, M02) | CrossRef "meta-analysis effect of red on perceived attractiveness"; red-romance replications | Lehmann, Elliot & Calin-Jageman 2018 meta-analysis (d 0.26 men / 0.13 women, high heterogeneity, upward bias, decline over time, smaller in preregistered); Lehmann & Calin-Jageman 2017 two preregistered replications (d ±0.09) | F07 raised to A for "small/inflated/unreliable"; both added |
| Elliot & Maier review (F06) | covered by the above | later evidence weakens the review's flagship effects | C kept; caveat stands |
| Disfluent fonts help thinking/learning (F09) | CrossRef "disfluency meta-analysis", "replication hard to read" | Meyer et al. 2015 (17 pooled experiments, null); Weissgerber et al. 2021 reanalysis of Xie et al. (transfer null robust; recall/moderators doubtful); Moses-illusion font replication 2022 exists but abstract unavailable | B kept for the null; weissgerber added |
| Fluency → effort/risk judgments (Song & Schwarz) | CrossRef "replication hard to read hard to do", "difficult to pronounce risky" | no direct replication of the 2008 effort result found; Bahník & Vranka 2017 found the related pronounceability → risk effect did not generalise to new stimuli | Song kept as direction only; bahnik2017fluencyrisk added as caveat |
| Logo roundness / redesign (F03) | CrossRef "logo roundness angular replication brand commitment redesign" | searched, found nothing | C kept |
| Descriptive logos (F04) | CrossRef "logo descriptiveness replication brand" | searched, found nothing | C kept |
| Logo naturalness (F02) | CrossRef "meta-analysis brand logo design effects consumer" | no meta-analysis; Machado et al. 2015 partial support (Portugal, survey) | C kept; added |
| Aesthetic-usability (not previously a finding) | CrossRef/OpenAlex Tractinsky, Hassenzahl & Monk, Tuch | Tractinsky et al. 2000 abstract; Hassenzahl & Monk 2010 abstract (variable correlations across 25; mediated by "goodness"); Tuch 2012 abstract unavailable | F17 added at C |
| 50 ms first impression (F12, M04) | OpenAlex Tractinsky et al. 2006 consistency study | metadata only, abstract unavailable | not cited; C kept |
| Colour-emotion universality (F05) | no replication search beyond the paper | n/a | C kept |

## Problems the lead should know about
- Persian typography evidence is essentially nil. The Persian font studies the researcher saw in search summaries could not be opened (OpenAlex/Semantic Scholar rate-limited, SID.ir and Magiran blocked, web-search budget exhausted). Notes say so plainly; any advisor statement about a "best Persian font" would be unsupported.
- Jonauskaite 2020 full text was obtained via the Norwegian NVA repository after all other OA copies hit bot checks; Iran is confirmed among the 30 nations. Its sample is online adults (mostly women), not students.
- Fogg et al. 2003 remains unopened; the widely quoted 46.1% "design look" figure is out of the notes. If another domain cites it, it should be UNVERIFIED there too.
- Labrecque & Milne 2012 (colour and brand personality) could not be opened (Springer, no abstract in APIs); the claim that relied on it was removed from M01.
- Xie et al. 2018 has documented coding errors (Weissgerber et al. 2021); other domains citing it for recall effects should use the reanalysis.
- Romaniuk 2018 (book) and Phua 2026 (abstract) are unopened; the Distinctive Asset Grid is described from secondary knowledge and stays D.
