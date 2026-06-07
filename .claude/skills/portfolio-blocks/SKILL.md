---
name: portfolio-blocks
description: Library of reusable content blocks for client sites built from this starter kit. Trigger when the architect asks to add a named block (featured testimonial, etc.), wants to reuse a previously built block on a new page, or asks to "save this block for later". Each block has its own reference doc with the exact HTML/Nunjucks markup, CSS class names, required CSS location, and copy-paste snippets. New blocks must be saved here so the library accumulates.
auto_trigger: featured testimonial, testimonial block, reusable block, save block, block library, portfolio block
human_gate: false
---

# Portfolio Blocks - Reusable Content Library

A growing library of self-contained content blocks for client sites built from this kit. Each block lives as a reference doc under `references/` and contains:

- The HTML/Nunjucks markup (copy-paste ready)
- The CSS class names it uses
- The location of the CSS in `src/css/style.css`
- Required data (image paths, copy fields)
- Mobile breakpoint behavior

## How to use this skill

### When the architect asks to add a known block
1. List the available blocks (read filenames in `references/`).
2. Open the matching reference doc.
3. Copy the markup snippet into the target page (`src/*.njk` or `src/blog/*.md`).
4. Replace placeholder data with the architect's content.
5. Confirm CSS rules already exist in `src/css/style.css` (each reference doc lists the line range / selector). If the page is new, no CSS work needed - the styles are global.
6. Build, screenshot desktop + mobile, verify.

### When the architect asks to save a NEW block
1. Pick a kebab-case filename: `references/<block-name>.md`.
2. Document: purpose, markup, CSS selectors used, CSS location, required data fields, mobile behavior.
3. Add a one-line entry to the catalog below.

### When the architect modifies an existing block's design
1. Update the CSS in `src/css/style.css`.
2. Update the matching reference doc to reflect new markup/classes.
3. Bump the "Last updated" line in the reference.

## Available blocks

| Block | File | Use case |
|-------|------|----------|
| Featured Testimonial | [`references/featured-testimonial.md`](references/featured-testimonial.md) | 2-col layout: text left (badge / title / desc / highlighted quote), image right. For showcasing a single VIP testimonial with a screenshot. |

## Conventions

- All block CSS lives in `src/css/style.css` under a comment header (`/* Featured testimonial block ... */`).
- Class names use a short prefix tied to the block (e.g. `feat-testimonial-*`). No BEM, no nesting frameworks.
- Mobile breakpoint = `@media (max-width: 768px)` (matches the rest of the site).
- Images go through `{% image %}` shortcode - see [`.claude/skills/eleventy-image-handling/SKILL.md`](../eleventy-image-handling/SKILL.md) before writing image CSS.
- Reuse `.sec-tag` for the small uppercase badge label - it's already styled site-wide.

## Quality bar before saving a new block

- [ ] Works at 1440px desktop, 768px tablet, 390px mobile
- [ ] Uses tokens from the design system (`--black`, `--mid`, `--border`, etc.) - no hard-coded hex
- [ ] Headlines in Title Case
- [ ] No em dashes in copy (use plain hyphen `-`)
- [ ] Image rule follows the eleventy-image-handling pattern (no `aspect-ratio` + `width:100%` on `<img>` without explicit `height`)
- [ ] Screenshot saved to `.digido/screenshots/<block-name>-desktop.png` and `<block-name>-mobile.png`
