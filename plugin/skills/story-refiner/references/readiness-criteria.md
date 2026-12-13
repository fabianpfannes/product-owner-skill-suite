# Readiness criteria (stories)

> **Scope: Stories only.** `story-refiner` owns this file. A file with the same name exists in the sibling refiner skill and is intentionally different — do not merge or copy between them.

The six criteria the skill applies silently to decide between three paths: full draft, draft with gaps, interview.

Each criterion is clear, partial or missing. Examples come from the fictional company *Acme Bookings* (a travel-booking product) and illustrate the judgement, not a real ticket.

---

## Criterion 1: Background / Why

**Question:** Is there a stated or clearly inferable reason this story exists?

- Clear: Background section exists with motivation. OR — Description plus parent Epic make the "why" obvious. OR — A security finding, business request, or compliance reason is named.
- Partial: A reason is implied but never stated. Reader has to guess.
- Missing: Story description starts with implementation details, no motivation anywhere.

**Example — BE-2040 (Admin tool: user management):** ✅ — "Part of retiring the legacy admin console (EPIC-60). User management for staff moves from the legacy console into the admin tool."

**Example — BE-2055 (Re-authentication for critical account actions), before refinement:** ⚠️ — Security reason implied through OWASP/NIST references, but the human "why" (account takeover risk via stolen tokens) was buried in prose and not foregrounded.

---

## Criterion 2: User Story (Actor / Goal / Reason)

**Question:** Is the "As a / I want / so that" pattern present or trivially derivable?

- Clear: Either explicit "As a X, I want Y, so that Z" sentence, OR the actor is named and the goal+reason are obvious from context.
- Partial: Actor or reason is unclear. E.g., a feature is described but no role is named.
- Missing: No identifiable actor. Common in technical stories that read like a refactor brief.

**Example — BE-2040:** ✅ — "As an admin-tool administrator, I want to perform all user-management activities..."

**Common ❌:** "Adapt the loyalty service to cater for reusable voucher codes" — the engineer is implied, but the actor and reason are absent.

---

## Criterion 3: Acceptance Criteria

**Question:** Are there enough ACs (or enough content to derive them) to scope the work?

- Clear: At least 3 ACs exist OR the description contains enough capability statements to derive 3+. ACs are user-perspective or capability-perspective.
- Partial: 1-2 ACs exist, or ACs are implementation-described and would need rewriting.
- Missing: No ACs and no derivable ones. Description is purely narrative.

**Example — BE-2040 (after refinement):** ✅ — 20 capability ACs grouped into 4 sections.

**Example — BE-2055 (before refinement):** ⚠️ — ACs existed but were implementation-described ("Pattern A: the identity service validates...").

---

## Criterion 4: Scope (carried by the ACs)

**Question:** Do the ACs cover the whole of what this story delivers, and is any deliberate exclusion recorded as a Decision?

There is no Out of Scope section to score — scope lives in the ACs, and exclusions live in Decisions with provenance (or, more often, in the parent Epic's Decisions). This criterion asks whether that holds.

- Clear: The ACs are precise enough that the boundary is obvious, and any exclusion someone actually decided on appears in Decisions with a source and date.
- Partial: The ACs cover the obvious path but a closely-related capability sits unaddressed — neither claimed nor recorded as a decided exclusion — so a reader can't tell whether it's in.
- Missing: Scope is ambiguous in ways that could cause misalignment. Common when the parent Epic is large and the story's ACs don't describe a coherent slice of it.

**Example — BE-2055:** ✅ — the boundary against the checkout flow, refunds to a bank account, general notification settings and central session invalidation was explicit and decided. Under the current format those four are Decisions entries, not a section.

**Common ⚠️:** Story mentions feature X but neither an AC nor a Decision says whether closely-related feature Y is in.

---

## Criterion 5: Decisions

**Question:** Are key decisions either already documented OR recoverable from comments/Slack?

- Clear: Decisions section exists OR decisions are clearly visible in comments/Slack with attribution.
- Partial: Decisions are scattered across sources but recoverable with effort.
- Missing: No decisions documented and none findable in any source — yet the story implies that decisions have been made.

**Example — BE-2040:** ✅ — 5 explicit decisions documented.

**Example — BE-2055 (after refinement):** ✅ — Decisions section with mechanism, scope of login notifications, checkout-flow stance, etc.

**When ❌ matters:** If you can tell from the story or its context that decisions HAVE been made (e.g., scope-narrowing words like "now we only do X") but you can't find them anywhere, that calls for the interview — the conversation that decided this is hidden somewhere, and refining without it would falsify history.

---

## Criterion 6: Dependencies / Teams

**Question:** Are the involved teams identifiable, especially if work crosses team boundaries?

- Clear: Teams are named, OR the story is clearly single-team (e.g., a PLAT key with no cross-team references).
- Partial: Some teams mentioned but cross-team handoffs are unclear.
- Missing: Story implies cross-team work but doesn't say who does what.

**Example — BE-2055:** ✅ — Dependencies section names Web and Backend, and notes a pending alignment with the product lead for the mobile app.

**Common ⚠️:** Story is in one project (e.g. BE) but the work obviously needs another team (e.g. Platform contract changes). The other team's involvement is implicit.

---

## Which path

| Clear | Partial or missing | Path |
|---------|-----------------|------|
| 6 | none | Full draft |
| 5 | 1 partial, inferable | Full draft |
| 5 | 1 missing, non-blocking (e.g., Dependencies for clearly single-team story) | Full draft |
| 4-5 | gaps exist but story is structurally complete | Draft with gaps |
| <4 | multiple gaps that affect structural integrity | Interview |
| any | contradictions across sources (e.g., a comment or Decision excludes X, but an AC includes X) | Interview |
| any | scope is clearly larger than a single story (≥10 capability areas suggesting Epic) | Interview (raise "Story or Epic?" question) |

## When the count is borderline

If you're at the boundary between a draft with gaps and the interview:
- If the missing pieces are "facts about reality that someone knows" (e.g., which team owns X, which standard applies) → a draft with TBD markers is fine.
- If the missing pieces are "scope decisions that haven't been made" (e.g., is feature X in or out?) → interview, because filling these in requires actual product judgement.

When in doubt, interview. A short dialog is better than a confident draft built on guesses.

## Independent of this check: cross-story invariants

This check measures the story's internal completeness. It does **not** measure whether the story's preconditions are actually maintained by other stories.

Even a story that is clear on all six points can sit on an unenforced invariant. Example: BE-2070 (Archive section in the admin tool) defined "every archived item has `enabled = false`" — this looked clean as an AC. But the invariant was only enforced for vouchers (via BE-2078), not for campaigns. BE-2070 would have shipped with a half-broken invariant.

**Always run the cross-story invariant check (`SKILL.md`) when the story references conditions defined elsewhere — regardless of this check's result.** It is not one of the six points; it's an independent structural check.

When the check uncovers a missing partner story, this is **not** a reason to call the current story incomplete. The current story is structurally fine. The fix is a new partner story, not edits to the current one. See `SKILL.md`, step 2, for the procedure.
