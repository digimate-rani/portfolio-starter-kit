# Skill: meta-manager

**Trigger:** Use this skill whenever adding a new page, new blog post, new workshop, or any content that will be indexed or shared on social media.

---

## System Overview

Meta data is managed in two layers:

### 1. Site-wide defaults — `src/_data/site.json`
```json
{
  "url": "https://example.com",
  "name": "Client Name",
  "description": "One-line site description used as the SEO/OG fallback - fill in from BRAND-INTAKE.md.",
  "og_image": "/images/brand/og-image.jpg",
  "twitter_handle": "@handle"
}
```

### 2. Page-level overrides — front matter

Every page can override any default via front matter fields:

| Field | Required | Notes |
|-------|----------|-------|
| `title` | YES | Full page title, shown in browser tab + OG |
| `description` | YES | 120-160 chars. Falls back to `site.description` if missing. |
| `og_image` | NO | Override path for social image. Falls back to `site.og_image`. |
| `noindex` | NO | Set `true` to block indexing (e.g. thank-you, popup pages) |

---

## Meta Block in base.njk

The meta block in `src/_includes/layouts/base.njk` renders:
- `<title>` — from `{{ title }}`
- `<meta name="description">` — from `{{ description or site.description }}`
- `<link rel="canonical">` — from `{{ site.url }}{{ page.url }}`
- `og:title`, `og:description`, `og:url`, `og:image`, `og:site_name`
- `og:type` — `"article"` for blog posts (layout == 'post'), `"website"` for all others
- `twitter:card = summary_large_image`, `twitter:title`, `twitter:description`, `twitter:image`

---

## Page-type Checklists

### Static page (services, workshops, blog, contact)
```yaml
---
layout: layouts/base.njk
title: [Page Name] - [Client Name]
description: [120-160 char description. What this page offers, who it's for.]
---
```

### Blog post
```yaml
---
layout: layouts/post.njk
title: [Post Title]
description: [One sentence hook. This appears in Google + social previews.]
date: YYYY-MM-DD
category: [category-slug]
og_image: /images/og/[post-specific-image].png   # optional
---
```

### Workshop page (markdown)
```yaml
---
layout: layouts/workshop.njk
title: [Workshop Name]
description: [Who it's for + what they walk away with. 120-160 chars.]
---
```

### Private / no-index page (popup, thank-you)
```yaml
---
noindex: true
---
```

---

## OG Image

**Default image:** `src/images/og/rani-og.png`
**Required dimensions:** 1200 × 630px

**To add a page-specific OG image:**
1. Place image at `src/images/og/[name].png` (1200×630, alongside `rani-og.png`)
2. Add passthrough in `.eleventy.js` if not already present:
   ```js
   eleventyConfig.addPassthroughCopy("src/images/og");
   ```
3. Reference in front matter: `og_image: /images/og/[name].png`

**Passthrough status:** `src/images/og/` passthrough must exist in `.eleventy.js`. Check before adding images.

---

## Title Format Convention

| Page type | Format |
|-----------|--------|
| Homepage | `[Client Name] - [Tagline]` |
| Static pages | `[Page Name] - [Client Name]` |
| Blog posts | `[Post Title]` (no suffix needed, OG handles branding) |
| Workshops | `[Workshop Name] - [Client Name]` |

---

## Verification Checklist (after adding a page)

- [ ] `title` is set in front matter
- [ ] `description` is set (120-160 chars, no em dashes)
- [ ] Build succeeds: `npm run build`
- [ ] View source: confirm `<meta name="description">` shows page description (not site default)
- [ ] View source: confirm `og:url` shows correct canonical URL
- [ ] View source: confirm `og:type` is correct (`article` for posts, `website` for pages)
- [ ] If private page: `noindex: true` is set and `<meta name="robots" content="noindex, nofollow">` appears in source

---

## When to Run This Skill

- Adding a new static page
- Adding a new blog post
- Adding a new workshop
- Changing a page title or description
- Setting up a new OG image
- Any time a page will be shared on LinkedIn, WhatsApp, or Twitter
