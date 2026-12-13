# Update Mode Workflow

When Step 0 determines that a synthesis page already exists for this Epic, the skill enters Update mode instead of Create mode. The goal: produce a diff against the existing synthesis rather than regenerating everything from scratch.

## Design principles

1. **Smart-Skip:** Before doing any work, check if anything actually changed. If nothing changed, say so and stop. Don't produce an empty diff.
2. **Item-level diff for tables, section-level diff for prose.** Tables (Stories Live Status, Sprint Health, Decisions Log, Open Questions) get granular item changes. Prose sections (TL;DR, Why, Acceptance Criteria) get section-level "changed / unchanged" markers.
3. **Section-specific overwrite rules.** Auto-generated sections (Stories, Sprint Health) are always overwritten from live data. Human-authored sections (TL;DR, Why, Acceptance Criteria) preserve manual edits and warn on drift.
4. **One confirmation per update.** Don't ask per-section. Show the full diff, ask once: "Push this update to Confluence?"

## Update workflow steps

### U1: Load the existing synthesis from Confluence

Use `getConfluencePage` with the page ID or URL found in Step 0. Request `contentFormat=markdown` to get the current synthesis as Markdown.

Parse the `Last synthesis update` timestamp from the header. This is the cutoff for change detection.

If the page can't be loaded (deleted, permissions changed), inform the user and offer to switch to Create mode.

### U2: Load current state from all sources (same as Create mode Steps 1-5)

Run the same data-gathering steps as Create mode:
- Read the Epic (Step 1)
- Read child Stories with Sprint info (Step 2)
- Read Miro board (Step 3)
- Read Slack — but **only messages newer than the `Last synthesis update` timestamp** (Step 4, Update variant)
- Extract Figma/Confluence links (Step 5)

The key difference from Create mode: Slack reading uses the timestamp as a cutoff. Everything before that date was already captured in the existing synthesis.

### U3: Smart-Skip check — has anything actually changed?

Before generating a diff, check for changes across these dimensions:

| Dimension | How to check | Signal |
|-----------|-------------|--------|
| Stories | Compare child story keys, statuses, sprints from U2 vs. the Stories table in the existing synthesis | Any status change, sprint change, new story, or removed story |
| Decisions | Compare Decisions Log in existing synthesis vs. new decisions found in Slack/Miro since cutoff | Any new decision, changed wording, or retracted decision |
| Open Questions | Compare Open Questions in existing synthesis vs. new questions or resolved questions since cutoff | Any new question, resolved question, or changed owner |
| Cross-Team Flow | Compare team assignments and dependencies vs. existing Mermaid diagram | New team added, dependency changed, story key status change in diagram |
| Acceptance Criteria | Compare the Epic's Acceptance Criteria (and Examples, if any) vs. the existing synthesis's | Epic description was edited since last synthesis |
| Miro board | Check if Miro board has new stickies or changed stickies since last read | Board modified_at timestamp vs. synthesis timestamp |

**If no changes detected across all dimensions:** Report to the user: "Checked all sources — no changes since [last update date]. The synthesis is current." End the workflow.

**If changes detected:** Proceed to U4.

### U4: Generate the new synthesis (full)

Run the same synthesis logic as Create mode Step 6 — produce a complete, fresh Markdown synthesis from current data. The synthesis is generated fresh, not patched incrementally, because incremental patching introduces drift risk.

Update the `Last synthesis update` timestamp in the header to today's date. Build the header and every section from `template.md`, not from the old page: a formatting fix in the template (such as the separated header lines) reaches existing pages only this way.

### U5: Produce the diff

Compare the new synthesis (U4) against the existing synthesis (U1). The diff has two levels of granularity:

#### Auto-generated sections (always overwrite)

These sections are derived entirely from live data. Manual edits to them are not preserved — they are overwritten silently because they would become stale immediately.

- **Stories — Live Status** (all per-team tables)
- **Sprint Health — what to watch**
- **Cross-Team Flow** (Mermaid diagram + per-team ownership blocks + Critical Handoffs)
- **Progress at a glance** stats

For these sections, show an **item-level diff**:

```
Stories — Live Status:
  + BE-2230 (new story, unassigned, Sprint: Osprey)
  ~ BE-2213: Status changed In Progress → Done (completed in Kestrel)
  ~ PLAT-3310: Sprint changed Refinement → Eiger (5 Jun – 19 Jun) — finally scheduled!
  - BE-2215: Removed (was cancelled)

Sprint Health:
  - Removed: "PLAT-3310 in Refinement since Aug 2025" (resolved — now in active sprint)
  + Added: "BE-2230 new and unassigned in Osprey — needs owner"
```

