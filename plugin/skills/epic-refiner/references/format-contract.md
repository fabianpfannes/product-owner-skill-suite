# Epic Format Contract

> **Scope: Epics only.** `epic-refiner` owns this file. A file with the same name exists in the sibling refiner skill and is intentionally different — do not merge or copy between them.

The canonical section structure for Epics. Every section maps to a section in the `epic-synthesizer` synthesis page — see `synthesizer-mapping.md`.

## Governing principle: lean by default

Above every section rule sits one principle: **short, precise, information-dense. Every sentence must add information the reader doesn't already have. If it doesn't, cut it.** This is the parent of most rules below — the Scope/AC merge, the "AC states the criterion and stops" rule, the provenance-only Decisions, and the redundancy check are all applications of it. When a draft feels long, the fix is almost never "reword" — it's "delete the sentence that restates something already said."

**Cross-section redundancy check (run after drafting, before showing the diff).** Each fact lives in exactly **one** section. Walk the draft and confirm no fact appears in two places:
- The *what* (the capability, the rule) → an Acceptance Criterion.
- The *why / who-chose-it* (a contested choice + source) → Decisions.
- The *who-builds-it* (concrete work per team) → Cross-Team.
- The *illustration* (worked combinations) → Examples.

If the same fact is stated in two sections, that is a structural defect, not a wording one. Do **not** resolve it with a cross-reference ("see Decisions") that leaves the fact duplicated — pick the one correct home and remove it from the other. A reader should be able to understand the whole feature from the body (Why / Acceptance Criteria / Cross-Team / Examples) without ever consulting Decisions; Decisions exists only for provenance (see the Decisions guidance below).

**Bullets over prose.** Wherever content can be a bullet list, make it one — the Epic is scanned in a
refinement session, not read as an essay. Cross-Team in particular is a bullet list per team, one
bullet per distinct piece of work; a single line strung together with semicolons is unreadable at
review speed even when every clause in it is correct. Prose survives only where a bullet would
fragment one continuous thought (the Why paragraph, an Examples interaction contrast). Alongside
this: cut prose that carries no information — scene-setting, restating the section heading, and
sentences whose only job is to introduce the next sentence.

**Distil from a dense source; don't transcribe it.** When drafting from an exhaustive input — a technical-discovery comment, tech spec, or long thread — import only the scope/decision delta. Rationale/mechanism asides, verification narration, resolved questions, child-story-level implementation detail (fallbacks, dedup, allow-lists), and non-scope-changing operational advice stay in the source, which remains reachable as a comment/link. Per imported sentence, ask: does it change what the team will build, own, or decide? If not, cut it — the source is trusted for the rest.

## Section list and order

**Section headings carry no number.** The Order column below is reading order only. Omitting a conditional section therefore leaves no gap and forces no renumbering, and every reference to a section — here, in the other skills, and in prose — is by name. Numbered headings were the only part of the format that could drift between Epics, and they carried no information the heading itself doesn't.

| Order | Section | Required? | Omit when |
|---|---------|-----------|-----------|
| 1 | Why · Customer & Business Value | Required | Never |
| 2 | Acceptance Criteria | Required | Never |
| 3 | Cross-Team | Required, never empty (may be ⚠️ TBD) | Never — including single-team Epics |
| 4 | Examples · Configuration Combinations | Conditional | The Epic has no combinatorial configuration to enumerate (the common case — most Epics omit this) |
| 5 | Assets & Discovery Artifacts | Conditional | No Miro board or Slack channel (even "to be created") and no load-bearing status assertion — related docs/tickets live in the Links panel, not here |
| 6 | Decisions | Conditional | No contested choices have been made yet |
| 7 | Open Questions | Conditional | No open questions (rare on day 1; common later) |
| 8 | Status & Roadmap | Required | Never (one-line metadata) |

**The ACs carry the scope; there is no Scope section and no Out of Scope section.** Epic-level ACs *are* the scope stated testably, so a separate "In scope" list only restates them as noun-phrases. Anything genuinely in scope is an AC. Anything deliberately *excluded* is not a section either — a considered exclusion is a decision someone made, so it lives in **Decisions** with its provenance ("X not pursued in this Epic — floated during discovery framing, dropped. *(Source, YYYY-MM-DD.)*"). An exclusion nobody actually decided on isn't documentation, it's defensive padding, and it doesn't get written down at all: anything not in the ACs is implicitly out of scope.

## Template

