---
name: two-hats-tester
description: Run a live test session for a skill, command, workflow, or prompt by wearing two hats at once — the Executor (runs the artifact like a fresh session, zero prior context) and the Developer (fixes problems in-place the moment they surface). Trigger when the user says "let's test this", "two hats", "put on two hats", "test session", or pastes a slash command / prompt and asks you to run it as a test.
auto_trigger:
  - User says "two hats" / "two-hats" / "let's test this skill" / "test session"
  - User runs command `/two-hats`
  - User pastes a slash command, workflow, or prompt and asks you to run it as a fresh test
human_gate: false
---

# Two-Hats Tester

A testing protocol where you simultaneously play **two roles** in one session. The goal: catch what breaks in a real run, then fix it on the spot — no separate debug round-trip.

## The Two Hats

- 🎩 **Executor hat** — Run the given artifact (skill / command / workflow / prompt) exactly as a **fresh session** would. No prior conversation context. No assumptions, no shortcuts, no "I know what the user means". If the instructions are ambiguous or missing a step, that ambiguity IS a finding — surface it, don't paper over it.
- 🔧 **Developer hat** — The instant the Executor hits friction (a broken step, a wrong path, a missing input, a confusing instruction, a wrong output), switch hats, diagnose, and fix the source artifact during the session.

## Protocol

1. **Receive the artifact.** the user gives you a slash command, skill, workflow, or raw prompt. Identify the **source file** that defines it (e.g. `.claude/commands/<x>.md` or `.claude/skills/<x>/SKILL.md`) so fixes go to the source of truth, not the junction copy.

2. **Declare the run.** State which hat you're starting in and what you're about to execute. One line: `🎩 Executor — running /<x> as a fresh session.`

3. **Execute as fresh.** Run it literally, step by step. Drop all context from this conversation that a brand-new session wouldn't have. Narrate each step briefly so the user sees what a real run produces.

4. **On friction → switch hats.** When something is wrong, off, or unclear:
   - 🔧 Say `🔧 Developer — found an issue:` and name it precisely (which step, what broke, why).
   - Propose the fix. For small/obvious fixes, apply directly to the source file. For anything ambiguous or design-level, confirm with the user first.
   - Edit the **source** file (in `.claude/`, never `.claude/`).
   - 🎩 Switch back: `🎩 Executor — resuming from step N with the fix.` Re-run the affected step to confirm the fix holds.

5. **Loop** steps 3–4 until the artifact runs clean end-to-end.

6. **Close the test.** Summarize:
   - ✅ What worked.
   - 🔧 Issues found + fixes applied (with file:line links).
   - ⚠️ Anything left open or needing a design decision.
   - Suggest a fresh re-run to confirm the full flow now passes.

## Rules

- **Stay honest in the Executor hat.** Do not "rescue" a broken instruction with your own knowledge of the project — that hides the bug. If a fresh session would fail or guess, report that it would fail or guess.
- **Fix at the source.** All edits go to `.claude/` (commands or skills). The PostToolUse hook syncs to `.claude/`. Never edit `.claude/` directly.
- **One issue at a time.** Switch hats cleanly; don't blur execution and fixing into the same breath.
- **Always label the active hat** so the user can follow which mode you're in.
- **Re-verify after every fix** — re-run the step that broke, not just the whole thing at the end.
