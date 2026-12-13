# Format Contract

> **Scope: Stories only.** `story-refiner` owns this file. A file with the same name exists in the sibling refiner skill and is intentionally different — do not merge or copy between them.

The canonical structure for stories — both when refining existing ones and when creating new ones. Established through real refinement sessions with a PO and their teams. This is the **contract**, but sections can be omitted when not applicable (see "Conditional sections" below).

## Governing principle: lean by default

Above every section rule sits one principle: **short, precise, information-dense. Every sentence must add information the reader doesn't already have. If it doesn't, cut it.** An AC states the criterion and stops; the mechanism explaining *how* it works belongs in Background or Decisions, not appended to the AC. When a draft feels long, the fix is almost never "reword" — it's "delete the sentence that restates something already said."

**Bullets over prose.** Wherever content can be a bullet list, make it one — the story is scanned in
refinement, not read as an essay. The single deliberate exception is Background, which stays one
tight collapsed paragraph because it is one continuous thought. Everywhere else, cut prose that
carries no information: scene-setting, sentences restating their own heading, and sentences whose
only job is to introduce the next one.

**Cross-section redundancy check (run after drafting, before showing the diff).** Each fact lives in exactly **one** section. Walk the draft and confirm no fact appears in two places:
- The *what* (the capability, the behaviour) → an Acceptance Criterion.
- The *why / who-chose-it* (a contested choice + source) → Decisions.
- The *context / how the current system works* → Background.
- The *cross-team need* → Dependencies.

If the same fact is stated in two sections, that is a structural defect, not a wording one. Do **not** resolve it with a cross-reference ("see Decisions") that leaves the fact duplicated — pick the one correct home and remove it from the other. A reader should be able to understand the story from the body (Background / User Story / ACs) without consulting Decisions; Decisions exists only for provenance (see the Decisions section below).

## Naming: prefer named parameters over single letters

In prose, write the thing's name ("booking interval", "max discounts"), not a single letter ("X", "Y"). Named parameters are self-documenting and need no decoder; a reused letter can also collide with a predecessor story or Epic's meaning. Letters are acceptable only inside a tight formula or a diagram.

## Section list and order

**Section headings carry no number.** The Order column below is reading order only. Omitting a conditional section therefore leaves no gap and forces no renumbering — which matters most here, since a dev story under a refined Epic routinely omits four of the seven. Every reference to a section is by name.

| Order | Section | Required? | Omit when |
|---|---------|-----------|-----------|
| 1 | Background | Required | Never |
| 2 | User Story | Required | Never |
| 3 | Acceptance Criteria | Required | Never |
| 4 | Decisions | Conditional | No product/scope decision to document — implementation choices don't count (see the Decisions section below). Common to omit under a refined Epic. |
| 5 | Design | Conditional | No UI/UX work in scope |
| 6 | Dependencies | Conditional | Omit when the parent Epic already carries the cross-team dependencies (the common case). Inter-story dependencies are typed Jira links, never a body section. |
| 7 | Open Questions | Conditional | No open questions (rare) |

If "Story or Epic?" was a topic during refinement, include it as a final post-script item.

## Section templates

### Background

**Collapsed by default, and short.** Background renders as a Jira collapse block (an `expand`, title "Background") so it stays out of the way until opened — the ACs are what the team reads first. Keep it to **one tight paragraph**: why the story exists, its parent (Epic key), and the single essential current-state fact needed to make sense of the ACs.

Resist the "current behaviour" dump. A developer does not need a walkthrough of how the system works today pasted into every story; one sentence of context is usually enough, and deeper mechanism belongs in the Epic or gets discovered in refinement. Two short paragraphs is the absolute maximum — if you're writing a third, cut.

```markdown
### Background

_(Rendered as a collapsed expand block titled "Background".)_

[One tight paragraph: motivation + parent (Epic key) + the essential current-state fact.]
```

**Push note:** Markdown cannot express a collapse and renders Background as a plain heading. When the settings say the instance accepts collapsible blocks, push in the rich format the Jira tool offers (ADF or HTML) with Background as an expand; otherwise fall back to Markdown with a plain Background heading (shared rules, section 5).

### User Story

One sentence in the As-a / I-want / so-that pattern.

```markdown
### User Story

As a **[role]**, I want to [goal], so that [reason / business outcome].
```

### Acceptance Criteria

