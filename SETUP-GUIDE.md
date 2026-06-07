# Setup Guide — Foundations Setup Flow

This is the live, run-it-with-the-client process for turning this generic scaffold into a
real client site foundation. It's also a teaching tool — each stage explains *why* the step
matters, written so you can say it out loud to a non-technical client and have it land.

Four stages. Don't skip the explanations — they're the difference between "Claude built me
a website" and "I understand how my site is put together and why."

---

## Stage 0 — Repo Pull & Existing-Site Scrape

**What happens:** Clone this kit into a new project folder. If the client has an existing
site, run the scraper against it to pull a content/structure baseline.

Two independent tools live in `tools/` — the scraper (Python, used now) and a screenshot
tool (Node, used later in Stage 3). Set up both now so Stage 3 isn't blocked later (full
details in `tools/TOOLS-SETUP.md`):

```bash
cd tools
pip install -r requirements.txt && playwright install chromium
npm install
python scrape-site.py https://client-existing-site.com
```

This drops markdown copies of their pages into `tools/scraped-content/`. Skim them before
the intake conversation — you'll walk in already knowing their services, tone, and what
copy is reusable vs. needs a rewrite.

**Why this matters (say this to the client):** *"Before we talk about what to build, I want
to see what you already have — so we're not starting from a blank page, and so I can ask
you sharper questions."*

## Stage 1 — Brand Intake Conversation

**What happens:** Sit with the client (in person, call, or async) and fill in
`BRAND-INTAKE.md` together. It's eight short sections — Identity, Audience, Visual Brand,
Voice, Pages Needed, Content Sources, Hard Constraints, Deploy Target. Don't rush; the
quality of every later stage depends on these answers being real, not guessed.

If they don't have an answer (no logo yet, no domain yet), write the placeholder convention
directly into the doc — `#` for URLs, a gray box note for missing photos. Moving forward
with placeholders is normal and expected; it's how the rest of the build stays unblocked.

**Why this matters (say this to the client):** *"Everything from here forward — the words
on the page, the colors, the structure — comes from what you tell me in the next twenty
minutes. There's no 'wrong' answer, just answers that make the site sound like you instead
of like a template."*

## Stage 2 — Generate Foundation Docs

**What happens:** From the filled-in `BRAND-INTAKE.md` (plus the Stage 0 scrape if there was
one), generate the four foundation documents from the templates in `.digido/`:

1. `SPEC.md` — from `SPEC-TEMPLATE.md`: what the site is, who it's for, page list, out-of-scope items, open questions (with placeholders noted)
2. `DESIGN_BRIEF.md` — from `DESIGN_BRIEF-TEMPLATE.md`: the token table filled with the client's actual palette/fonts, replacing the placeholder values in `_data/site.json` and `style.css`'s `:root` block
3. `ROADMAP.md` — from `ROADMAP-TEMPLATE.md`: phases 1-8 are pre-filled (scaffold → home → services → ... → deploy); add client-specific phases as needed
4. `STATE.md` — from `STATE-TEMPLATE.md`: starting position, points at Phase 1

Once these four exist, the project is running the same DiGido loop (`/plan` → `/execute` →
`/pause` → `/resume`) that built `rani-portfolio` over 43 phases.

**Why this matters (say this to the client):** *"These four documents are the contract
between what you asked for and what gets built. If we ever disagree about scope later, we
both go back to these — they're the source of truth, not anyone's memory of a conversation."*

## Stage 3 — Foundations Gate

**What happens:** Prove the scaffold is alive before building anything client-specific on
top of it.

```bash
npm install
npm run build
```

Confirm `_site/` generates with zero errors. Then do a quick visual token check — open
`src/css/style.css`, confirm the `:root` block now holds the client's real palette (not the
placeholder grey/black), and run a local serve (`npm start`) to eyeball the homepage.

Run through the lock-in checklist:
- [ ] `npm run build` completes with 0 errors
- [ ] `:root` tokens in `style.css` match `DESIGN_BRIEF.md`'s token table
- [ ] `_data/site.json` has real values (not "Client Name" / "example.com" placeholders) for everything the client provided — placeholders are fine for what they didn't
- [ ] Nav links in `base.njk` match the "Pages Needed" checklist from `BRAND-INTAKE.md`
- [ ] Take a screenshot (`tools/screenshot.js`) and look at it together with the client

**Why this matters (say this to the client):** *"This is the moment the project goes from
'an idea we discussed' to 'a real thing running on a screen.' Everything from here is
refinement — the foundation is locked in and it works."* This is the "it's alive" moment —
let it land before moving on. It's also the natural point to set expectations for the build
phases ahead.

---

## After the Gate

Hand off to the standard build-phase loop: `/plan` decomposes the ROADMAP into phases,
`/execute` runs them one at a time, `/pause`/`/resume` carry context across sessions. From
here it's the same pattern that built `rani-portfolio` — just pointed at a new brand.
