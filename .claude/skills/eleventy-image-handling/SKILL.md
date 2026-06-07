---
name: eleventy-image-handling
description: Rules for adding images via @11ty/eleventy-img without breaking layout. Always trigger this skill when adding, replacing, or styling images on a client site built from this kit (or any 11ty project using eleventy-img).
auto_trigger: image addition, image replacement, image styling, eleventy-img, picture element, aspect-ratio on images
human_gate: false
---

# Eleventy Image Handling — Mandatory Rules

> **TRIGGER:** Any task that adds, replaces, or styles images rendered through the `{% image ... %}` shortcode (powered by `@11ty/eleventy-img`).

This skill exists because **the same bug has been hit twice now** (about-photo in session 0003, testimonial wall in session ≈11). Read this BEFORE writing any image-related CSS.

---

## The Bug — How `@11ty/eleventy-img` Breaks Layouts

`@11ty/eleventy-img` outputs markup like:

```html
<picture>
  <source ... />
  <img src="..." alt="..." width="1080" height="1350" loading="lazy" decoding="async">
</picture>
```

The **`width` and `height` HTML attributes** are baked in at build time from the source image's native pixel dimensions.

### What goes wrong

If your CSS is:
```css
.my-image-grid img {
  width: 100%;
  aspect-ratio: 3 / 4;
  object-fit: cover;
}
```

→ `width: 100%` correctly overrides the HTML `width` attribute.
→ But `aspect-ratio` does **NOT** override the HTML `height` attribute.
→ The browser uses the HTML `height="1350"` as the rendered height.
→ Result: an image stretched to **`container-width × 1350px`** — a giant column instead of a 3:4 thumbnail.

This is what produced:
- Session 0003: about photo rendering 260×1350 instead of 260×346
- Session ~11: testimonial wall screenshots rendering as huge columns instead of grid thumbnails

---

## The Fix — Required CSS Pattern

Two-rule pattern: outer element (`<picture>` or wrapper div) carries the aspect-ratio; inner `<img>` fills it with explicit `height: 100%`.

### Pattern A — `<picture>` is direct child of grid

```css
.my-grid picture {
  display: block;
  width: 100%;
  aspect-ratio: 3 / 4;     /* or whatever ratio */
  overflow: hidden;
  /* border, etc. */
}
.my-grid img {
  display: block;
  width: 100%;
  height: 100%;            /* CRITICAL — overrides HTML height attribute */
  object-fit: cover;
}
```

### Pattern B — Wrapper div around `{% image %}`

```css
.photo-wrap {
  width: 100%;
  aspect-ratio: 3 / 4;
  display: block;
  overflow: hidden;
}
.photo-wrap picture {
  display: block;
  width: 100%;
  height: 100%;
}
.photo-wrap img {
  width: 100%;
  height: 100%;            /* CRITICAL */
  object-fit: cover;
  display: block;
}
```

---

## Hard Rules — Always

1. **Never combine `aspect-ratio` and `width:100%` on an `<img>` from eleventy-img without also setting `height:100%` (or `height:auto`).**
2. **Never** put `aspect-ratio` on a multi-selector rule like `.grid picture, .grid img { aspect-ratio: 3/4 }` — split it. The `<picture>` carries aspect; the `<img>` carries `height:100%`.
3. **Always include `object-fit: cover` (or `contain`)** on the inner `<img>` — without it the image distorts when filling the box.
4. **Always include `overflow: hidden`** on the wrapper if you use `object-fit: cover` and the image might bleed.

---

## Before-You-Commit Checklist

When adding or restyling any image:

- [ ] Inspect the rendered HTML — confirm `<img width="..." height="...">` attributes are present.
- [ ] Confirm CSS sets explicit `height` on the `<img>` (not just `width` + `aspect-ratio`).
- [ ] Run the build (`npm run build`).
- [ ] Take a Playwright screenshot of the affected page at desktop width (1440) AND mobile (390).
- [ ] Verify the image is constrained to its intended box — not stretched to its native pixel height.
- [ ] Save screenshot to `.digido/screenshots/` with descriptive name.

---

## Source of Truth

- About-photo fix: [src/css/style.css:255-264](../../../src/css/style.css)
- Testimonial wall fix: same file, `.screenshots-grid` rules
- Original incident reports:
  - `.digido/session-handoffs/session-handoff-0003.md` (about-photo)
  - Phase 11 testimonial wall fix (this skill's creation)

---

## TL;DR

> When adding images via `{% image %}`: the `<img>` tag has hardcoded `width`/`height` HTML attributes from the source file. CSS `aspect-ratio` alone won't override them. **Always** set `height:100%` (or `auto`) on the inner `<img>`, and put `aspect-ratio` on the `<picture>` or a wrapper div — never on the same rule that styles the `<img>`.
