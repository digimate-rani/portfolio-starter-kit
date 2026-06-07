# Design Brief — [Client Name]

**For Design Reference**
Version: [date]

---

## 1. Who Is This For

**[Client Name]** — [role/title, from BRAND-INTAKE.md section 1]
- [What they do, who they work with — section 1 positioning]
- [Background / credibility notes worth surfacing in copy]

**Audience:** [from BRAND-INTAKE.md section 2 — who lands here, what they need to know]

**Tone:** [from BRAND-INTAKE.md section 4 — the three adjectives, plus what to avoid]

---

## 2. Brand Identity

### Color Palette

> Fill this table from BRAND-INTAKE.md section 3, then copy the hex values into
> `_data/site.json` → `colors` and `style.css` → `:root`. Keep the token *names* —
> only the hex values change.

| Token | Hex | Usage |
|-------|-----|-------|
| `--black` | `#______` | Primary text, buttons, borders (heavy) |
| `--dark` | `#______` | Secondary text, card headings |
| `--mid` | `#______` | Body copy, nav links, supporting text |
| `--light` | `#______` | Captions, labels, section tags |
| `--border` | `#______` | Dividers, card borders, separators |
| `--bg` | `#______` | Page background |
| `--surface` | `#______` | Card / alternate-section background |

Accent colors: [none — monochrome / OR list the brand accent(s) here]

### Typography

**Typeface:** [from BRAND-INTAKE.md section 3 — default: Inter via Google Fonts]
Fallback: `-apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif`

| Role | Size | Weight | Notes |
|------|------|--------|-------|
| Body base | [e.g. 17px] | 400 | Line-height ~1.7-1.8 |
| Hero H1 | [size range] | 700 | |
| Section H2 | [size range] | 700 | |
| Nav links | [size] | 400 | |
| Buttons | [size] | 500-600 | |

### Punctuation Rule

[Confirm any house style — e.g. "no em dashes, use plain hyphens" — and note it here so
copywriting stays consistent across pages and sessions.]

---

## 3. Layout System

**Max content width:** [fill in — `.container` `max-width` in `style.css`, default 980px]
**Horizontal padding:** [desktop / mobile values]
**Section rhythm:** [e.g. "all sections share `border-bottom: 1px solid var(--border)`"]

### Grid Patterns in Use

| Section | Grid | Gap |
|---------|------|-----|
| [Section name] | [columns] | [gap] |

(Add a row per repeating layout pattern as pages get built — this table grows with the project.)

---

## 4. Design Philosophy

[Pull from BRAND-INTAKE.md sections 3-4 and 7. Starting defaults inherited from the
starter kit's design language — keep what fits, replace what doesn't:]

- Minimal — white space, editorial typography, restrained decoration
- [Animations: per Hard Constraints — default "none, static HTML only"]
- Borders/spacing carry visual hierarchy over color or shadow
- [Buttons: monochrome / colored — confirm]
- [Corners: square / rounded — confirm radius value]

---

## 5. Site Structure

### Pages

| Page | URL | Purpose |
|------|-----|---------|
| Home | `/` | [one-line purpose] |
| Services | `/services/` | [one-line purpose] |
| Workshops | `/workshops/` | [one-line purpose] |
| Blog | `/blog/` | [one-line purpose] |
| Contact | `/contact/` | [one-line purpose] |

(Delete rows for pages not in the BRAND-INTAKE.md "Pages Needed" checklist.)
