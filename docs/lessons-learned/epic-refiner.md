# Lessons learned: epic-refiner

How this skill's rules came about: what real use showed, and the adjustment each observation led to. Every adjustment is already part of the skill's instructions, so this file is history for maintainers; it isn't shipped with the plugin. Users record their own lessons in their settings file (section 8, Lessons).

## Entry format

Each entry has three parts:
1. **Trigger** — date and Epic key (e.g. `2026-07 / EPIC-131`) or the kind of situation
2. **Observation** — what happened that the skill didn't quite handle
3. **Adjustment** — how the skill should change

If the adjustment requires changing a reference file or SKILL.md, do that too — don't just note it here.

The entries below were learned while the skill was built and used with real teams. They are written as general patterns; the examples use the fictional company *Acme Bookings* (a travel-booking product).

---

## Baseline

### One skill, two modes, symmetric with story-refiner

**Observation:** Creating Epics and refining existing ones were first planned as two separate skills, while `story-refiner` already combined both functions for stories. The same artifact type should have the same skill regardless of whether it's new or existing.

**Adjustment:** One skill with two modes (refine / create) and one shared format contract, mirroring `story-refiner`.

### Some projects overwrite a description given at creation

**Observation:** In some Jira projects, `createJiraIssue` silently replaces the `description` with a project-level template. The create-call response shows the requested description; only reading the issue back reveals the override.

**Adjustment:** The settings list which projects do this (section 3), discovered once per instance with a test issue. For those projects — and for every project while the setting is still `discover` — create with summary, project, type and required fields only, then set the description with `editJiraIssue`. Codified in SKILL.md Step C5.

### Backlog placement is not automatable

**Observation:** Newly created issues land in the default backlog position, and the Jira API exposes no clean way to rank them. Asking where the new Epic belongs before creation is cheaper than moving it later.

**Adjustment:** Placement is part of the setup confirmation in Step C1; ranking within a backlog is flagged as a manual step.

### Epic-level triage tolerates ⚠️ TBD more than story-level

**Observation:** Epics legitimately start sparse and fill in during Discovery. A story with "Why ⚠️ TBD" is usually a Red signal; an Epic with the same gap is sometimes the correct day-1 state.

**Adjustment:** The readiness criteria are calibrated for Epics. Status & Roadmap metadata being ⚠️ TBD does not call for the interview, and a draft with gaps is accepted sooner than for stories.

### Content preservation matters more for Epics than stories

**Observation:** Long-running Epics (e.g. a hotel + flight packages Epic with months of "First steps" notes) accumulate custom sections. Discarding that content during refinement breaks the team's trust and loses real documentation.

**Adjustment:** The Migration Notes pattern in `content-preservation.md`. Default is preservation, not deletion; cleanup happens over later refinement runs, not in one sweep.

---

## Patterns learned in use

### Refining a follow-on Epic — lean by default

**Trigger:** A full refinement of a follow-on Epic (e.g. EPIC-131, repeat-booking discounts, successor to EPIC-112) surfaced a cluster of lessons, all instances of one governing principle: **lean by default — short, precise, information-dense; every sentence adds information or gets cut.**

**Observation — the same fact kept appearing in two sections.** The eligibility rule lived in an AC *and* in Decisions; mechanisms were restated between ACs and Cross-Team. This is *structural* redundancy, and within-section review doesn't catch it.
**Adjustment —** the **cross-section redundancy check** in `format-contract.md`, SKILL.md principle 1 and Green-path Step 5a.3: each fact has exactly one home (what → AC, why/who-chose → Decisions, who-builds → Cross-Team, illustration → Examples). Resolve duplication by deletion, never by a "see Decisions" cross-reference.

**Observation — Decisions was a second copy of the rules.** The PO's insight: the Epic body should define what's decided, so a Decisions section that restates rules is redundant; but decisions arrive from scattered channels (Slack, calls) and need gathering in one place.
**Adjustment —** Decisions owns *provenance only*: one line = choice + road not taken / rationale + (Source, YYYY-MM-DD), no restated mechanism. If there was no real alternative (an inherited given, or a consequence of another decision), it is **not** a Decision. Example: "the interval counts from the account's first booking" was dropped as a consequence of "new accounts only".