```markdown
### Why · Customer & Business Value

[Two to four sentences. Customer problem first, business outcome second. No scene-setting and no restating the Epic title. If unknown on day 1: ⚠️ TBD — to be filled during Discovery. Don't recap the predecessor Epic's mechanics here — a follow-on Epic names its predecessor in one clause and moves on.]

**Customer outcome:** [One sentence. Don't restate the paragraph above.]

**Business outcome:** [One sentence stating the business / commercial benefit.]

---

### Acceptance Criteria

[Bullet list with "AC)" prefix. Epic-level criteria that define when the Epic is done; detailed story-level ACs live in child Stories.

**Write every AC from the perspective of the person it serves** — a customer, an admin, an operator — never from the system's. "A customer can pay at checkout with their bank account" beats "Bank transfer is registered as an acceptable form of checkout payment": same fact, but the first names who benefits and what they can observably do, and the second is a configuration note wearing an AC's clothes. Passive and system-voice phrasing ("X is shown", "Y is supported") is the usual symptom.

**Be precise and cut anything that doesn't add value.** One criterion per AC, stated and then stopped: the mechanism explaining *how* it works belongs in Cross-Team, the rationale for a contested choice belongs in Decisions. No scope or location prefixes, no negative framing, no hedging adverbs. If an AC names no observable outcome, delete it — don't reword it. If unknown on day 1, use ⚠️ TBD blocks.]

- AC) [Who can do what, stated testably from their perspective, no trailing mechanism.]
- AC) [Next criterion.]

---

### Cross-Team

[Which teams are involved and what each actually builds.

**Describe the work, not the ticket** — name the concrete artifact each team touches (the message, query, editor field, check, hint), NOT issue keys and NOT a compressed label a reader can't act on. "Extend the BookingPaid consumer to…" is good; "Admin tool + loyalty service" is uselessly terse; "see BE-2213" is a ticket reference, not a description.

**Never omitted and never empty, including single-team Epics.** An Epic whose work sits entirely inside one team still gets this section — it just has one team heading. What makes the section boilerplate is naming a team without naming work (a **🔵 Backend** heading and nothing under it), not having only one team to name. If the whole Epic is Backend work, list the steps Backend has to take. An Epic that drops the section on single-team grounds leaks the information sideways into a Decision that names no repo, so no reader can tell which service persists the data.

**One bullet per distinct piece of work, nested under a bold team heading.** Never collapse a team's contribution into a single line of semicolon-joined clauses — it is unreadable at review speed, which is the only speed this section is ever read at. Three pieces of work means three bullets.

**Name the service.** Where a service is involved, use its real repo name (`payments/checkout-service`, not "payment-service" picked up from a ticket summary). If the settings name a service registry (section 2), take the repo name and team from there and carry anything material it records (high blast radius, known drift) into Open Questions. Without a registry, use the name the sources use and don't guess ownership.

For a **follow-on Epic**, anchor each bullet to the predecessor's behaviour and state the delta: "today X does Y for a single renewal; extend it to a repeating series." ⚠️ TBD if genuinely unknown, but a Driver with no idea which teams are involved is probably premature on Epic creation.]

**🔵 Backend**

- [One concrete piece of work, naming the artifact.]
- [Next piece of work.]

**🟡 Platform**

- [`service/name` — concrete work; for follow-on Epics, current → delta.]

**🟠 Web**

- [Concrete work.]

**🩷 Design**

- [Concrete work.]

Team names come from the settings (section 2), the emoji from the team's number (shared rules, section 8, Team colours). Backend, Platform, Web and Design above are only examples.

**Organise the section by the team model** (shared rules, section 8). The template above shows teams cut by layer. With feature teams, the owning team comes first and carries the build steps, which may span frontend, backend and data; another team appears only with what the owning team needs from it:

```markdown
**[emoji] [Owning team]**

- [Concrete piece of work, end to end.]
- [Next piece of work.]

**[emoji] [Other team]**

