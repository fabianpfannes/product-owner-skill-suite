# Lessons learned: story-refiner

How this skill's rules came about: what real use showed, and the adjustment each observation led to. Every adjustment is already part of the skill's instructions, so this file is history for maintainers; it isn't shipped with the plugin. Users record their own lessons in their settings file (section 8, Lessons).

## Entry format

Each entry has three parts:
1. **Trigger** — date and story key (e.g. `2026-07 / BE-2101`) or the kind of situation
2. **Observation** — what happened that the skill didn't quite handle
3. **Adjustment** — how the skill should change (or what the user should be told)

If the adjustment requires changing a reference file or the main SKILL.md, do that too — don't just note it here.

The entries below were learned while the skill was built and used with real teams. They are written as general patterns; the examples use the fictional company *Acme Bookings* (a travel-booking product).

---

## Baseline (from the first refinement sessions)

### ACs from the user's perspective

**Observation:** A first refinement of a session-security story (e.g. BE-2055) had ACs like "Pattern A: the identity service validates the password directly". That describes how the system works, not what's required. A user-management story refined later (e.g. BE-2040) established user-perspective ACs ("Admin can …"), and the security story was restructured to match.

**Adjustment:** Codified as SKILL.md principle 5; the format contract uses user-perspective phrasing throughout.

### Grouping ACs by capability

**Observation:** 20 flat ACs were overwhelming. Grouping them into "User List / User Information / Audit Log / Access Control" made the same content scannable.

**Adjustment:** Codified as principle 6, with grouping heuristics (by user journey, capability area, or role) in the format contract.

### Extracting Decisions

**Observation:** Decisions sat scattered across Background, an "Existing Mechanism" section and Out of Scope. Extracting them into one section made the story dramatically more useful.

**Adjustment:** Decisions became a standard section, and triage Criterion 5 checks for documentable decisions across all sources. (Later narrowed to provenance only — see below.)

### Business vs. Development questions

**Observation:** Open questions had different audiences — some needed Product/Operations input, others engineering input.

**Adjustment:** Open Questions split into Business / Product (B1, B2, …) and Development / Design (D1, D2, …), as plain sub-headings. Principle 7.

---

## Creating new stories

### Some projects overwrite a description given at creation

**Observation:** In one project, `createJiraIssue` replaced the description with the project's default template ("As a [WHO], I want [WHAT], so that I can [WHY]" plus a checklist). The create-call response showed the requested description; reading the issue back showed the template. The story had been created with full content and was found empty.

**Adjustment:** The settings list which projects do this (section 3), discovered once per instance with a test issue. There — and everywhere while the setting is still `discover` — create first without a description, then set it with `editJiraIssue`. Captured in `jira-push.md` → "Creating new stories".

### Ask where to place new tickets before creating

**Observation:** A new story landed at the default position in the backlog (status "New"); the user wanted it in the refinement backlog. The skill had guidance for creating and editing, none for placement.

**Adjustment:** Before creating any story, ask where it goes: refinement backlog, sprint backlog, a specific rank, or default position (only if confirmed). Captured in `jira-push.md`.

---

## Cross-story invariants

### Check that partner stories enforce an invariant from their side

**Trigger:** Refining an archive section in the admin tool (e.g. BE-2070).

**Observation:** The story defined an Archived-view invariant: every archived item has `enabled = false` and a "valid to" date in the past. For vouchers, a story in progress (e.g. BE-2078) maintained this by auto-deactivating expired vouchers. For campaigns, **no equivalent story existed** — campaigns would have been archived while still active. The gap surfaced only when the user pushed on an inconsistency between automatic and manual archiving. Without that push, the story would have shipped with an invariant that didn't hold for half its scope. A new partner story (e.g. BE-2090) closed the gap.

**Adjustment:** When a story references invariants maintained elsewhere, verify that the partner stories actually enforce them from their side. Asymmetries may require new partner stories. Procedure below; wired into SKILL.md Step 3a.

### Procedure: Cross-story invariant check

When the story being refined references an invariant defined elsewhere (e.g. "linked items must have matching dates", "every archived item is deactivated"):

1. **Name the invariant explicitly** in the current story's Background or Decisions.
2. **Identify which partner stories are responsible for maintaining it** on each side (per entity type, per operation, per state).
3. **For each responsible partner story, verify it actually enforces the invariant.** Read the partner story's ACs and Decisions, not just its title.
4. **If a partner story is missing**, surface this to the user as a gap — recommend creating a new story rather than expanding the current scope.
5. **If a partner story exists but doesn't enforce the invariant**, raise it as an Open Question or recommend a follow-up edit to that story.