**Observation — an "In scope" list just restated the ACs as noun-phrases.**
**Adjustment —** the ACs carry the scope; there is no separate Scope list. Also: **an AC states the criterion and stops** — mechanism goes to Cross-Team, rationale to Decisions.

**Observation — Cross-Team swung between two failure modes.** A first draft listed ticket keys (noise); the over-correction ("Admin tool + loyalty service") was too terse to act on.
**Adjustment —** **describe the work, not the ticket**: name the concrete artifact (event, query, editor field, check), no issue keys, no unactionable labels. For follow-on Epics, anchor to the predecessor's behaviour and state the delta ("today X does Y for one booking; extend it to a repeating series").

**Observation — a combinatorial feature (on sign-up AND/OR on repeat booking, capped vs. unlimited) was hard to grasp from ACs alone.**
**Adjustment —** the conditional **Examples · Configuration Combinations** section: valid combinations as a table with incidental values fixed, then the subtle interaction (e.g. expiry per case on one timeline), then invalid combinations. Most Epics omit it.

**Observation — single-letter parameters (X interval, Y limit) forced a decoder** and collided with the predecessor's meaning (its "X" was the single target booking).
**Adjustment —** **named parameters over single letters** in prose ("booking interval", "max discounts"). Letters only inside a formula or diagram.

**Observation — a multi-option Open Question read badly as one paragraph and couldn't sit cleanly in a table cell** (`<br>` renders inconsistently in Jira).
**Adjustment —** **format follows content**: single-line questions stay in the B/D table; multi-option questions become a titled sub-section with bulleted options. And **when a Decision resolves an Open Question, move it — no residue.**

**Observation — grounding beats assumption.** Two ownership questions were framed as open architectural choices; reading the predecessor's discovery board and one done ticket resolved both as givens.
**Adjustment —** check the predecessor's realized artifacts (board, child stories, done tickets) before positing an open question. Now a precondition in `interactive-mode.md`.

### Open Questions get a Status column

**Observation:** `epic-synthesizer` handled Open Questions better than the refiners: a Status column held a tentative answer without promoting it to a Decision, and follow-ups of a settled decision were phrased as new questions.
**Adjustment:** Both backported: the optional **Status** column ("leaning toward X per [source], not confirmed"), and new questions instead of restating a settled decision. Keeps "never in both Decisions and Open Questions" clean.

### Related links live in the Links panel, not the description

**Trigger:** Refining a sparse Discovery-stage Epic (e.g. EPIC-118, cancellation emails per reason) whose Assets section held Markdown links to the source Idea, the copy task, the copy doc and the business-case page.

**Observation:** Every one of those links already was (or should have been) an issue link or web link on the Jira issue. A link pasted into the description is a second copy that rots independently of the panel, which is deduplicated and status-aware — "one home per fact" applied to links.

**Adjustment:** Related tickets, docs and pages leave the description and live in the Links panel. The Assets section is reserved for (1) artifacts the panel can't represent yet — Miro board, Slack channel — and (2) a load-bearing **status assertion** about a linked artifact ("business case is an empty stub"). Strip the *link*, never the *signal*. `epic-synthesizer` reads links from the panel as well as from the description, and `story-refiner` follows the same rule.

### Refining from a dense source; leaving authored prose alone

**Trigger:** Refining an Epic (e.g. EPIC-118) from an exhaustive, code-verified technical-discovery comment an engineer had posted.

**Observation:** The draft absorbed the source's density: mechanism asides in Cross-Team ("today only in the bulk flow, submitting display text"), a robustness AC (generic-email fallback) that belonged in a child story, a "resolved, folded into scope" note that was still residue, and sequencing advice that didn't change scope. The PO cut all of it as boilerplate. Separately, an earlier pass had reworded the PO's own Why to "sharpen" it with a finding nobody asked to incorporate — and then narrated the revert.

**Adjustment:**
- **Principle 1** gained "distil from a dense source; don't transcribe it": rationale and mechanism asides, verification narration, resolved questions, child-story implementation detail and non-scope operational advice stay in the source. The one test: does the sentence change what the team will build, own or decide?
- **Principle 11 — don't rewrite prose the user has authored.** Leave authored sections (especially Why) verbatim unless the change is asked for; propose warranted changes separately; don't narrate reverts.

