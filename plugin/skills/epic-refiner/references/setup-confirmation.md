# Setup Confirmation Pattern

How to present the pre-creation confirmation message compactly. The goal is one message, all needed metadata captured, no roundtrip ping-pong.

## The confirmation message structure

Before creating an Epic, send one structured message that captures everything in one round-trip. Use this template:

```
Before I create the Epic, please confirm:

**Title:** [proposed title — derived from user's description]
**Project:** [the Epic project from the settings, section 2] [or another if user signalled]
**Quarter:** [Q1/Q2/Q3/Q4] [YYYY]
**Cycle:** [one of the roadmap cycle names from the settings, section 3]
**Driver:** [auto-fill as the user]

**Initial substance I'll draft:**
- Why: [one-line summary of what user told me]
- What (high level): [bullet list of capabilities, 3-5 items]
- Teams involved: [comma-separated list]
- Known exclusions already decided (optional): [what was considered and dropped, with who decided — goes to Decisions, not a section of its own]

**Backlog placement:**
- [Roadmap backlog for the quarter | Refinement backlog | Specific rank | Default]

**Follow-ups to consider after creation:**
- [ ] Suggest a Slack channel name (per the settings, section 4)
- [ ] Suggest invoking miro-discovery-template
- [ ] (Confluence synthesis — skip; too early)

Confirm or correct these, and I'll show you the full draft before anything is created.
```

**First run.** If this is the suite's first run (shared rules, section 1), the setup questions come before this message, as their own step; this confirmation follows after the user's answers.

## When to deviate

**If the user gives a strong, complete brief upfront**, skip the confirmation: ask the open product questions if there are three or more, otherwise go straight to the draft. The confirmation exists to surface gaps the user might not have noticed — if there are no gaps, don't manufacture friction.

**If multiple metadata fields are unclear**, ask just for those. Don't restate the whole template just to ask one question.

**If the user pushes back on a proposed item** (e.g., "don't make Q2 — push to Q3"), update only that field and ask again to confirm.

## What NOT to do

- **Don't ask one question at a time.** That's 5 roundtrips for what should be 1.
- **Don't fish for exclusions.** There is no Out of Scope section. Ask only whether something was already *considered and dropped*, because that has a decider and a date and belongs in Decisions. Never prompt for a list of things the Epic isn't doing — "anything not in the ACs is implicitly out of scope" is the default, and inventing exclusions to fill a field is padding.
- **Don't propose a "Default position" backlog placement** without explicit user request. Default-position Epics get forgotten.

## How this connects to creating the Epic

The data captured in this confirmation is exactly what feeds the two-step creation:
- Title → `summary` in `createJiraIssue`
- Project → `projectKey` in `createJiraIssue`
- Quarter → custom field (if exists) or added to the Status & Roadmap footer of the description
- Cycle → custom field or the Status & Roadmap footer of the description
- Why / ACs / Teams → the Why, Acceptance Criteria and Cross-Team sections applied via `editJiraIssue`; decided exclusions → Decisions
- Backlog placement → manual user step in Jira (skill cannot rank programmatically), flagged in confirmation message

This means the confirmation is the moment to catch every piece of missing data. It is **not** approval to create: a "yes", "ok", "push" or "go" in reply to it confirms the metadata, nothing more. Next, draft and show the full Epic (SKILL.md, "Create a new Epic", step 5) and create only after a yes to that draft.

**Backlog placement left open.** If the reply doesn't choose a placement, ask again inside the create question ("Create as a new Epic in EPIC, in the roadmap backlog for Q1 2027?"). Never create with a placement the user didn't choose.
