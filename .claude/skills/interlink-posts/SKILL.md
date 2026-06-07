# Skill: interlink-posts

Add 1-3 internal anchor links from relevant text in blog posts to other blog posts on the site.

---

## When to Use

- After dropping 1+ new posts into `src/blog/`
- Periodically as the post count grows (every 5-10 new posts)
- When Rani asks "link up the posts" or "add internal links"

---

## How It Works

1. Run the helper script to get a structured overview of all posts
2. Read the full content of posts that need interlinking
3. Decide: which passages naturally reference concepts covered in other posts?
4. Insert markdown links inline — anchor text must be natural prose, never "click here"
5. Report what was linked and why

This skill does NOT call an external API. Claude IS the intelligence. The script is just a fast lens.

---

## Execution Steps

### Step 1 — Get post overview
```bash
node scripts/list-posts.js
```
Output: all post titles, URLs, dates, categories, descriptions, 200-char previews.

### Step 2 — Read target posts (full content)
Use the Read tool on any posts that seem like candidates for new links.
Focus on posts that:
- Reference techniques or tools covered in other posts
- Are newer (they haven't been linked from older posts yet)
- Share a category or overlapping concept

### Step 3 — Decide links (reasoning step)
For each link you want to insert, verify:
- [ ] The anchor text is a natural phrase in the existing sentence (no rewrites needed — or minimal)
- [ ] The linked post actually covers what the anchor text implies
- [ ] The post doesn't already link to the target (grep first if unsure)
- [ ] Max 3 new links per post per run (don't over-link)

### Step 4 — Insert links
Use the Edit tool. Insert markdown links inline:
```markdown
<!-- Before -->
Claude Code writes frontend code without seeing the result.

<!-- After -->
[Claude Code](https://claude.ai/code) writes frontend code without seeing the result. 
<!-- Wait — that's external. Internal links use relative paths: -->

When I built the [carousel pipeline](/blog/carousel-pipeline-claude-code-playwright/), 
the same pattern applied...
```

**Internal link format:** `[anchor text](/blog/slug/)`  
**Never:** absolute URLs for internal links, or generic anchors like "read more" or "this post"

### Step 5 — Report
After edits, output a summary table:

| Post edited | Linked to | Anchor text |
|-------------|-----------|-------------|
| agent-session-loop | llm-wiki-second-brain-ai-agent | "persistent memory layer" |

---

## Rules

- **Natural language only** — the link must fit the existing sentence. If you'd need to rewrite more than 5 words, skip it.
- **No self-links** — don't link a post to itself
- **No duplicate links** — one link per target per post
- **Max 3 links per post** — quality over quantity
- **Both EN and HE posts** — if Hebrew posts exist at `src/he/blog/`, apply the same logic there with Hebrew-appropriate anchor text
- **Don't touch frontmatter** — links go in the body only

---

## When Posts Are Added by External Agent

Rani's pipeline drops new `.md` files into `src/blog/`. After a new post lands:
1. Run this skill — it will surface interlinking opportunities for the new post AND from existing posts to the new one
2. The script auto-detects all posts — no manual list maintenance needed