#### Human-authored sections (preserve edits, warn on drift)

These sections contain judgment and prose that may have been manually edited since the last synthesis. Don't overwrite blindly.

- **TL;DR**
- **Why / Customer & Business Value**
- **Acceptance Criteria**
- **Examples · Configuration Combinations** (if present)
- **Discovery Artifacts**

For each of these, compare the existing synthesis text with what the current sources would produce:

- **No change:** Mark as "Unchanged" in the diff. Don't show content.
- **Source changed but synthesis was not manually edited:** Propose the update. Show section-level before/after.
- **Source changed AND synthesis was manually edited (drift):** Warn the user: "This section was manually edited in Confluence AND the source data changed. Here's what the source says now vs. what Confluence has. Which version should we keep?" Present both versions. Don't auto-resolve.
- **Synthesis was manually edited but source didn't change:** Preserve the manual edit. Note in the diff: "Manual edit preserved — source unchanged."

#### Mixed sections (some auto, some human)

- **Decisions Log:** New decisions from Slack/Miro since cutoff are appended. Existing decisions are preserved unless contradicted by new evidence. If a decision was manually edited in Confluence and the source hasn't changed, preserve the edit.
- **Open Questions:** New questions appended, resolved questions marked. Same drift rules as Decisions.

### U6: Present the diff

Present the diff to the user in one structured message:

```
Synthesis update for EPIC-112 (last updated: [old date] → [today])

Changes found in [N] sections:

**Auto-updated (from live data):**
- Stories: [summary of changes]
- Sprint Health: [summary]
- Cross-Team Flow: [diagram changed / unchanged]

**Source-driven updates (proposed):**
- Decisions Log: [N new decisions added]
- Open Questions: [N resolved, M new]

**Unchanged sections:** TL;DR, Why, Acceptance Criteria, Discovery Artifacts

**Drift detected:** [if any — list sections with manual edits that conflict with source changes]

[Full updated synthesis below]

---
[complete new Markdown synthesis]
---

Push this update to Confluence?
```

### U7: Push (when confirmed)

When the user confirms:

1. Use `updateConfluencePage` with `contentFormat=markdown` and the full updated synthesis.
2. Verify by reading the page back.
3. Confirm with URL and version number.

If the user only wants to resolve drift first, enter a brief dialog per conflicting section, then re-present the diff.

## Detecting drift: how to tell if a section was manually edited

Compare the existing Confluence content with what the *previous* synthesis run would have produced. Since we don't store the previous synthesis output separately, use heuristics:

1. **Structural markers** — If the section follows the template structure exactly (same headings, same table columns, same footer), it was likely auto-generated. If it has extra paragraphs, different formatting, or added content, it was likely edited.

2. **Timestamp mismatch** — If the Confluence page's `lastModified` date is significantly later than the `Last synthesis update` date in the header, someone edited the page between synthesis runs.

3. **Content comparison** — Generate what the section *would* look like from current sources. If the existing text is close but not identical, and the source hasn't changed since the last synthesis, it was a manual edit.

When in doubt, treat as drift and warn. False-positive warnings are cheap; silently overwriting human work is expensive.

## Edge cases

**Synthesis page was deleted since last run.** Inform the user. Offer to re-create (switch to Create mode).

**Epic was closed / moved to Done since last synthesis.** Still run the update — a final synthesis of a completed Epic is valuable as an archival record. Note in Sprint Health that the Epic is completed.

**New child stories were created AND old ones were cancelled.** Both changes should appear in the item-level diff. Cancelled stories with strikethrough in the existing synthesis stay as-is; newly cancelled stories get the strikethrough treatment.

**The Miro board was restructured (frames renamed/reordered).** The synthesizer's Miro extraction may produce different results. Treat this as a source change in the Cross-Team Flow and Decisions sections. Warn if decisions that were previously extracted are no longer findable.

---

## Locating Epic sections

Epic headings carry no section numbers (see `epic-refiner`'s format contract), and conditional
sections may be absent. Find the Epic's **Assets & Discovery Artifacts** section — and any other Epic
section — by its heading text, never by position or number. This synthesis page's own section numbers are unaffected: it is a fixed full-page template
where every section always exists.
