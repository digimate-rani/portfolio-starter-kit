# SPEC — [Client Name] Site

**Version:** 1.0
**Status:** Draft — Awaiting Approval
**Project Path:** `[fill in project path]`
**Last Updated:** [date]

---

## 1. Vision

[One paragraph: what this site is, and the single impression it should leave. Pull from
BRAND-INTAKE.md sections 1 (Identity) and 2 (Audience).]

When [target audience] lands on this site, within 10 seconds they understand:
- What [client] does
- Who it's for
- How to reach them

---

## 2. Positioning

**Core message:** [one sentence — from BRAND-INTAKE.md "one-line positioning"]

**Target audience:** [from BRAND-INTAKE.md section 2]

**Differentiator:** [what makes this client different from alternatives the audience considers]

---

## 3. Tech Stack

| Layer | Choice | Reason |
|-------|--------|--------|
| Generator | Eleventy (11ty) | Zero-framework, markdown-based, outputs pure HTML |
| Templating | Nunjucks (`.njk`) | Simple, readable, built into 11ty |
| Styling | Single hand-written CSS file | No frameworks, full control |
| Content | Markdown (`.md`) for blog + workshops | Write fast, no HTML required |
| Deploy | [from BRAND-INTAKE.md section 8] | |
| Build | `npm run build` → static `_site/` folder | One command |

**Design system:** (fill in from DESIGN_BRIEF.md once written — placeholders below)
- Colors: see `_data/site.json` → `colors` and `style.css` `:root` block
- Font: [from BRAND-INTAKE.md section 3 — default Inter / system font stack]
- Animations: [from BRAND-INTAKE.md section 7 — default: none]
- Maximum content width: `[fill in]`

---

## 4. Pages

> Use the "Pages Needed" checklist from `BRAND-INTAKE.md` section 5 to decide which of the
> sections below apply. Delete any page that wasn't checked.

### 4.1 Home (`/`)
[Section list — hero, capabilities/services overview, proof (numbers/testimonials/projects),
about, final CTA. Pull section order from the reference site or describe fresh.]

### 4.2 Services (`/services`)
[Nutshell cards only — no individual service pages, per default Hard Constraints, unless
the client explicitly wants per-service pages.]

### 4.3 Workshops (`/workshops`)
[Listing page. Card: name, short description, format, status, CTA. Adding a new one =
create `src/workshops/name.md`.]

### 4.4 Blog (`/blog`)
[Listing + individual post pages. Adding a post = create `src/blog/YYYY-MM-DD-slug.md`.]

### 4.5 Contact (`/contact`)
[Default: no form — email, calendar link, optional WhatsApp/LinkedIn. Confirm against
BRAND-INTAKE.md section 7.]

---

## 5. Folder Structure

```
[client-slug]/
├── src/
│   ├── _includes/layouts/base.njk
│   ├── blog/YYYY-MM-DD-slug.md
│   ├── workshops/workshop-name.md
│   ├── css/style.css
│   ├── images/
│   ├── index.njk
│   ├── services.njk
│   ├── workshops.njk
│   ├── blog.njk
│   └── contact.njk
├── _site/                 (generated, gitignored)
├── .eleventy.js
├── package.json
└── .digido/
```

---

## 6. Content Authoring Flow

| Task | Action |
|------|--------|
| New blog post | Create `src/blog/YYYY-MM-DD-title.md`, run build |
| New workshop | Create `src/workshops/name.md`, run build |
| Edit home copy | Edit `src/index.njk` |
| Edit services | Edit `src/services.njk` |
| Deploy | `npm run build` → upload `_site/` to host |

---

## 7. Out of Scope (Explicitly)

[Start from this default list — pulled from rani-portfolio's pattern — and adjust per
BRAND-INTAKE.md section 7:]

- Per-service detail pages
- CMS or admin panel
- User authentication
- Contact form with backend
- Animations, scroll effects, parallax
- Social media feeds
- E-commerce or payment integration
- [Add client-specific exclusions here]

---

## 8. Open Questions (Resolve Before Build — Use Placeholders, Don't Block)

1. **Domain** — use `#` as placeholder if not yet decided
2. **Calendar link** — use `#calendly` as placeholder
3. **Public email** — use a placeholder address if not yet decided
4. **Photos** — skip or use a gray placeholder box
5. **Deploy target** — [fill in from BRAND-INTAKE.md section 8]

---

## 9. Build Phases (Post-Approval)

| Phase | Deliverable |
|-------|-------------|
| 1 | Project scaffold — 11ty installed, base layout, CSS system, nav + footer |
| 2 | Home page — all sections |
| 3 | Services page |
| 4 | Workshops listing + markdown data |
| 5 | Blog listing + first post |
| 6 | Contact page |
| 7 | Polish pass — spacing, mobile, screenshot review |
| 8 | Deploy |

[Add client-specific phases (9+) as they come up — same "accrete from real work" pattern
that grew rani-portfolio's roadmap to 43 phases.]
