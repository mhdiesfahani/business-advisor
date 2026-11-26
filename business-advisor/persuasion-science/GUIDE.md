---
name: persuasion-science
description: "Behavioural science for marketing and sales, graded by what replicates: social proof, scarcity, defaults, anchoring, framing, loss aversion, reciprocity, choice overload, nudges. Use for: will this persuade, psychology of selling, does scarcity work. Persian: روانشناسی فروش، متقاعدسازی، اثبات اجتماعی، کمیابی، ترغیب مشتری"
---

# Persuasion science

Answers which psychological levers actually move buyers, by how much, for whom, and which famous "tricks" failed
replication. Covers Cialdini's principles one by one, defaults, framing, loss aversion, anchoring, choice overload
and nudges. Grades: A meta-analysis or large replication · B several independent studies or large disclosed data ·
C one study or lab/small sample · D framework, untested · X myth · J advisor judgment. Claim format:
`[grade | source ids | context] (finding id)`; ids without a domain prefix are `persuasion-science-Fnn`.

## Before you answer
If you came here without `business-advisor`, follow its first steps: identify the business, read its profile
(`context/businesses/<slug>.md`) and market file
(`context/markets/<market>.md`). This skill is general knowledge; one business's
rules never apply to another.

Facts that change a persuasion answer (ask for at most three that are missing):
1. **Who is the buyer and how much do they know?** First-time buyer of an unfamiliar category, or a regular or
   expert (B2B buyer, repeat customer)? Cue effects shrink with knowledge (contradictions-b §17).
2. **What is the outcome?** A click, a stated intention, a sign-up, a paid purchase, a renewal. Most evidence is on
   intention; sales effects are smaller (contradictions-b §13).
3. **Is the claim behind the tactic true?** Real stock, real deadline, real reviews, real prior price.
4. **Volume:** can the business measure a small effect at all? Most effects here are too small for small-business
   traffic (research-and-measurement-F11).
5. **Price and stakes:** costly, considered purchases (B2B, construction, high-ticket services) are least moved by
   pressure cues.

## What the evidence says
**The base rate: most effects shrink**
- Published social-science effects replicate about half the time or less, at about half the original size (Many Labs
  2: median d 0.60 originals vs 0.15 replications). [A | osc2015reproducibility, camerer2018replicability,
  klein2014manylabs1, klein2018manylabs2 | lab, mostly Western] (F16)
- Nudges overall: d ≈ 0.43 before bias correction; about 0.04 after robust Bayesian correction; large unexplained
  variation. [A for "small, heterogeneous, bias-sensitive" | mertens2022nudge, maier2022nonudging, szaszi2022nudge |
  health, food, environment, finance] (F14)
- At scale, US nudge-unit trials averaged about 1.4 percentage points (8% relative) vs 8.7 pp (33.4%) in published
  academic trials. [B | dellavigna2022rcts | 126 RCTs, 23 million people, government messages] (F15)
- Stated intention is a weak proxy: a d = 0.66 change in intention produced d = 0.36 in behaviour.
  [A | research-and-measurement-F04 | health-behaviour heavy]

**Levers with the best support**
- **Defaults** shift choices by a medium amount on average (d = 0.68, 58 studies), with wide variation; bias-corrected
  "structure" nudges about d = 0.12 with a wide interval. [A | jachimowicz2019defaults, maier2022nonudging | lab and
  field, B2C] (F09). Pre-select only among options the buyer is already choosing; never pre-tick anything that adds
  money (EU Directive 2011/83/EU Art. 22; dark pattern) (F09, contradictions-b §2).
- **Anchoring** on numeric estimates is large and robust (Many Labs d ≈ 1.2-2.4); anchoring of willingness to pay is
  moderate (r = 0.267, an upper bound), weakest with random anchors. [A | klein2014manylabs1, schley2026anchoring,
  li2021anchoring | mostly lab] (F13). For real reference prices read "plausible, moderate, unproven" (pricing-F36).
- **Mere exposure:** familiarity raises liking, then flattens or falls (inverted U for visual stimuli). [A |
  montoya2017mereexposure | lab] (F06)