- Needs: [the one thing the owning team depends on, e.g. an endpoint that returns a customer's email address].
```

---

### Examples · Configuration Combinations — *conditional; include only when the Epic defines combinatorial configuration*

[When the Epic introduces options that combine (e.g., on-creation AND/OR on-renewal, capped vs. indefinite), enumerate the valid combinations as a table so nobody has to derive them. Fix incidental values (amounts, intervals) so the structure is what varies. Follow with any subtle interaction (e.g., how expiry behaves per case) — that contrast is usually where the real value is, and it's what dev/QA most need. Close with explicitly invalid combinations. This section *illustrates* scope; it does not restate ACs — if an example is just an AC reworded, cut it.]

| # | [Dimension A] | [Dimension B] | [Dimension C] | Result |
| --- | --- | --- | --- | --- |
| 1 | ✅ | — | — | [outcome] |

**[Interaction contrast]** — [the subtle rule shown on one concrete timeline].

**Not valid:** [combinations the system rejects, with a one-line why].

---

### Assets & Discovery Artifacts

[Related tickets, docs, and pages belong in Jira's **Links panel** (issue links / web links / smart links), NOT re-listed as Markdown in the description. Jira's links are deduplicated and status-aware; a second copy in the description is a duplicate that rots independently — the "one home per fact" rule applied to links. Predecessor Epic, requirements/Confluence doc, Figma, copy docs, source Ideas: all of these are links, so they leave this section entirely. If a referenced artifact isn't linked yet, attach it in the Links panel rather than pasting the URL here: the diff lists it under **Links to add** and the push adds it after the same yes (shared rules, section 5). A URL is never dropped without landing in the panel.

This section is therefore reserved for exactly two things:
1. **Artifacts Jira's Links panel can't represent yet** — the Miro discovery board and the Slack channel, named even when "to be created".
2. **A status assertion about a linked artifact**, where that status is itself information the Epic depends on (e.g. "business case is an empty stub / `bc_required`", "Figma still in wireframe stage"). Keep the assertion — it's a fact, not a link — but not the URL.

Open with the one-line panel pointer, then the Miro/Slack bullets, then any load-bearing status assertion. If there's nothing to assert, it's just the pointer plus Miro/Slack. Use "to be created" for artifacts that don't exist yet rather than inventing placeholder links.]

Related tickets, copy docs, and pages are attached as issue/web links on this Epic — see the Links panel.

- **Miro Discovery Board:** [link or "to be created"]
- **Slack channel:** `#<name per settings, section 4>` [or "to be created"]
- **[Load-bearing status assertion, only if one exists]:** [e.g. "Business case — ⚠️ empty stub; `bc_required`"]

---

### Decisions

[Provenance of contested choices — NOT a second copy of the rules. The body (Why / Acceptance Criteria / Cross-Team / Examples) owns *what* the feature is; Decisions owns only the audit trail: that a choice was made, by whom, when, and — where it adds information — the road not taken. One line each: **the choice + rationale/alternative + (Source, YYYY-MM-DD).** Do NOT restate the mechanism; that lives in the ACs. If there was no real alternative — it's an inherited architectural given or a consequence of another decision — it is NOT a Decision and does not belong here at all. A reader should be able to understand the feature without this section; it answers "why is it this way and who said so," not "what is it." The date is the date of the source you cite (comment, message, transcript, dialog answer); if that source refers to an earlier event ("as agreed in Monday's call"), keep the source's date and name the event, never compute a date no source states.]

- **[Choice]** — [chosen over [alternative], for [rationale]]. *(Source, YYYY-MM-DD.)*

---

### Open Questions

[B/D split, same as story-refiner. Business / Product (owner: PO, Product, Ops) and Development / Design (owner: engineering, design). **Format follows content:** a single-line question lives in the table; a multi-option question that needs its alternatives broken out becomes a titled sub-section with bulleted options below the table — never crammed into a table cell with `<br>` (Jira renders it inconsistently). The optional **Status** column carries a tentative answer without promoting it to a Decision (e.g. "leaning toward X per [source], not confirmed"). **When a question is resolved, move it to Decisions and delete it here — an item never lives in both Open Questions and Decisions.** A resolved decision often spawns *new* implementation questions; phrase those as new questions, don't restate the settled decision.]

#### Business / Product

| # | Question | Owner | Status |
| --- | --- | --- | --- |
| B1 | [Single-line question?] | [Person or team] | [Awaiting answer / In discussion / leaning toward X] |

#### Development / Design

**D1 — [Multi-option question title].** *(Owner: [team])*

[One-line framing of the question.]

- **(A) [Option]** — [consequence].
- **(B) [Option]** — [consequence].

*[Sub-detail or disambiguation from adjacent decisions, if needed.]*

---

### Status & Roadmap

Q[X] [YYYY] · [cycle, from the settings' roadmap cycle names] · Driver: [Name] · Created [YYYY-MM-DD]
```

## Notes on the template

**Naming: prefer named parameters over single letters in prose.** Write "booking interval" and "max discounts," not "X" and "Y." Named parameters are self-documenting and need no decoder; single letters force the reader to scroll back for the legend and, worse, a reused letter can collide with a predecessor Epic's meaning (a predecessor's "X" = the single target booking; reusing "X" for the repeating interval in the follow-on would mean two different things). Letters are acceptable only inside a tight formula or a diagram; prose names the thing.

**Why is the most important section.** A weak "Why" is the single biggest cause of misaligned Epics. Push back if the user offers a "Why" that's really a "What" (e.g., "we need to add hotel + flight packages" is What; "customers who book a flight leave to find a hotel elsewhere and often don't come back" is Why).

**There is no Out of Scope section.** Removed deliberately. Anything in scope is an AC; any exclusion worth documenting is a Decision with a source and a date; any exclusion nobody decided on is padding and isn't written at all. If you find yourself wanting to add one back, the content belongs in Decisions.

**Cross-Team uses Team Color emojis** from the shared list (shared rules, section 8), so a team has the same colour in the Epic, on the board and on the status page.

**Open Questions uses a B/D split** as plain Markdown sub-headings (no emojis). Identical to the story-refiner skill. Numbering: B1, B2, ... and D1, D2, ... — never merge them. When a Decision resolves an Open Question, **move it** — delete the question and record the choice in Decisions. Never leave a resolved question sitting as residue alongside its own answer.

**Status & Roadmap is a one-line metadata footer.** The Driver is the user unless the Epic or its sources name someone else: fill in the name, don't mark it ⚠️ TBD. The synthesizer parses it from the description because the corresponding Jira custom fields may not exist or may be inconsistently used across projects.

## ⚠️ TBD guidance

When information is genuinely not yet known:

- Use `⚠️ TBD — [what would resolve this]` so the user knows what to fill in later
- Don't use `⚠️ TBD` to dodge a question you could answer with light effort
- The synthesizer will surface `⚠️ TBD` blocks as Open Questions automatically, so they don't get forgotten

Example: `**Customer outcome:** ⚠️ TBD — to be defined during Discovery user interviews.`
