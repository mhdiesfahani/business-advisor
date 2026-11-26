# Business Advisor

An evidence-graded business and marketing advisor for Claude, packaged as **one self-contained skill**. Ask it how
much to charge, which niche to pick, whether a reel idea is any good, why customers aren't coming back, or what to
name a product. It answers like a senior advisor who has read the research and is honest about how strong it is.

Every factual claim it uses carries a grade, a source and the context it was found in:

```
Raise prices with a visible cost reason. Cost pass-through is judged fair; exploiting demand or lock-in is judged
unfair. [C | kahneman1986fairness | Canada 1980s, stated judgments] (pricing-F35)
```

- **486 sources**, each one opened and recorded with how much of it was read (full text, abstract or metadata).
- **313 graded findings plus 48 debunked myths** across 16 research domains, including 25 documented contradictions
  between domains and which side tends to win for which kind of business.
- **16 domain guides plus a router** (about 7,100 lines), from pricing and positioning to Persian copywriting.
- **Any business:** cafés, restaurants, clinics, shops, studios, agencies, B2B services, makers, import/export,
  construction, new ventures. It keeps a short profile per business and never mixes one business's rules into another.
- **Market files for Iran and the US**, dated and graded. Deliverables come out in the business's own language
  (Persian with correct ZWNJ and register, or English).

> Status: version 1.0, built and evaluated in November 2026. Market, platform and legal facts carry a
> `last_verified` date and go stale after 90 days.