### Unopened links, unreadable Cross-Team, and the end of Out of Scope

**Trigger:** Refining a one-line Epic whose whole ask was "check the payment provider's documentation for pay-in and refunds" (e.g. EPIC-125, pay by bank).

**Observation — the source sweep never left the Jira/Slack/Confluence perimeter.** A child task carried the vendor doc URL as a smartlink in its description; it was noted and never opened. The first draft therefore asked "does one registration serve both pay-in and refunds?", which the vendor documents plainly (one authorization ID is used by both charge and refund). Reading the docs also surfaced three ACs that existed in no internal artifact (refund reversal handling, authorization expiry and refresh, single registration) plus contractual prerequisites nobody had raised.
**Adjustment —** **Step 1b: Follow every link before drafting** (remote links mandatory, Confluence parent/child pages, smartlinks inside description bodies, attachments, external vendor docs) and **principle 12**. A habit failure, not a missing rule.

**Observation — Cross-Team was correct but unreadable.** Each team's contribution was one line of semicolon-joined clauses.
**Adjustment —** a bold team heading with **one bullet per distinct piece of work**; generalised to **principle 13 — bullets over prose**.

**Observation — Out of Scope was doing Decisions' job.** All three exclusions in the draft had a decider and a date.
**Adjustment —** Out of Scope removed. Anything in scope is an AC; any exclusion someone decided on is a Decisions entry with provenance; any exclusion nobody decided on is padding and isn't written. Triage Criterion 2 rewritten accordingly; `epic-synthesizer` and `story-refiner` aligned.