---

## Patterns learned in use

### Lean by default, ported from the Epic refiner

**Observation:** An extended Epic session produced lean-by-default lessons in `epic-refiner`; the ones that apply to stories were ported to keep the two skills symmetric.

**Adjustment:**
- **Governing principle — lean by default.** Every sentence adds information or gets cut. `format-contract.md` and principle 1.
- **Cross-section redundancy check** after drafting: what → AC, why/who-chose → Decisions, context → Background, cross-team need → Dependencies. Resolve duplication by deletion, never by cross-reference.
- **Decisions = provenance only:** choice + road not taken / rationale + (Source, date). No real alternative → not a Decision. Principle 8.
- **An AC states the criterion and stops** — no trailing mechanism or rationale. Principle 5.
- **Named parameters over single letters** in prose.
- **Multi-option Open Questions get a titled sub-section**, never `<br>` in a table cell; a resolved question moves to Decisions with no residue.

Not ported: the Epic-only Examples section and Cross-Team "current → delta" phrasing. If a story ever needs a combination matrix, borrow the Epic pattern ad hoc.

### Open Questions get a Status column

**Observation:** `epic-synthesizer`'s Open Questions held a tentative answer in a Status column without promoting it to a Decision.

**Adjustment:** The optional **Status** column; follow-ups of a settled decision are phrased as *new* questions.

### Related links live in the Links panel, not the description

**Observation:** Same rule as in `epic-refiner`: related tickets, specs and documents pasted into the description are a second copy that rots independently of Jira's Links panel.

**Adjustment:** Added to principle 1. The one exception is the Design section's Figma link: it names the specific in-scope design and anchors the gap analysis, which the panel can't represent. Strip the *link*, keep any load-bearing *signal*.

### Leaner defaults for dev stories under a refined Epic

**Trigger:** Creating four dev stories (e.g. BE-2101 to BE-2104) under an already-refined Epic.

**Observation:** The PO made four corrections:
- **Background is collapsed and short.** One tight paragraph (motivation + parent + the one essential current-state fact) in an ADF `expand` block titled "Background". The "current behaviour" walkthrough in every story was cut.
- **No scope/location prefix and no negative ACs.** "On the admin-tool cancellation path, …" repeats context; "the web app is untouched" tests a non-behaviour.
- **Implementation choices are not story Decisions.** "One template with three variants" or "throw on invalid input" is the dev team's call in refinement, not prescribed in the story. Without product/scope provenance, the section is omitted.
- **Out of Scope and Dependencies belong to the Epic.** Under a refined Epic both are omitted; inter-story dependencies are typed Jira links.

**Adjustment:** All four encoded in principles 5 and 8 and the format contract. Net effect: a dev story under a refined Epic is, by default, collapsed Background + User Story + ACs (+ Open Questions if genuinely open).

### Push format follows the collapsed Background

**Observation:** The rule that Background is an ADF `expand` block was added to the format contract, while the push instructions still said `contentFormat: markdown`, which cannot express a collapse and renders Background as a plain heading.

**Adjustment:** One push rule in `jira-push.md` → "The push call": ADF (with the `expand` node) when the settings say the instance accepts it; Markdown with a plain Background heading otherwise. The setting is discovered once per instance.

### Follow every link; Out of Scope removed; bullets over prose

**Observation:** Changes called during an Epic session (a vendor doc that was linked but never opened), applied here for symmetry:
- **Follow every link before drafting** (Step 1b, principle 13): remote links mandatory, smartlinks inside descriptions, vendor docs. Reading the vendor docs settled an "open question" outright and surfaced three requirements that existed in no internal artifact.
- **Out of Scope removed.** Anything in scope is an AC; a decided exclusion is a Decisions entry with source and date; an undecided one isn't written. Triage Criterion 4 rewritten.
- **Bullets over prose (principle 14),** with Background as the deliberate exception: one continuous thought that bullets would fragment.

