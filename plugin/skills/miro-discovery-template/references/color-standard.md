# Color Standard

The complete color standard for Miro discovery boards. 4 meaning colors + one color per team (by team number; shared rules, section 8). Visible legend on every board.

## Meaning Colors (what is this sticky?)

| Color | Symbol | Meaning | When to use |
|-------|--------|---------|-------------|
| `green` | 🟢 | **Decision** | A settled outcome. Format: "What was decided + By whom" |
| `red` | 🔴 | **To-be-clarified** | An open question waiting for an answer |
| `violet` | 🟣 | **Risk / Watch out** | Identified risk or warning signal. Not yet a decision or question — needs awareness first |
| `gray` | ⚫ | **Note / Context** | Neutral information without immediate action — definitions, references, background |

**Why these 4 and not more:** Each color has a distinct role. Adding more dilutes the meaning. If a sticky doesn't fit one of these, it probably doesn't belong on the board.

## Team Colors (who owns this?)

A team's colour comes from its number in the settings (section 2), not from its name: team 1 is `blue`, team 2 `orange`, and so on. The full list and the rules for new, renamed and unlisted teams are in the shared rules (section 8, Team colours).

Use the **exact Miro colour names** from that list: a near shade (`yellow` for `light_yellow`, `pink` for `light_pink`) is another team's colour or doesn't match the legend.

## Structural / scaffold colors (SHAPE and TEXT, not stickies)

The board scaffold uses a fixed palette beyond the sticky colors. These are hex fills on SHAPE/TEXT elements. They are the default look; change them here if you want the board to match your brand (keep the meaning and team colours unchanged):

| Element | Hex | Notes |
|---------|-----|-------|
| Banner — Start | `#888780` | gray phase |
| Banner — Why? / Requirements | `#2d9bf0` | blue phase |
| Banner — Implementation Steps | `#7f77dd` | violet phase |
| Banner — Alignment | `#1d9e75` | green phase |
| Banner — harvest frames (Decisions / Open Questions / Next Steps) | `#5f5e5a` | dark gray |
| Banner text | `#ffffff` | white, 40pt plex_sans |
| Subtitle text | `#5f5e5a` | gray, 18pt open_sans |
| How-to card fill | `#f1efe8` | beige, 18pt plex_sans, `#444441` text |
| Framing question text | `#1a1a1a` | near-black, 24pt open_sans |
| Dropzone border | `#b4b2a9` | dashed, transparent fill, `#888780` label text |
| Flow connector | `#5f5e5a` | straight, arrow end-cap |
| Start-pointer text | `#185fa5` | blue, 28pt open_sans |

Exact positions and the per-frame template are in `frame-structure.md`.

## CRITICAL: ASCII-only content

Miro's bulk build tools (confirmed for `layout_create`) fail an item with **HTTP 400** if its content contains em-dashes (—), en-dashes (–), or pre-encoded HTML entities (`&amp;`, `&lt;`). Use ASCII throughout: `-` not `—`/`–`, "and" not `&`, "below" not `<`, plain `'` for apostrophes. This silently drops items from the batch. Always validate content is ASCII before sending.

Two patterns:

**Pattern A: Meaning is the priority.** Use the meaning color (🟢/🔴/🟣/⚫) as the sticky background. If team ownership matters, mention it in the text: `"🟢 Decision: Backend confirms the VoucherRedeemed payload structure / By Backend lead + Platform lead"`. Recommended for harvested content in the Decisions and Open Questions frames.

**Pattern B: Team is the priority.** Use the team color as the sticky background. If meaning matters, add a small marker symbol in the text: `"🔵 Backend - extend the VoucherRedeemed payload ❓"` (the ❓ indicates open). Recommended for team-owned stickies the group adds live (e.g. extra implementation steps beyond the pre-filled list).

**Choose one pattern per frame**, not per sticky, so the visual logic stays consistent.

## Sticky content conventions

### For Decision stickies (🟢)

**Minimum content (required):**
- What was decided (one sentence)
- By whom

Example: `🟢 Decision: We use the campaign ID, not the code name, as identity key. By: PO + Backend lead (2026-04-15).`

The "by whom" requirement is what makes Decision stickies extractable later. Without an attribution, the synthesizer can't tell a real decision from a casual remark.

**Optional but valuable:**
- When (Discovery session date, or specific meeting/Slack thread)
- Source link (Slack permalink, meeting recording, etc.)

### For To-be-clarified stickies (🔴)

**Minimum content:**
- The question itself, phrased as a question
- Suggested owner (who can answer this)

Example: `🔴 How should the early-booking discount be calculated? Owner: Pricing lead / Finance`

### For Risk stickies (🟣)

**Minimum content:**
- The risk in one sentence
- Why it matters

Example: `🟣 If BE-2214 slips, WEB-880 in sprint Web 41 will be blocked. Affects the June 21 delivery window.`

### For Note stickies (⚫)

**No required structure** — they're context. But keep them short. If a Note gets long, it might be a Decision or Risk in disguise.

## The Legend Frame content

The Color Legend frame (frame 9) should contain a small cluster of example stickies — one per color — with a label. Layout suggestion:

```
+-----------------------------+
|  Color Legend               |
|                             |
|  🟢 [green sticky]          |
|  "Decision: What + By"      |
|                             |
|  🔴 [red sticky]            |
|  "To be clarified + Owner"  |
|                             |
|  🟣 [violet sticky]         |
|  "Risk + Impact"            |
|                             |
|  ⚫ [gray sticky]           |
|  "Note / Context"           |
|                             |
|  --- Teams ---              |
|                             |
|  🔵 [Team 1]                |
|  🟠 [Team 2]                |
|  🟡 [Team 3]                |
|  🩷 [Team 4]                |
|  (one row per team in the   |
|   settings, section 2)      |
|                             |
+-----------------------------+
```

Each emoji corresponds to a real Miro sticky in the legend cluster — so the user can see the actual color, not just the emoji name.

## Migration from old conventions

Teams often use colour informally before adopting a standard — some boards use red = decision (the opposite of this standard). When opening an old board, do NOT assume the new standard applies. Look for a Legend frame first. If absent, fall back to context (sticky text content) to infer meaning.

The `epic-synthesizer` skill is aware of this distinction and uses heuristics for legend-less boards. New boards from this skill will always have the legend, so synthesizer confidence will be high.
