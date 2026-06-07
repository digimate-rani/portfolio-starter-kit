# ROADMAP — [Client Name] Site

> Phases 1-8 are pre-filled — they're the same foundation sequence that built
> `rani-portfolio` (and proved out in this kit's `SETUP-GUIDE.md` Stage 2-3). Run them in
> order. Add client-specific phases (9+) as real work surfaces — that's how the source
> project's roadmap grew to 43 phases organically. Don't pre-plan phases you don't have
> information for yet.

---

## Phase 1 — Project Scaffold

**Goal:** 11ty installed, base layout wired to `_data/site.json`, CSS tokens replaced with
the client's real palette from `DESIGN_BRIEF.md`, nav + footer linked to the confirmed page list.

**Done when:** `npm run build` produces `_site/` with zero errors and the homepage shows
the client's real name, colors, and nav links (not placeholders).

---

## Phase 2 — Home Page

**Goal:** All sections from `SPEC.md` §4.1 built with real client copy (or clearly marked
placeholder copy where content isn't ready).

**Done when:** Home page reads like the client, not like a template.

---

## Phase 3 — Services Page

**Goal:** Nutshell service cards per `SPEC.md` §4.2 — no individual service pages unless
explicitly scoped in.

**Done when:** Every service the client listed in `BRAND-INTAKE.md` has a card with a CTA to contact.

---

## Phase 4 — Workshops Listing

**Goal:** Listing page wired to the `workshops` collection; at least one real or placeholder
workshop markdown file in `src/workshops/`.

**Done when:** Adding a new `.md` file to `src/workshops/` makes it appear on the page with no template edits.

---

## Phase 5 — Blog Listing + First Post

**Goal:** Listing page wired to the `blog` collection; one real or placeholder post in `src/blog/`.

**Done when:** Adding a new `.md` file to `src/blog/` makes it appear, sorted newest-first, with no template edits.

---

## Phase 6 — Contact Page

**Goal:** Contact page per `SPEC.md` §4.5 — email, calendar link, optional WhatsApp/LinkedIn.
No backend form unless the client explicitly asked for one (flag this as a scope change if so).

**Done when:** Every contact channel the client confirmed in `BRAND-INTAKE.md` is live and clickable.

---

## Phase 7 — Polish Pass

**Goal:** Spacing, mobile responsiveness, and a screenshot review against the
`DESIGN_BRIEF.md` token table and grid patterns.

**Done when:** Desktop (1440px) and mobile (390px) screenshots both look intentional —
no overflow, no orphaned text, no broken images.

---

## Phase 8 — Deploy

**Goal:** Site live at the confirmed deploy target from `BRAND-INTAKE.md` §8.

**Done when:** The real domain (or a staging URL) serves the built site and the client can see it.

---

<!--
Add new phases below this line as they come up. Use the same format:
## Phase N — [Name]
**Goal:** ...
**Done when:** ...
-->
