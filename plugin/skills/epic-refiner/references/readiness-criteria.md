# Readiness criteria (Epics)

> **Scope: Epics only.** `epic-refiner` owns this file. A file with the same name exists in the sibling refiner skill and is intentionally different — do not merge or copy between them.

The six Epic-specific criteria the skill applies silently during refinement to decide between three paths: full draft, draft with gaps, interview.

These mirror `story-refiner`'s 6 criteria but are adapted to Epic granularity. Stories ask "is this work scoped?"; Epics ask "is this initiative scoped?". The questions are similar but the threshold for ⚠️ TBD is more permissive — Epics legitimately start sparse and fill in during Discovery.

Each criterion is clear, partial or missing.

---

## Criterion 1: Why · Customer & Business Value

**Question:** Is there a stated or clearly inferable reason this Epic exists?

- Clear: Why section exists with customer pain + business outcome. OR — title + parent roadmap make it obvious (e.g., "Hotel + flight packages" under a roadmap theme of increasing basket size).
- Partial: A reason is implied but the customer/business split isn't separated. Reader can guess but has to work.
- Missing: Epic description starts with What or Implementation, no motivation anywhere.

All examples in this file come from the fictional company *Acme Bookings* (a travel-booking product) and illustrate the judgement, not a real ticket.

**Example — EPIC-87 (Hotel + flight packages, a large legacy Epic):** ⚠️ — The "why" was buried; the reader had to infer from the roadmap theme that this was about keeping flight customers from booking their hotel elsewhere.

**Example — EPIC-94 (Reusable voucher codes):** ✅ — Memorability for marketing and preserved reporting data explicitly stated.

**Example — EPIC-112 (Loyalty discounts):** ⚠️ — Business outcome (a marketing lever for repeat bookings) inferrable but not explicit in the original Epic.

**Example — EPIC-140 (Campaigns without ranking boost):** ✅ — names the *trade-off being removed* rather than the feature being added, then splits the two outcomes cleanly. See `examples.md`, excerpt A.

---

## Criterion 2: What · Scope (carried by the ACs)

**Question:** Do the ACs cover the whole of what this Epic delivers, and is any deliberate exclusion recorded as a Decision?

There is no Scope section and no Out of Scope section to score — scope lives in the ACs, and exclusions live in Decisions with provenance. This criterion asks whether that holds.

- Clear: The ACs account for the full delivery, and any exclusion someone actually decided on appears in Decisions with a source and a date.
- Partial: The ACs cover the obvious path but leave a known adjacent capability unaddressed — neither claimed as an AC nor recorded as a decided exclusion — so a reader can't tell whether it's in.
- Missing: Scope is ambiguous; the ACs don't describe a coherent deliverable.

**Example — EPIC-112:** ⚠️ — the ACs described the discount mechanism, but "discount shown in the booking overview" sat unaddressed: excluded in practice via Miro stickies, never recorded in the Epic. Under the current format that exclusion is a Decision entry, not a section.

**Example — EPIC-125 (Pay by bank, via an external payment provider):** ⚠️ at first pass — the requirements page carried four ACs but three real criteria (refund reversal handling, authorization expiry, single registration) existed only in the vendor documentation and appeared nowhere in Jira. A criterion that only exists in an unopened source scores as a gap.

---

## Criterion 3: Acceptance Criteria

**Question:** Are Epic-level ACs present and capability-oriented?

- Clear: At least 3 Epic-level ACs, written from the perspective of the person served, describing end-state capabilities (not implementation steps).
- Partial: ACs exist but are implementation-described or system-voiced ("X is registered as a payment method"), OR fewer than 3.
- Missing: No ACs, even though scope is clear.

**Note on Epic ACs vs Story ACs:** Epic ACs are coarser — they describe what the *whole Epic* delivers, not individual stories. Detailed story-level ACs belong in child Stories. The synthesizer adds those automatically.

**Example — EPIC-87:** ❌ — Original Epic had a stream-of-consciousness numbered list (feature flags, room-type mapping, price match…) that mixed implementation, configuration, and ACs.

**Example — EPIC-140:** ✅ — two ACs, each one criterion, each observable. Small Epics don't need more.

**Example — EPIC-131 (Repeat-booking discounts):** ⚠️ — six clean ACs and one that bundles three criteria into a sub-list (applied on each qualifying booking / stops at the cap / communicated to the customer). Three criteria means three ACs.

