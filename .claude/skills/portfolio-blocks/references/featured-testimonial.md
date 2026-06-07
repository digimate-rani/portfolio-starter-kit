# Featured Testimonial Block

**Last updated:** 2026-05-09
**First used:** Homepage (Shaviv Israeli) - `src/index.njk` inside the `#testimonials` section.

## What it is

A 2-column highlight block for showcasing a single VIP testimonial with a supporting screenshot.

- **Left column:** small badge label (`.sec-tag`), headline title, short description paragraph, then a highlighted quote frame with the actual testimonial quote (Hebrew + English translation).
- **Right column:** the testimonial image (typically a WhatsApp screenshot).
- **Mobile (≤768px):** stacks vertically, image on top, text below.

Use it when one testimonial deserves more weight than the standard quote-card grid - e.g. a flagship client, a CEO, a VIP 1:1 program graduate.

## Markup (Nunjucks)

```njk
<div class="feat-testimonial">
  <div class="feat-testimonial-grid">
    <div class="feat-testimonial-body">
      <p class="sec-tag">{{ BADGE_LABEL }}</p>
      <h3 class="feat-testimonial-title">{{ TITLE }}</h3>
      <p class="feat-testimonial-desc">{{ DESCRIPTION }}</p>
      <blockquote class="feat-testimonial-quote">
        "{{ QUOTE }}"
      </blockquote>
    </div>
    <div class="feat-testimonial-media">
      {% image "{{ IMAGE_PATH }}", "{{ IMAGE_ALT }}" %}
    </div>
  </div>
</div>
```

## Required data

| Field | Type | Notes |
|-------|------|-------|
| `BADGE_LABEL` | string | Short uppercase label, e.g. `"CEO & Finance Business Owner"`. Renders via `.sec-tag` styling. |
| `TITLE` | string | Title Case headline, e.g. `"Shaviv Israeli - CEO"`. Plain hyphen (no em dash). |
| `DESCRIPTION` | string | One sentence framing what's about to be quoted and why it matters. |
| `HEBREW_QUOTE` | string | Original Hebrew quote text. Wrapped in `lang="he" dir="rtl"`. Optional - if quote is English-only, drop the `[lang/dir]` attrs and the `-en` span. |
| `ENGLISH_TRANSLATION` | string | English translation, displayed smaller and italic below the Hebrew. |
| `IMAGE_PATH` | string | Relative to `src/`, e.g. `images/testimonials/shaviv-israeli.jpg`. |
| `IMAGE_ALT` | string | Format: `"<Person Name> testimonial - <Client Name>"`. |

## CSS

Already wired in `src/css/style.css` under the comment `/* Featured testimonial block (reusable - see .claude/skills/portfolio-blocks) */` (search for `.feat-testimonial-grid`).

Selectors used:
- `.feat-testimonial` - outer wrapper, bottom margin
- `.feat-testimonial-grid` - 2-col grid (1fr 1fr, 56px gap, center-aligned)
- `.feat-testimonial-body` - text column, vertical flex with 18px gap
- `.feat-testimonial-title` - headline, clamp font-size
- `.feat-testimonial-desc` - description paragraph
- `.feat-testimonial-quote` - highlighted quote frame; `[dir="rtl"]` variant flips the accent border to the right
- `.feat-testimonial-quote-en` - English translation strip (smaller, italic, top-bordered)
- `.feat-testimonial-media picture` / `img` - image wrapper rules; image renders at natural aspect ratio (no cropping)

Mobile rules (at `max-width: 768px`):
```css
.feat-testimonial-grid { grid-template-columns: 1fr; gap: 28px; }
.feat-testimonial-media { order: -1; max-width: 480px; margin: 0 auto; }
```

## Where to drop it

Most natural homes:
- Inside an existing `.testimonials` section, above the `.quotes-grid` (current homepage usage).
- As a standalone section on a workshop, service, or case-study page - wrap it in `<section class="testimonials"><div class="container">...block...</div></section>` so it picks up the right padding and border.

## Verification checklist

- [ ] Build runs clean (`npm run build`).
- [ ] Image renders at natural ratio (no cropped/giant column - see eleventy-image-handling skill).
- [ ] Hebrew text reads right-to-left, English translation reads left-to-right.
- [ ] Mobile stack: image on top, text below.
- [ ] Screenshot saved at desktop (1440) and mobile (390).