**Observation — ACs were system-voiced.** "The provider's branding is shown wherever the method appears" states a fact about the system, not about anyone it serves.
**Adjustment —** ACs name the person served and an observable outcome (**principle 14**); valueless ACs are deleted, not reworded. Epic ACs stay a flat list (no capability grouping at Epic level, by the PO's choice).

### The Red-path dialog: suggested answers and dependency order

**Observation — Step 5c pointed at a file this skill didn't ship.** It said `story-refiner`'s dialog guidance "applies at Epic level too". In Claude Code that resolves; in the Claude app the skills are uploaded and loaded separately, so an Epic on the Red path had no dialog guidance at all. A skill that names another skill does not reliably cause that skill to load.
**Adjustment —** this skill owns its own Epic-calibrated `interactive-mode.md`. Rule: a skill never depends on another skill's files; only the settings file is shared, and the build bundles it into every app package.

**Observation — the dialog asked bare questions in theme order.** Compared with `grilling` (mattpocock/skills), the primitive behind `grill-me`, two techniques were missing: a proposed answer per question, and dependency ordering. At Epic level the second matters more — a scope answer routinely invalidates a Cross-Team answer in the same round, and "one Epic or three?" invalidates almost everything below it.
Not adopted: `grilling` runs until every branch is resolved, because it writes no artifact. This skill has Open Questions and ⚠️ TBD as release valves.
**Adjustment —** `interactive-mode.md`: refinement-only; Red means gaps in *decisions*, not *detail*; every question carries a suggested answer with provenance (source + date, or `*(my proposal — no source)*`), which never licenses filling a ⚠️ TBD; dependency ordering with the split question first; re-derive each round; check the predecessor's realized artifacts before asking; a "what not to raise" list; and a permissive "when to stop".

**Open question for maintainers:** the two `interactive-mode.md` files share roughly 60% of their text, and the shared part (the provenance guard, the dependency rule, the round loop) is the part most likely to drift. It could move into the shared settings file, which the build already bundles into every skill.

### Section headings carry no numbers

**Observation:** Four refined Epics numbered their sections four different ways: two renumbered when omitting a conditional section, two left gaps, one had two sections transposed. The omissions were correct; only the numbers drifted. It had a concrete cost: `epic-synthesizer` looked for "Section 5 (Assets & Discovery Artifacts)" and matched one Epic in four.

**Adjustment:** Section headings carry no number. The section table keeps an **Order** column (reading order only), and every cross-reference names the section. Deliberately still numbered: the settings file (its sections are fixed), the SKILL.md principle numbers, and the synthesis page's own sections (a fixed template where every section is always present).

### Reference material: snapshots, not pointers

**Observation:** A skill asserted "the format follows tickets X and Y". Since those sessions the format had changed substantially. A normative citation of a live ticket is a second source of truth that competes with the format contract and loses, and it pulls the model toward whatever shape the ticket is in today.

**Adjustment:** Never cite a live artifact as format authority. Calibration examples that describe the *input* quality ("ACs existed but were implementation-described") stay valid. `triage-criteria.md` carries four frozen excerpts, each labelled with the one quality it illustrates so none reads as a canonical Epic. Rejected as references: stories that were re-sliced during delivery (cancelled, split, duplicated) — a re-slicing history is not a format reference. Also note that a project may contain engineer-created tickets next to PO-created ones, so a reference set has to filter on creator, not project key.

### A URL that leaves the description must land in the Links panel

**Observation:** A refinement moved a vendor-docs URL out of the description, as the Assets rule asks, and kept only the status assertion ("not yet read"). The push edited the description and nothing else, so the URL was gone from the Epic: the rule said "attach it in the Links panel", but no step did the attaching.

**Adjustment:** The diff lists every URL or issue the draft takes out of the description and that isn't linked yet in the push question, and the push adds them after the same yes (shared rules, section 5). If links can't be added, the URL stays in the description. The same applies to `story-refiner`.

### A yes to the setup message is not a yes to create

**Observation:** In create mode the user answered the setup-confirmation message with "push". The skill created the Epic straight away, without showing the draft, and with the default backlog position because no placement had been chosen. The reference file invited it: its template ended in "Proceed?" and said that once confirmed, the skill creates "without further user input", contradicting the step that shows the draft first.

**Adjustment:** The setup confirmation confirms metadata only. The full draft is always shown, and creation waits for a yes to that draft. An open backlog placement is asked inside that same question. The working agreement now says that approval counts only for a draft the user has seen.

### Closing the discovery loop: read the Epic's channel, check the stories

**Observation:** Folding a discovery session into an Epic, the skill found the meeting notes but reported "Slack: nothing found", although the Epic's own channel existed with a decided threshold and a new question in it. It had searched message text for the Epic key, which the channel's messages never repeated, and it listed the channel as "to be created". The same run presented "how long do alerts run" as open, although one of the child stories it had read recorded a Decision on exactly that.

**Adjustment:** Step 2 looks up the dedicated channel by name and reads its history before any keyword search. The transcript reconciliation checks every new decision and open question against the child stories' Decisions and names any conflict. The draft lists board changes before the Epic diff.

### Re-read the target right before writing

**Observation:** Two chats drafted updates to the same Epic. One pushed (Epic and board); the other still held a draft built from the Epic as it was before. Nothing in the skills required a fresh read before writing, so approving the second draft could have overwritten the first push and added duplicate stickies to the board.

**Adjustment:** The working agreement now requires a re-read right before every write. If the target changed since the draft, the skill says what changed, redoes the draft against the current state and asks again; on a board it checks for existing items before adding.

### Cross-Team is required even when only one team is involved

**Observation:** One Epic (e.g. EPIC-138, email IDs in the support tool) omitted Cross-Team because the work was Backend-only. The content leaked into a Decision ("Backend-only work — persist, expose, display"), which names no service, so a reader can't tell which repo persists the ID. Another single-team Epic kept the section and it was the most useful part of the Epic — but compressed two pieces of work into one bullet.

**Adjustment:** Required, never empty, never omitted, *including single-team Epics*. What makes the section boilerplate is a team heading with nothing under it, not having only one team to name. One bullet per distinct piece of work still applies.

### A rule against a word doesn't remove the word

**Observation:** Replies kept mentioning the "triage" and a 🟡 rating, although a rule forbade it, twice in two days. The instructions themselves used those words for every path.

**Adjustment:** The internal check has no name or colours any more: six points, and three paths called full draft, draft with gaps and interview. When a reply repeats internal wording, change the wording at its source instead of adding a rule against it.
