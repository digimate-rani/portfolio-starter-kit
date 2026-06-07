# Portfolio Starter Kit

A brand-agnostic Eleventy scaffold + a guided "brand intake → foundation docs → scaffold
verification" flow, distilled from building [`rani-portfolio`](https://ranifrah.com) over
43 phases. Use it to run the same foundations process with a new client - it doubles as a
teaching tool for non-technical builders working through the DiGido method for the first time.

## What's in here

```
README.md                # this file
SETUP-GUIDE.md           # the 4-stage flow doc - run it live with the client
BRAND-INTAKE.md          # fillable questionnaire template
package.json             # generic Eleventy 3.x scaffold deps/scripts
.eleventy.js             # passthrough copy, collections, image shortcode (genericized)
src/                     # scaffold: layout, CSS tokens, page stubs, content folders
.digido/                 # SPEC / DESIGN_BRIEF / ROADMAP / STATE templates
.claude/skills/          # 11 curated skills (see below)
tools/                   # portable scraper + screenshot tool, self-contained
```

## How to use this for a new client

1. **Clone** this repo into a new project folder named for the client.
2. **Run Stages 0-3 from `SETUP-GUIDE.md`** in order:
   - Stage 0: pull the repo, scrape the client's existing site for a content baseline (`tools/`)
   - Stage 1: fill in `BRAND-INTAKE.md` together, live
   - Stage 2: generate `SPEC.md` / `DESIGN_BRIEF.md` / `ROADMAP.md` / `STATE.md` from the `.digido/*-TEMPLATE.md` files
   - Stage 3: foundations gate - `npm install && npm run build`, visual token check, lock-in checklist
3. **Hand off to the build-phase loop** - `/plan` → `/execute` → `/pause`/`/resume` - same pattern that built `rani-portfolio`.

Each stage in `SETUP-GUIDE.md` includes the *why* behind it, written so you can say it out
loud to a client and have it land - that's the teaching layer.

## Curated skill set

Not all 21 skills from the source project made the cut - only the ones that are generic or
core to the DiGido workflow:

**Generic, copied as-is:**
- `eleventy-image-handling` - the eleventy-img height/aspect-ratio bug fix pattern (universal gotcha)
- `portfolio-blocks` - reusable-block reference methodology
- `interlink-posts` - semantic blog cross-linking workflow
- `meta-manager` - SEO metadata system (needs only `_data/site.json` filled per client)

**DiGido core workflow:**
- `specifications`, `Planner`, `executor`, `codebase-mapper`, `verifier`, `skill-advisor`

**Meta / testing:**
- `two-hats-tester` - run-and-fix protocol for dry-running a skill, command, or doc flow (like this one) and patching friction at the source as you find it

**Left out deliberately:** `architect-mirror`, `context-health-monitor`, `error-triage`,
`add-free-resource`, `publish-blog-post` - either project-scale-dependent (only earn their
keep at 10+ phases) or too brand/language-specific to generalize cheaply. Add them back from
`rani-portfolio`'s `.claude/skills/` if a client project grows large enough to need them.

## Design decisions baked into the scaffold

These mirror the defaults that worked for `rani-portfolio` - keep them unless the client's
`BRAND-INTAKE.md` answers say otherwise:

- No individual service pages - nutshell cards only, CTA to contact
- No contact form - email + calendar link only
- Blog and workshops = markdown files, auto-published on build
- CSS lives in a single `src/css/style.css` file - no CSS-in-JS, no frameworks
- No JavaScript animations or heavy JS - static HTML only
- Inter font (or system font stack as fallback)

`_data/site.json` and the `:root` token block in `style.css` currently hold **placeholder**
values - replacing them with the client's real brand is the whole point of Stage 2-3.

## Verification before you push

```bash
npm install && npm run build
```

Should produce `_site/` with zero errors - the same "it's alive" check `SETUP-GUIDE.md`
teaches clients to run. This step is intentionally left undone in the freshly-cloned kit
to keep it lean; run it once per new client project.