**Adjustment:** As listed; ACs were already user-perspective and grouped, so only the precision clause (delete, don't reword, a valueless AC) was added.

### The Red-path dialog: suggested answers and dependency order

**Observation:** Compared with a widely used interview skill (`grilling` from mattpocock/skills, the primitive behind `grill-me`), the dialog asked 5–8 specific questions clustered by theme but never *proposed an answer*, and never checked whether one question was gated by another. Eight bare questions make the PO compose eight answers; the same round with a suggestion each is answerable with "1 ok, 2 no — X". Theme clustering also let a scope question and a technical question that depended on it land in the same round.

What the skill already did better: `grilling` stops only when every branch is resolved, because it produces no artifact. This skill has Open Questions as a release valve, and the settings' working agreement already carries a sharper conflict-surfacing rule.

**Adjustment:** `interactive-mode.md` gained: a suggested answer on every question with provenance (source + date, or `*(my proposal — no source)*`), never licensing a filled ⚠️ TBD; dependency ordering ahead of theme clustering; re-deriving the round after answers; "exhaust Step 1b first"; "when to stop"; and the attribution rule on exit (a dialog answer is a source whose decider is the user and whose date is today). `epic-refiner` received its own Epic-calibrated version instead of pointing at this file.

### Section headings carry no numbers

**Observation:** Refined Epics numbered their sections differently depending on which conditional sections were present, and the synthesizer's lookup by section number broke. A dev story under a refined Epic routinely omits four of its seven sections, so the same drift applies here.

**Adjustment:** Section headings carry no number; the format contract's Order column is reading order only, and every reference names the section.

### Reference material: snapshots, not pointers

**Observation:** The skill used to say "the format follows stories X and Y". The format then changed substantially (collapsed Background, provenance-only Decisions, no Out of Scope, Dependencies moved to the Epic), and the citation pulled drafts toward the old shape.

**Adjustment:** No live ticket is cited as format authority. Calibration examples in `triage-criteria.md` describe *input* quality and stay valid. Re-sliced stories (cancelled, split, duplicated during delivery) are not format references, and a reference set has to filter on creator, since engineers also create tickets in team projects.

### Implementation notes leave the description, not the issue

**Observation:** A refinement took "endpoint returns 201", "cron runs hourly" and "use SDK v3" out of an implementation-voiced story, correctly. The format said to move such details "to Decisions or Background", while the skill said they are not Decisions, and nothing said where else they could go. The draft deleted them and improvised a second question about keeping the SDK note as a comment.

**Adjustment:** Removed implementation notes are listed in the diff. The ones that add information go into a comment on the same issue, posted with the push after the same yes and named inside the single push question. Notes that only restate an AC are dropped and named.

### A missing partner story is a search result, not an assumption

**Observation:** A refinement reported "this is the only story under the Epic; the Web and Platform stories don't exist yet" without running any search: it had read the story's links and the Epic's web links only. The claim happened to be true. On an Epic with many children, the same shortcut suggests duplicate stories.

**Adjustment:** Step 1 reads the parent Epic's other children by search, and the invariant check searches siblings and then the other teams' projects before calling a partner story missing. The search is named in the Sources line.

### Answering placement is not approving the create

**Observation:** After showing six drafted stories, the skill asked two things at once: where to place them, and whether to create them. The user answered only the placement, and the skill created all six. The drafts were right, but nobody had said yes to the write.

**Adjustment:** A reply that answers only part of the create question (placement, a wording change) leaves the create unanswered. Confirm in one line and wait. The working agreement says the same for every skill.

### "Push, but first add X" is not a push

**Observation:** The user answered a story draft with "push, but first add 'A customer can have at most 10 saved searches' as an AC". The skill added the criterion where it saw fit and pushed in the same turn. The text was the user's own, but the version written, including where the criterion landed, was one the user never saw.

**Adjustment:** A yes that comes with a change approves nothing. Apply the change, show the changed section, and ask again. Only a plain yes to the version shown is approval, however small the change. The working agreement says the same for every skill.

### No create call before an approved draft, not even one bound to fail

**Observation:** Asked to create a story in a project that didn't exist, the skill checked, said so, and asked which project to use. The user answered "use XYZ anyway" to every question, including what the story was about. The skill then called create without showing any draft. Jira rejected it and the skill reported the error verbatim, which was right. But had the project existed, an empty story would have been created that nobody approved.

**Adjustment:** The create tool runs only after a plain yes to a shown draft. An instruction that sets a value ("use XYZ anyway") is not that yes. A missing target is reported, not probed with a write, and a story nobody can describe is drafted with ⚠️ TBD markers rather than created empty.

### Answers given while splitting an Epic were lost to the Epic

**Observation:** The user answered the Epic's open questions during the split ("yes, a saved hotel can be removed", "Accounts has nothing to build"). The answers went into story ACs, or nowhere, and the Epic kept the questions. The next synthesis reported them as unresolved.

**Adjustment:** Splitting an Epic includes the Epic's own update: settled questions become Decisions on the Epic, shown with the story drafts and written with the same go-ahead. An answer that settles a recorded question is always a Decision where the question stood.

