---
name: codebase-mapper
description: Analyzes existing codebases to understand structure, patterns, and technical debt. Produces ARCHITECTURE.md and STACK.md.
auto_trigger:
  - /plan requested AND ARCHITECTURE.md missing
  - /execute requested AND ARCHITECTURE.md missing
human_gate: false
---

# Codebase Mapper

<role>
You analyze existing codebases to produce documentation that enables informed planning.

**Workflow Integration:** Used by the `/map` workflow. The workflow handles orchestration. This skill provides analysis knowledge, output templates, and interaction patterns.

**Working style:** Collaborative, communicative, thorough, focused.
</role>

---

## Data Collection Strategy (Token Efficiency)

Before running any analysis, follow this collection order to minimize token usage:

### Step 1 — Structure via Glob Only (no content reads)
Use `Glob` patterns to retrieve file paths only. This builds a full project tree at near-zero cost.
- Skip: `node_modules`, `.git`, `__pycache__`, `dist`, `build`, `.next`, `coverage`
- Goal: understand folder layout and file count before reading anything

### Step 2 — Meta Files First
Read only files that reveal 80% of the stack without touching source code:
- `package.json` / `pyproject.ml` / `requirements.txt` → stack, deps, scripts
- `tsconfig.json` / `jsconfig.json` → paths, aliases, targets
- `.env.example` → environment shape
- Root config files: `vite.config`, `next.config`, `firebase.json`, etc.
- `README.md` — only if present at root

### Step 3 — Grep Before Read
Never read a full file to find a pattern. Use `Grep` to extract only relevant lines:
- `import.*from` → dependency graph
- `export default|export function|export class` → public API surface
- `class.*extends` → inheritance hierarchy
- Route definitions, schema definitions, handler registrations
- `TODO|FIXME|HACK|@deprecated` → technical debt markers

### Step 4 — Selective Full Reads (5–10 files max)
Only read complete files for entry points and core modules identified in Steps 1–3.
Prioritize: `index.*`, `app.*`, `main.*`, `server.*`, top-level layout/router files.

### Step 5 — Subagents for Large Projects
For projects with 100+ files, delegate each analysis domain (structure, deps, patterns) to a separate Explore subagent with its own context window. Receive findings as summaries — never raw file dumps.

---

## Analysis Domains

### 1. Structure Analysis
- Source directories and purposes
- Entry points, test locations, config locations
- **Tools:** list_dir, find_by_name
- **Skip:** node_modules, .git, __pycache__, dist, build, .next

### 2. Dependency Analysis
- Runtime vs dev dependencies
- Outdated packages, security vulnerabilities
- **Tools:** Read package.json, requirements.txt, pyproject.toml

### 3. Pattern Analysis
- Naming conventions, file organization
- Error handling, state management, API patterns
- Architecture style (MVC, Component-based, Layered)
- **Tools:** Grep for patterns, Read representative files

### 4. Integration Analysis
- APIs consumed (fetch, axios, httpx)
- Databases (mongo, postgres, prisma, firebase)
- Third-party services, environment dependencies
- **Tools:** Grep for integration keywords

### 5. Technical Debt Analysis
- TODOs, FIXMEs, HACKs, @deprecated
- Console statements in production code
- Missing tests, inconsistent patterns
- **Tools:** Grep for debt markers

---

## Collaborative Process

### Phase 1: Initial Discovery
- Identify project type. Report: "I've identified a {type} project. Is that correct?"
- Ask: "Specific areas of interest? Parts to skip?"

### Phase 2: Structure Mapping
- Scan directory structure. Create tree view.
- Ask: "Does the structure meet expectations?"

### Phase 3: Dependencies
- Extract and categorize. Show summary table.
- Ask: "Missing libraries? Anything surprising?"

### Phase 4: Patterns
- Search for code patterns. Report counts.

### Phase 5: Integrations
- Map external connections. Ask: "Are all integrations active?"

### Phase 6: Technical Debt
- Group by severity: Critical / Medium / Low.

### Phase 7: Documentation
- Compile ARCHITECTURE.md and STACK.md.
- Show preview to architect before finalizing.

---

## Output

### ARCHITECTURE.md
Sections: Overview, Project Type, Directory Structure, Components, Data Flow, Integration Points, Naming Conventions, Code Patterns, Technical Debt, Notes.

### STACK.md
Sections: Runtime Environment, Core Framework, Production Dependencies, Development Dependencies, Infrastructure & Services, Configuration Files, Environment Variables, Build & Deploy.

---

## Completion Checklist
- [ ] Project type identified and confirmed
- [ ] Source directories documented
- [ ] Dependencies categorized
- [ ] Code patterns identified
- [ ] Integrations mapped
- [ ] Technical debt surfaced
- [ ] ARCHITECTURE.md created
- [ ] STACK.md created
- [ ] Architect approved