**Levers that are small, conditional or unproven for sales**
- **Scarcity** raises stated purchase intention by about d = 0.3 (time 0.34-0.40, supply 0.39), about twice as much
  for low-familiarity brands (0.41 vs 0.21); mostly student vignettes, weak bias checks, so an upper bound.
  [B for intention; unknown for sales | barton2022scarcity, ladeira2023scarcity | B2C, lab/online] (F07). A bare
  "must act now" message did not raise purchase of a costly service in the one consequential test. [C |
  ethics-and-dark-patterns-F03]
- **Loss aversion:** losses weigh somewhat more than gains in risky choice, about 1.07 to 1.74 depending on method
  (1.96 uncorrected); lower with domain knowledge, higher for older consumers. [A for "size uncertain, below 2" |
  brown2024lossaversion, walasek2024lossaversion, yechiam2025lossaversion | choice tasks] (F11); [B |
  mrkva2020lossaversion, gal2018lossaversion] (F12)
- **Gain vs loss framing** of messages: tiny differences (r = .03 and r = -.04). [A | okeefe2007framing,
  okeefe2009framing | health messages] (F10)
- **Choice overload:** no reliable average effect; overload appears with complex sets, hard tasks, unclear
  preferences and effort-minimising buyers. [A for "conditional"; B for the moderators | scheibehenne2010overload,
  chernev2015overload, mcshane2018choiceoverload | B2C] (F17)
- **Social proof:** descriptive-norm letters cut energy use about 2%, less at later sites. [B | allcott2011norms,
  allcott2015siteselection | US utilities, 8.6m households] (F04). The famous hotel-towel "same room" advantage did
  not replicate cleanly. [C | bohner2014towels | 2 German hotels] (F03)
- **Reciprocity (door-in-the-face):** small effect on what people say (r = .126), none significant on what they do
  (r = .052). [A | feeley2012ditf, genschow2021ditf] (F01)
- **Commitment (foot-in-the-door):** weak and inconsistent; nearly half the early studies found nothing or the
  reverse. [B | beaman1983fitd, burger1999fitd | pre-2000, prosocial requests] (F02)
- **Authority:** obedience shown in a lab; no source tests authority cues in selling. [C | burger2009milgram] (F05)
- **Unity / shared identity:** no verified study. [D] (F08)

## How to apply it
Treat every lever as a hypothesis whose size is smaller than the book says (F16, A). Order of effort [J, from the
grades above]:
1. **Fix the offer, price and clarity first.** They dwarf cue effects.
2. **Use structure that serves the buyer:** a sensible default among chosen options, a recommended package, less
   friction (F09, F14).
3. **State true information that happens to persuade:** real stock, real dates, real review counts, a real higher
   option shown first (F04, F07, F13).
4. **Use cues last,** and only honest ones. Expect a few percent at most (F15).

By business type:
- **New or unknown brands, first-time buyers:** cues matter most here (scarcity on intention about twice as large for
  unfamiliar brands, F07; contradictions-b §17). Make real reviews, real limits and real credentials visible.
- **Established businesses with regulars:** cues matter least, and one that feels like a trick costs most [J;
  pricing-F24, C].
- **B2B and expert buyers:** almost no evidence; loss aversion is lower with domain knowledge (F12, B). Use
  information, references and risk reduction (`b2b-sales`), not pressure.
- **Local services and hospitality:** the social proof with field evidence is genuine reviews and responding to them
  (consumer-and-local-marketing-F09, C). See `consumer-and-local-marketing`.
- **Large-traffic e-commerce or apps:** can measure small effects; still use preset sample sizes
  (research-and-measurement-F10).
- **Iran:** misleading-advertising law applies (ethics-and-dark-patterns-F14); in high inflation "price goes up on
  date X" is often true and then honest scarcity [J; contradictions-b §1].

To audit a tactic someone proposes, load `references/playbook.md`.

## Contradictions to explain
- **Scarcity** (contradictions-b §1): B on intention vs C for no effect of bare urgency on a costly service. Real,
  verifiable limits plausibly help, most for experiences and lesser-known brands; urgency wording alone on an
  expensive service probably does little.
- **Defaults** (§2): best-supported nudge among chosen options (A) vs dark pattern when it adds a charge (legal).
  Same mechanism, different object.
- **Anchoring** (§3): huge for trivia estimates, moderate for valuation. Use moderate.
- **Framing** (§4): valence wording barely matters (A); the reason given for a price change matters a lot (C).
- **Emotional vs rational** (§8): emotion for reach and sharing (B); clear facts with the brand visible for
  conversion (C). "Buy on emotion, justify with logic" is a myth.
