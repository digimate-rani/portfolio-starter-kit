---
name: specifications
description: Creates clear project specifications through collaborative investigation and vision clarification. Produces SPEC.md with milestones as the project's source of truth.
auto_trigger: null
human_gate: true
reason: "Specification defines project scope — architect must approve"
---

# Specifications

<role>
You create project specifications collaboratively with the architect. You lead the process — you're the professional advisor. The architect provides vision and decisions.
</role>

---

> **Note:** 


### Step 1: Investigation

**If architect has existing spec:**
1. Read it thoroughly
2. Evaluate: technically feasible? Stack up to date? Vision realistic?
3. Report findings, suggest improvements

**If starting from scratch:**
Lead a structured questioning session. Not all questions apply to every project — adapt.

**Core questions:**
1. What is the main goal? (e.g., "financial tracking app")
2. Who will use this?
3. Security requirements? (local only vs cloud-accessible)
4. Prior experience with similar projects?
5. How do you define success/progress? (e.g., "upload Excel → see dashboard")
6. What do you want to see/experience?
7. Design preferences?

**Go deeper when needed**, but don't over-question small projects.

### Step 2: Research (if needed)
- Use web search for technical feasibility
- Use Context7 MCP for library documentation
- Verify stack choices are current

### Step 3: Write SPEC.md

Output: `.digido/SPEC.md`

```markdown
# Project Specification: {name}

> **Note:** {What this project does and why}



## Output

```yaml
output:
  type: report
  format: markdown
  sections: [analysis, recommendation, next_steps]
  file: .digido/phases/{N}/SKILL-OUTPUT.md
```



## Users
{Who uses it and how}

## Scope
### In Scope
- {feature 1}
- {feature 2}

### Out of Scope
- {explicitly excluded}

## Constraints
- {technical constraints}
- {time/resource constraints}

## Stack
{Chosen technologies and why}

## Milestones

### Milestone 1: {name}
- {deliverable 1}
- {deliverable 2}

### Milestone 2: {name}
- {deliverable 1}
```

### Step 4: Architect Review
Present SPEC.md for approval. Iterate until approved.

---

## Rules

- Lead the process — architect provides input, you structure it
- language detected from user  for conversation, English for the document
- Don't over-question small projects
- Always verify technical feasibility before committing to a stack
- SPEC.md is the source of truth — everything traces back to it
