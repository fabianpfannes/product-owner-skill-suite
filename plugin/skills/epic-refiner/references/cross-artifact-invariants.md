# Cross-Artifact Invariant Check

When the Epic being refined references conditions, constraints, or states defined or maintained by other Epics or stories, this procedure verifies that those invariants are actually enforced from the other side.

This is the Epic-level counterpart to `story-refiner`'s cross-story invariant check. The principle is identical; the granularity is bigger.

## When this check applies

Run this when the Epic description (in any section) implies that something is true that depends on work happening elsewhere. Common patterns:

- "All linked items must..." — implies enforcement somewhere
- "Every X is automatically..." — implies an enforcement story exists
- "Stakeholders can rely on..." — implies a contract
- "Once Y completes, Z..." — implies a sequencing dependency
- References to invariants explicitly named in another Epic or story

If none of these patterns appear, skip this step.

## Procedure

1. **Name the invariant explicitly.** Write it out in plain language as a testable claim. Example: "Every archived voucher has `enabled = false` and a 'valid to' date in the past."

2. **Identify partner artifacts responsible for maintaining it** on each side — per entity type, per operation, per state, per team. List them by Epic key + story key where known.

3. **Read each partner artifact's ACs and Decisions, not just its title.** Verify that the invariant is actually enforced from that side. Use `getJiraIssue` for each candidate.

4. **If a partner artifact is missing**, surface this as a structural gap. Recommend creating a new partner story (or in larger cases, a new partner Epic). Don't expand the current Epic's scope to cover the gap — keep the structural separation.

5. **If a partner artifact exists but doesn't enforce the invariant**, raise it as an Open Question on the current Epic OR recommend a follow-up edit to the partner artifact. Don't silently assume the partner is "close enough".

## Example (fictional): a loyalty Epic's coverage claim

The canonical case at story level is an archive section whose invariant held for one entity type and not another (see `story-refiner`). The same pattern applies at Epic level: if an Epic defines an invariant (e.g., a loyalty Epic claims "every discount type accepts reusable voucher codes") and only some discount types' stories implement this, the Epic ships with a broken invariant.

The check would have:

1. Named the invariant: "Every discount type accepts reusable voucher codes."
2. Identified partner stories: one per discount type (percentage, fixed amount, free night, etc.).
3. Read each story's ACs.
4. Found that the "free night" stories didn't include code-reuse handling.
5. Recommended either a new story to add code reuse for free-night discounts, OR narrowing the Epic's ACs so they no longer claim free-night coverage — recording that narrowing as a Decision with its decider and date.

## Why this check goes in the Epic Refiner, not just the Story Refiner

At story level, the check catches missing partner stories. At Epic level, the check catches a different failure mode: **Epics that claim broader coverage than their realized scope (child stories) actually delivers.** This happens when an Epic's What/Scope section was written aspirationally early in Discovery and never reconciled with the stories that got created.

When refining an existing Epic, this check often reveals that the Epic's claims are broader than its child stories support. The fix is either to add new stories (if the broader claim is correct), or to narrow the Epic's claims (if the realized scope is the truth).

## Output of the check

Document the check explicitly in the refinement output:

> **Invariant check:** Epic claims [invariant X]. Verified [partner story/Epic Y] enforces this for [entity type A]. ⚠️ No partner found for [entity type B] — recommend creating partner story OR narrowing Epic scope.

If the check passes cleanly, no need to mention it in the output — silent success is fine. Only surface when there's a gap to address.

## When this check uncovers a multi-Epic problem

Sometimes the check reveals that the gap isn't a missing story but a missing *Epic* — e.g., the invariant requires work in a domain (a different team's backend) that has no Epic dedicated to it yet. In that case:

- Don't try to handle it inside the current Epic
- Surface as: "This invariant requires work in [domain Z] that has no Epic. Recommend creating a new Epic in [team's project] to track this."
- The user can then invoke this skill again in Create mode to set up the new Epic