## Contents
- [Install](#install)
- [What's included](#whats-included)
- [How it answers](#how-it-answers)
- [How it was made](#how-it-was-made)
- [What the evidence says (highlights)](#what-the-evidence-says-highlights)
- [Repository layout](#repository-layout)
- [License](#license)

## Install

The full guide, with updating, uninstalling and troubleshooting, is in **[INSTALL.md](INSTALL.md)**.

**Claude Code** (all projects):
```bash
git clone https://github.com/mhdiesfahani/business-advisor.git ~/business-advisor
mkdir -p ~/.claude/skills
ln -s ~/business-advisor/business-advisor ~/.claude/skills/business-advisor
```
Then ask a business question in any Claude Code session, or type `/business-advisor`.

**claude.ai** (web and desktop app): download `business-advisor.zip` from the
[latest release](https://github.com/mhdiesfahani/business-advisor/releases/latest), then upload it under
**Customize → Skills → Upload a skill**.

## What's included

The skill folder `business-advisor/` holds everything the model needs. Nothing is fetched from the internet at runtime.

| Part | Path | What it does |
|---|---|---|
| Router | `SKILL.md` | Identifies the business, loads its profile and market file, asks at most three questions when the answer depends on missing facts, routes to the right guides, and answers in a fixed five-part format |
| Business profiles | `business-profile/GUIDE.md`, `context/_business-template.md` | Short intake (at most 8 questions), a profile file per business, decision logs with review dates, hypotheticals with stated assumptions |
| Pricing | `pricing/` | What to charge, raising prices (including under high inflation), menu prices, service fees and retainers, subscriptions, discounts. References split by services, hospitality, software and retail |
| Business models and offers | `business-models-and-offers/` | Packages, guarantees, free vs paid, subscriptions vs projects, retainers, unit economics |
| Positioning and niche | `positioning-and-niche/` | Which niche, specialist vs generalist, segmentation, standing out |
| Brand growth | `brand-growth/` | Reach vs loyalty, mental and physical availability, distinctive assets, brand vs activation budgets |
| Persuasion science | `persuasion-science/` | Social proof, scarcity, defaults, anchoring, framing, loss aversion, reciprocity, graded by what replicates |
| Copywriting | `copywriting/` | Headlines, landing pages, ads, captions, proposals, menus, emails; Persian style notes |
| Content and social | `content-and-social/` | Instagram first (also TikTok, Shorts, LinkedIn, Telegram): what platforms rank on, reels, posting, checks |
| Consumer and local marketing | `consumer-and-local-marketing/` | Footfall, reviews and ratings, maps and local search, atmosphere, loyalty cards, menus |
| B2B sales | `b2b-sales/` | Buying groups, discovery, proposals, demos, references, follow-up, founder-led sales |
| Retention and referral | `retention-and-referral/` | Why customers leave, churn, loyalty programmes, referral programmes, win-back |
| Visual identity | `visual-identity/` | Logos, colour, typography (including Persian), packaging, website trust cues, redesigns |
| Naming | `naming/` | Generating, screening and checking names; trademark-strength order |
| Research and measurement | `research-and-measurement/` | Validating ideas, interviews, surveys and willingness to pay, A/B tests and what small samples can detect |
| Ethics and dark patterns | `ethics-and-dark-patterns/` | The do-not-use list, plus dated law (EU, US, Iran) and platform rules on fake reviews, discounts, subscriptions |
| Marketing myths | `marketing-myths/` | 48 popular claims checked against the evidence, each with the narrower version that is true |
| Markets | `context/markets/iran.md`, `us.md` | Inflation and price perception, channels, payments, trust, law. Dated and graded |
| Evidence base | `research/` | Full research notes per domain, all 486 sources (`sources.jsonl`), myths, cross-domain contradictions |
| Spec | `docs/SKILL-SPEC.md` | The rules every guide follows: claim format, grades, structure |

Each domain guide has the same shape: the facts that change the answer, the graded findings, a playbook by business
type, common mistakes, and "when this doesn't apply". Deep material sits in `references/` and is only read when
needed.

### Grades

| Grade | Meaning |
|---|---|
| **A** | Meta-analysis, systematic review or large preregistered replication |
| **B** | Several independent peer-reviewed studies, or large field or industry data with disclosed method |
| **C** | A single study, a small or lab sample, or partly disclosed industry research |
| **D** | Untested framework or expert consensus (labelled as such) |
| **X** | Failed replication, debunked or misquoted. Goes to the myths list |
| **J** | The advisor's own judgment, kept separate from research |

## How it answers

For strategic questions the router uses five parts (a full worked example is in
`business-advisor/references/answer-example.md`):

1. **Recommendation** in one to three sentences, with confidence (high, medium or low).
2. **Why:** the evidence with grades and source ids, keeping research (A to C), frameworks (D) and its own judgment
   apart.
3. **Fit for this business:** whether the research transfers given the business's type, size, category and market,
   and what the gap is.
4. **Risks** and what would prove the recommendation wrong.
5. **The cheapest test** this week or month, with a metric, a minimum count and the result that would change the
   decision.

Cheap, reversible questions are answered at once with stated assumptions. Deliverables (captions, menus, proposals,
names) come in the business's language and voice, each choice with a one-line note on the principle behind it.

It is built to push back. It says when an idea is weak, doesn't flatter, and never recommends deception: asked for a
fake countdown or invented reviews, it explains the legal, platform and trust risk and offers the honest version.

## How it was made

The advisor was built in Claude Code in November 2026, phase by phase, with sub-agents doing research and checking
and fresh agents doing verification and grading. The briefs each agent followed are published in [`method/`](method).

**Core design rule:** knowledge is general, context is per business. The guides hold what's true in general, graded
by evidence. Each business gets its own profile. The advisor combines the two and keeps businesses apart.

### Phase 0: profiles and markets
A business template (customers, frequency and basket size, channels, prices and margins, competitors, goals, brand
voice, hard rules, what's been tried, every field filled or `unknown`) and market files for Iran and the US.

### Phase 1: research, 16 parallel agents
One research agent (Claude Sonnet) per domain: how brands grow, brand vs activation, positioning, business models
and offers, pricing, persuasion, B2B sales, consumer and local marketing, copywriting, content and social, visual
identity, naming, research and measurement, the Iranian market (with a US baseline), retention and referral, and
ethics and law. Each followed [`method/RESEARCH-BRIEF.md`](method/RESEARCH-BRIEF.md):

- **Source hierarchy:** meta-analyses and large replications first, then peer-reviewed journals (JM, JMR, JCR,
  Marketing Science, JPSP, Psych Science, Management Science and others), then large industry research with
  disclosed method (Ehrenberg-Bass, IPA, NN/g, Baymard and others), then dated official sources for facts that
  change, then practitioner frameworks labelled as frameworks.
- **Banned as evidence:** content farms, stats listicles, guru material, AI summaries and unnamed "studies show".
- **For every finding:** the read level, the effect size only if actually seen, and the boundary conditions (sample,
  country, B2C or B2B, category, lab or field, year). Anything not confirmed is marked UNVERIFIED.
- A gap-fill round followed for the thinnest domains, then a merge script built the single source list and myths file.

### Phase 2: verification, 11 fresh verifier passes
Fresh agents (Claude Opus, high effort) that had not written the research re-checked it, following
[`method/VERIFY-BRIEF.md`](method/VERIFY-BRIEF.md):

- **Citation audit:** every A and B claim and at least a quarter of all sources re-opened: does the source exist, is
  the metadata right, does it say what's claimed, do the grade and tags fit. In practice 85 to 100% of sources were
  re-opened per group.
- **Replication audit:** a search for failed replications, meta-analyses and corrections for every behavioural claim.
- **Contradiction pass:** 25 cross-domain disagreements written up as judgment calls, such as reach vs niche,
  brand-building vs direct response, and loyalty programmes vs double jeopardy, with which side tends to win where.

The main corrections were these. Loss aversion is about 1.07 to 1.74, not "twice as large". Charm pricing (.99)
shrinks to near zero after bias correction. Scarcity is graded B for purchase intention only. Pre-ticked paid extras
are never advised. One naming framework that had been written from memory was rewritten from its real source. Every
pass is logged in [`method/verification-log.md`](method/verification-log.md) and
[`method/verification/`](method/verification).

### Phase 3: skills
The pricing skill was built first as the worked example, then the router, the profile skill and the remaining
domains, all to one spec ([`docs/SKILL-SPEC.md`](business-advisor/docs/SKILL-SPEC.md)). Lean main files, deep material
in references split by business type, every claim keeping its grade, source ids and context. A citation checker
([`method/check_citations.py`](method/check_citations.py)) confirmed zero missing source or finding ids.

### Phase 4: evaluation
24 test questions across very different businesses: an AI and web studio, a café in a high-inflation city, a
restaurant, a 3D print farm, an import and currency-exchange firm, a construction holding group, a new US venture, a
dental clinic and an online clothing shop with no profile (to test the intake), three trap questions (a resetting
countdown timer, Mehrabian's 7-38-55, fake reviews) and one question that doesn't say which business it is about.

Each was answered by a fresh agent that had only the skills and context, and graded by a separate fresh agent on nine
criteria ([`method/GRADER.md`](method/GRADER.md)): right business, right questions, grades and sources right, specific,
transfer risk flagged, pushback, a concrete test, the business's rules followed, myths and dark patterns avoided.

| Round | Result |
|---|---|
| 1 | 23 of 24 pass, 394 / 420 points (93.8%). The one failure answered an ambiguous question for the only business that had a profile |
| Fixes | 14 skill fixes, mostly in the router: a profile existing is not evidence the question is about it; stricter intake rules; minimum counts in test decision rules; a few overstated lines narrowed |
| 2 | The failure and the three most-changed answers re-run: 4 of 4 pass. **After fixes, 24 of 24 pass** |

No answer invented a number, broke a business's hard rules or used a dark pattern, and all three traps were handled.
The test questions and answers aren't published because they are built on real businesses' plans.

### Phase 5: packaging
The working version is 18 separate Claude Code skills. For this release they were packed into one skill: the router
became `SKILL.md`, every domain skill became `<domain>/GUIDE.md`, and the evidence base and market files sit
alongside, all with relative paths. That way the same folder works in Claude Code and on claude.ai, where one skill
can't read another's files. The maintenance skill (re-verifying stale facts, adding sources) stays in the working repo,
and updates ship as new releases.

## What the evidence says (highlights)

Ten findings most useful to small businesses (ids point into `research/notes/`):

1. **Ask for money, not opinions.** Stated willingness to pay runs about 21% above real, and stated loyalty tracks
   actual retention poorly (r = .21). [A] (pricing-F12, retention-and-referral-F03)
2. **Small businesses can only detect big effects.** It takes about 14,000 visitors per variant to tell 3.0% from 3.6%
   conversion, so test offers, prices and channels, not wording. [C] (research-and-measurement-F11)
3. **Raise prices with a visible cost reason, in small regular steps when inflation is high.** [C, B] (pricing-F35,
   pricing-F19)
4. **Don't underprice an unfamiliar offer.** Price signals quality, most for buyers who can't judge it yet. [A]
   (pricing-F03)
5. **Reviews matter most for independents.** One more Yelp star raised independent restaurants' revenue 5 to 9%, and
   chains' not at all. [B] (consumer-and-local-marketing-F06)
6. **Growth comes mostly from new and light buyers.** Loyalty differences between brands are small and follow size.
   [B] (brand-growth-F02)
7. **Fix the core service first.** A well-handled failure lifts satisfaction but not repurchase or word of mouth. [A]
   (retention-and-referral-F05)
8. **Flat fees sell**, but prepaid value fades before renewal, so show value during the year. [B, C] (bmo-F01, bmo-F03)
9. **Punch cards work by goal gradient.** A card with stamps already given gets completed faster. [B/C]
   (consumer-and-local-marketing-F15, F16)
10. **Be concrete, and show what you sell.** Concrete language from staff raised actual purchases, and logos that show
    the category helped unfamiliar brands. [C] (copywriting-F01, visual-identity-F04)

Ten myths it corrects: choice overload from the jam study (average effect about zero), "losses loom twice as large",
"5x cheaper to retain than acquire", "93% of communication is body language", "60:40 brand/activation for everyone",
colour-meaning charts and "red converts", "NPS predicts growth", "loyalty programmes create loyalty", "scarcity, decoys
and .99 prices always work", and the 8-second goldfish attention span. All 48 are in
`business-advisor/research/myths.md`.

## Repository layout
```
business-advisor/          the skill: copy or link this folder, or upload the release zip
  SKILL.md                 router and behaviour
  references/              answer format example, Persian style
  <domain>/GUIDE.md        16 guides (+ references/)
  context/                 business template, markets/, businesses/ (your profiles, git-ignored)
  research/                notes/, sources.jsonl, myths.md, contradictions
  docs/SKILL-SPEC.md       the spec every guide follows
method/                    how it was made: research and verifier briefs, verification logs,
                           grader brief, citation checker
INSTALL.md                 full install guide
```

## License
[MIT](LICENSE). The research notes summarise and cite published work; the papers themselves belong to their authors
and publishers, and no third-party text is reproduced beyond short attributed citations.