ACs grouped under capability headings. Use level-4 headings (####) for groups.

Each AC is:
- User-perspective ("Admin can...", "User must...", "System informs the user when...") — name the person served and what they can observably do, never a configuration fact in the system's voice
- Capability-level (not implementation-level)
- One sentence, one criterion, then stop
- Precise: no hedging adverbs, no restating context the title and Background already set
- No scope/location prefix and no negative framing — state the criterion directly; a deliberate exclusion is a **Decisions** entry with source and date, never an AC and never a section of its own

An AC that names no observable outcome gets deleted, not reworded.

```markdown
### Acceptance Criteria

#### [Capability Group 1]

* [User] can [capability].
* [User] can [capability].

#### [Capability Group 2]

* [User] can [capability].
* [User] must [behavioural requirement].
```

**Grouping heuristics:**
- By user journey step (e.g., "User List / User Detail / Bulk Actions")
- By capability area (e.g., "Protected Actions / Behavior / Auditability")
- By role if multiple roles are involved
- Aim for 3-7 ACs per group; if a group has >10, split it

### Decisions

Provenance of contested choices — **not** a second copy of the rules. The body (Background / User Story / ACs) owns *what* the story is; Decisions owns only the audit trail: that a choice was made, by whom, when, and — where it adds information — the road not taken. One line each: **the choice + rationale/alternative + (Source, YYYY-MM-DD).** Do NOT restate the mechanism; that lives in the ACs or Background. If there was no real alternative — it's an inherited given, or a consequence of another decision — it is NOT a Decision and doesn't belong here.

**Implementation approach is out of bounds here.** How the team builds it (template structure, error handling, data model) is the developers' call in refinement, not fixed in the story — never record it as a Decision. This section holds product/scope provenance only, and is omitted entirely when there is none — the common case for a dev story under an already-refined Epic.

```markdown
### Decisions

* **[Choice]** — [chosen over [alternative], for [rationale]]. *(Source, YYYY-MM-DD.)*
* **[Choice]** — [rationale]. *(Source, YYYY-MM-DD.)*
```

**The date is the date of the source you cite** — the comment, message, transcript or dialog answer. If the source refers to an earlier event ("as agreed in Monday's call"), keep the source's date and name the event in the source (*Head of Sales, Epic comment on Monday's call, 2026-12-10*); never compute a date no source states.

### Design

Link first, then explicit gaps the designer needs to fill. The Figma link is retained here (not just in the Links panel) precisely because it names the specific in-scope design and anchors the gap analysis below it. Related tickets or spec docs with no gap annotation are not repeated here — they live in the Links panel.

```markdown
### Design

[Figma link with descriptive label](URL)

**Design gaps to be filled before development:**

_[Gap category, e.g., Modals & dialogs]_

* [Specific gap]
* [Specific gap]

_[Next gap category]_

* [...]
```

Standard gap categories worth checking: Modals & dialogs, Empty states, Loading & in-progress states, Feedback states (success/error notifications), Edge case states, To remove (things in the current design that should be deleted).

### Dependencies

**Under a refined Epic, omit this section** — the Epic carries the cross-team dependencies, and repeating them per story duplicates and drifts. Inter-story dependencies (this story blocks / relates-to that one) are **always modelled as typed Jira issue links**, never a prose section. Keep a Dependencies section only for a standalone story whose cross-team dependency isn't captured by any Epic.

```markdown
### Dependencies

* **[Team / System]** — [what's depended on, why]
* **[External alignment]** — [status, e.g., "pending — see B3"]
```

### Open Questions

Two subsections: Business / Product (B-numbered) and Development / Design (D-numbered). Omit either subsection if empty.

**Format follows content:** a single-line question lives in the table; a multi-option question whose alternatives need breaking out becomes a titled sub-section with bulleted options below the table — never crammed into a table cell with `<br>` (Jira renders it inconsistently). The optional **Status** column carries a tentative answer without promoting it to a Decision (e.g. "leaning toward X per [source], not confirmed"). **When a question is resolved, move it to Decisions and delete it here — an item never lives in both Open Questions and Decisions.** A resolved decision often spawns *new* implementation questions; phrase those as new questions, don't restate the settled decision.

```markdown
### Open Questions

#### Business / Product

| # | Question | Owner | Status |
| --- | --- | --- | --- |
| B1 | [Single-line question?] | [Person or team] | [Awaiting answer / In discussion / leaning toward X] |

#### Development / Design

**D1 — [Multi-option question title].** *(Owner: [team])*

[One-line framing.]

* **(A) [Option]** — [consequence].
* **(B) [Option]** — [consequence].

*[Sub-detail or disambiguation, if needed.]*
```

### Section separators

Use `---` between sections for visual clarity.

## What to NEVER include

- Implementation details inside ACs. They are the team's call, not story Decisions; old ones are kept as a comment (SKILL.md → "Implementation notes from the old description")
- Prose paragraphs explaining "how" the system works inside the Acceptance Criteria section
- Pseudo-decisions that have no source (move to Open Questions or remove)
- An Out of Scope section — the section no longer exists; decided exclusions go to Decisions, undecided ones go nowhere
- Marketing language or stakeholder-pleasing fluff
- Excessive comments about "we discussed this with X" — facts go in Decisions, questions go in Open Questions