---

## Criterion 4: Cross-Team

**Question:** Are the involved teams identifiable and their initial contributions sketched?

- Clear: Teams are named with one-line contributions each. Even ⚠️ TBD on details is fine if teams themselves are confirmed.
- Partial: Some teams named but contributions unclear OR contributions embedded in prose ("Backend will do this and that" buried in description).
- Missing: No teams identified, even though the Epic obviously requires multiple.
- With feature teams (settings, section 2), one owning team with its build steps is ✅; other teams appear only for what it needs from them.

**Example — EPIC-112:** ⚠️ — Teams were identified in the "First steps" prose block, but as bullet-text rather than structured per-team breakdown.

**Example — EPIC-94:** ✅ — Backend + Platform contributions structured in description.

**Example — EPIC-131:** ✅ — several teams, service-level sub-headings, one bullet per piece of work, each naming a concrete artifact. See `examples.md`, excerpt C.

**Example — EPIC-138 (Email IDs in the support tool):** ❌ — the section was omitted on the grounds that the work was Backend-only. Single-team is not a reason to omit; the result is that no reader can tell which service persists the ID.

**Example — EPIC-140:** ⚠️ — single team, correctly kept, but collapsed into one bullet carrying both the campaign-editor work and the ranking-engine work as period-joined clauses. Two pieces of work means two bullets.

---

## Criterion 5: Decisions

**Question:** Are key decisions either already documented in the Epic OR recoverable from comments/Slack with attribution?

- Clear: Decisions section exists OR decisions are clearly visible in comments/Slack with named decider.
- Partial: Decisions exist scattered across sources but recoverable with effort.
- Missing: Implicit decisions exist (e.g., scope-narrowing words like "now we only do X") but no traceable source.

**Example — EPIC-138:** ✅ — six entries, each a choice plus the road not taken plus a named decider and date. See `examples.md`, excerpt B.

**Example — EPIC-131:** ⚠️ — eleven well-formed entries and one that pastes three paragraphs of a Slack message verbatim, with no date. The decision it records ("high-cap confirmation is out of scope") is one line; the rest is the conversation that produced it, which belongs in the source.

**Note:** Like story-refiner, Epic Decisions need a named decider. If you can't say WHO decided, it's not a Decision — it's an Open Question.

---

## Criterion 6: Status & Roadmap metadata

**Question:** Is the Epic anchored in time and ownership?

- Clear: Quarter + cycle (the roadmap cycle names in the settings, section 3) + Driver are all explicit.
- Partial: Some of these are clear from context but not stated in the Epic itself.
- Missing: No idea when this Epic is supposed to be delivered or who owns it.

**Note:** This is the criterion most often weak in old Epics, because many teams track quarter assignment outside Jira (a roadmap spreadsheet or slide deck). ⚠️ TBD here is acceptable for first-pass refinement; mark it as a gap the user can resolve quickly.

---

## Which path

| Clear | Partial or missing | Path |
|---------|-----------------|------|
| 6 | none | Full draft |
| 5 | 1 partial, inferable | Full draft |
| 5 | 1 missing, non-blocking (e.g., Status metadata) | Full draft with ⚠️ TBD on the missing field |
| 4-5 | gaps exist but Epic is structurally complete | Draft with gaps |
| <4 | multiple structural gaps | Interview |
| any | contradictions across sources (e.g., comments say X is out of scope, but ACs include X) | Interview |
| any | scope is clearly multi-Epic (≥3 distinct major initiatives bundled together) | Interview (raise "split into multiple Epics?" question) |

## When the count is borderline

If missing pieces are "facts someone knows" → draft with TBD. If missing pieces are "scope decisions not yet made" → interview.

Epics are *more* tolerant of ⚠️ TBD than stories. An Epic that says "Why ⚠️ TBD — to be defined during Discovery" is sometimes the correct state on day 1. A story with the same gap usually calls for the interview.

## Independent of this check: cross-artifact invariants

Same principle as story-refiner: even a complete Epic can sit on an unenforced invariant (e.g., an Epic claims "all room types support voucher codes" but no story in the realized scope actually delivers this). See `references/cross-artifact-invariants.md` for the procedure.

When the check uncovers a missing partner story/Epic, this is **not** a reason to call the current Epic incomplete. The fix is a new partner artifact, not edits to the current one.
