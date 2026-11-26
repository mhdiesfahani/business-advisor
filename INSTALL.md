# Installing Business Advisor

The skill is the `business-advisor/` folder in this repo. It's self-contained: one `SKILL.md` plus its guides,
context and research. Install it once and it's available in every conversation.

- [Claude Code, all projects (recommended)](#claude-code-all-projects-recommended)
- [Claude Code, one project only](#claude-code-one-project-only)
- [claude.ai (web and desktop app)](#claudeai-web-and-desktop-app)
- [First use](#first-use)
- [Your business profiles and privacy](#your-business-profiles-and-privacy)
- [Updating](#updating)
- [Uninstalling](#uninstalling)
- [Troubleshooting](#troubleshooting)

## Claude Code, all projects (recommended)

You need [Claude Code](https://claude.com/claude-code) and `git`.

**macOS and Linux**
```bash
# 1. Get the repo (any folder works; ~/business-advisor is used below)
git clone https://github.com/mhdiesfahani/business-advisor.git ~/business-advisor

# 2. Link the skill into your personal skills folder
mkdir -p ~/.claude/skills
ln -s ~/business-advisor/business-advisor ~/.claude/skills/business-advisor

# 3. Check: this file must exist
ls ~/.claude/skills/business-advisor/SKILL.md
```

**Windows (PowerShell)**
```powershell
git clone https://github.com/mhdiesfahani/business-advisor.git "$HOME\business-advisor"
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
New-Item -ItemType Junction -Path "$HOME\.claude\skills\business-advisor" -Target "$HOME\business-advisor\business-advisor"
```

Linking rather than copying means `git pull` updates the skill in place, and your business profiles stay in one
place. If you'd rather copy, use `cp -R ~/business-advisor/business-advisor ~/.claude/skills/` instead of step 2.

Start a new Claude Code session, then ask a business question or type `/business-advisor`.

## Claude Code, one project only

Put the skill in the project's own skills folder so it's only active there:

```bash
cd /path/to/your/project
mkdir -p .claude/skills
git clone https://github.com/mhdiesfahani/business-advisor.git /tmp/business-advisor
cp -R /tmp/business-advisor/business-advisor .claude/skills/
```

If the project is in git, keep profiles out of it, since they hold your business details:

```bash
echo ".claude/skills/business-advisor/context/businesses/" >> .gitignore
```

## claude.ai (web and desktop app)

1. Download **`business-advisor.zip`** from the
   [latest release](https://github.com/mhdiesfahani/business-advisor/releases/latest). Don't unzip it.
2. In claude.ai, open **Customize → Skills → Upload a skill** and choose the zip. If you don't see Skills, turn on
   code execution and file creation in Settings first. Skills need it.
3. Make sure the skill is switched on, then start a new chat and ask a business question.

To build the zip yourself from a clone, run this in the repo root:
```bash
zip -r business-advisor.zip business-advisor -x '*.DS_Store'
```

**On claude.ai the skill is read-only.** It can't save a profile between chats. When it creates or updates a profile
or decision log, it gives you the file to download. To keep it, put the file in
`business-advisor/context/businesses/` inside the zip, then upload the skill again:

```bash
unzip business-advisor.zip
cp ~/Downloads/my-cafe.md business-advisor/context/businesses/
rm business-advisor.zip && zip -r business-advisor.zip business-advisor -x '*.DS_Store'
```

## First use

- **Just ask.** "How much should I charge for a logo?", "Is this a good reel idea?", "Why aren't customers coming
  back?", "Name ideas for my bakery". Persian works too: «برای منوی کافه چه قیمتی بذارم؟». In Claude Code you can
  also call it directly with `/business-advisor`.
- **New business:** the first time, it runs a short intake (at most 8 questions) and writes a profile to
  `context/businesses/<slug>.md`. Answer what you can. "Don't know" is fine and is recorded as `unknown`.
- **Quick or hypothetical questions** get an answer straight away with the assumptions stated, with no profile needed.
- **Later sessions:** name the business (or work inside its project folder) and it loads the profile. With more than
  one business, it asks which one if that isn't clear, and it never carries one business's rules into another.
- **Decisions:** after a significant decision it offers to log it in `<slug>-decisions.md` with the expected result
  and a review date. Record what actually happened, and the advice gets better.
- **Markets:** Iran and the US have market files (`context/markets/`). For any other market it says so and states
  its assumptions. To add one, copy the structure of `us.md`, with a source and a `last_verified` date on every fact.

## Your business profiles and privacy

- Profiles and decision logs are plain Markdown files in `business-advisor/context/businesses/`. You can read and
  edit them yourself. Hard rules (say, "never mention prices in public copy") go in the profile's hard-rules section.
- This repo's `.gitignore` keeps that folder out of git, so `git pull` never touches your profiles, and a fork won't
  publish them unless you force it.
- Nothing is sent anywhere by the skill itself. Files are only read into your conversation with Claude.

## Updating

**Linked install:**
```bash
cd ~/business-advisor && git pull
```

**Copied install:** copy again without touching your profiles:
```bash
cd ~/business-advisor && git pull
rsync -a --exclude 'context/businesses/' ~/business-advisor/business-advisor/ ~/.claude/skills/business-advisor/
```

**claude.ai:** download the new release zip, add your profiles into `business-advisor/context/businesses/`, and
upload it, replacing the old skill.

Releases are listed under [Releases](https://github.com/mhdiesfahani/business-advisor/releases). Market and platform
facts are dated, so update every few months.

## Uninstalling

Back up `context/businesses/` first if you want to keep your profiles.

```bash
rm ~/.claude/skills/business-advisor   # removes the link (or use rm -r for a copied folder)
rm -rf ~/business-advisor              # removes the clone, including profiles stored in it
```

On claude.ai, delete the skill under Customize → Skills.

## Troubleshooting

**The skill doesn't kick in.** Type `/business-advisor` to call it directly. With many skills installed, Claude Code
may drop the descriptions of rarely used skills from its list. Either raise `skillListingBudgetFraction` in your
Claude Code settings (for example `0.02`), or add this line to `~/.claude/CLAUDE.md`:
```
For any business or marketing question, use the business-advisor skill.
```

**"File not found" for a guide or profile.** Check the folder isn't nested one level too deep:
`~/.claude/skills/business-advisor/SKILL.md` must exist, not `~/.claude/skills/business-advisor/business-advisor/SKILL.md`.

**claude.ai rejects the zip.** The zip must contain the `business-advisor/` folder with `SKILL.md` directly inside
it. Use the release zip, or build it with the command above from the repo root.

**Answers come back in the wrong language.** Set `language:` (for example `fa` or `en`) in the business's profile.

**It says a fact is stale.** Market, platform and legal facts older than 90 days are flagged on purpose. Check the
fact against a current official source, or update to the latest release.