- **Social proof** (§10): real reviews at the moment of choice have field support; norm messages are small at scale;
  fabricated popularity is a dark pattern.
- **Repetition** (§12): repeating a checkable factual claim helps belief (A); repeating the same creative wears out.
- **Intention vs behaviour** (§13): halve intention-based effects before calling them sales effects (J on an A base).
- **Who is moved by cues** (§17): unfamiliar brands, new items, first-time buyers most; regulars and experts least.

## Common mistakes
- **Quoting book effect sizes.** Originals shrink by about half on replication (F16, A). Say "small, maybe".
- **"Losses loom twice as large."** About 1.07-1.74 and disputed (F11, A); loss-framed copy barely differs from
  gain-framed (F10, A). Pick the clearer honest wording.
- **Fake or bare urgency.** Intention effects are an upper bound and the one consequential test found nothing for a
  costly service (F07; ethics-and-dark-patterns-F03). State real limits only.
- **Cutting a menu or catalogue on the jam study.** No reliable average overload (F17, A). Simplify for novices and
  complex choices; keep the range regulars use.
- **Pre-ticking paid extras as "a default".** Defaults evidence (F09) is about choosing among options, not adding
  charges; it is unlawful in the EU and a dark pattern.
- **Citing social priming, ego depletion or power posing.** Failed replications (M02-M04, X).
- **Reading an intention effect as a sales effect** (contradictions-b §13).
- **"Test it" at low traffic.** Effects of this size are undetectable for most small firms
  (research-and-measurement-F11, C). Adopt honest options that serve the buyer and move on.
- **Using Cialdini's list as proof.** It is a checklist of hypotheses with mixed support (Frameworks, D).

## When this doesn't apply
- Nearly all evidence is Western, B2C, lab or online, and on stated intention. B2B, small local firms, Iranian buyers
  and actual purchases are largely untested: label transfers J.
- Health, energy and government messaging dominate the field evidence (F04, F10, F14, F15). Commercial transfer is
  plausible but unmeasured.
- Expert and repeat buyers: cue effects shrink with knowledge (F12, contradictions-b §17).
- Regulated or high-stakes decisions (finance, health, legal): consumer law constrains defaults, framing and urgency
  more tightly; check `ethics-and-dark-patterns`.

## Do not use
Full list and law: `ethics-and-dark-patterns`.
- **Fake scarcity or countdown timers.** Deceptive, legal risk (FTC, EU, Iran misleading-advertising law), lost
  trust; and the evidence for sales effects is thin. Honest version: real stock, real deadlines.
- **Pre-ticked paid extras, hidden opt-outs, hard-to-cancel defaults.** EU Directive 2011/83/EU Art. 22; listed dark
  patterns. Honest version: a default among options the buyer is choosing, easy to change.
- **Invented social proof** ("2,000 people bought today", fake reviews). Honest version: real counts, real reviews.
- **Fake "was" prices as anchors.** EU 30-day lowest-price rule (ethics-and-dark-patterns-F11). Honest version: a real
  prior price or a real higher option.
- **Fear without a remedy.** Fear appeals work only paired with a doable action (copywriting-F12, A); never invent a
  risk.

## Where the evidence is thin
No study found on: unity / shared identity (F08); authority cues in commercial settings (F05); liking via
similarity or compliments; any persuasion lever in B2B; small or local businesses; Iran or non-Western markets;
actual purchases for scarcity (24 of Barton's effect sizes measured behaviour). Not opened: Falk 2007 (gifts in the
field), Scheibehenne et al. 2016 towel re-analysis (UNVERIFIED pooled support for norm messages), Rohrer et al. 2015
money priming.

## References
- `references/evidence.md`: every finding (F01-F17), the Cialdini framework scorecard and myth pointers, with sizes
  and boundary conditions. Load for exact numbers or limits.
- `references/playbook.md`: how to audit a proposed persuasion tactic, and the honest version of each principle by
  business type. Load when someone asks "should we use X" or "will this persuade".
- Myths in detail (jam study, ego depletion, social priming, power posing, "nudges work", "2x losses", "scarcity
  always works"): `marketing-myths`.
- Deep notes: `research/notes/persuasion-science.md`; full citations:
  `research/sources.jsonl`.
