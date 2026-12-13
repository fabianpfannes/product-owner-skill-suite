# Lessons learned: miro-discovery-template

How this skill's rules came about: what real use showed, and the adjustment each observation led to. Every adjustment is already part of the skill's instructions, so this file is history for maintainers; it isn't shipped with the plugin. Users record their own lessons in their settings file (section 8, Lessons).

## Entry format

Each entry has three parts:
1. **Trigger** — date and Epic key (e.g. `2026-07 / EPIC-131`) or the kind of situation
2. **Observation** — what happened that the skill didn't quite handle
3. **Adjustment** — how the skill should change

If the adjustment requires changing a reference file or SKILL.md, do that too — don't just note it here.

The entries below were learned while the skill was built and used with real teams. They are written as general patterns; the examples use the fictional company *Acme Bookings* (a travel-booking product).

---

## Baseline (from analysing existing boards)

### Implicit colour coding was the biggest pain

**Observation:** Boards built without a standard used colour informally: red sometimes meant "decided / not needed", violet sometimes "open question", a light colour sometimes "this team". `epic-synthesizer` had to use heuristics at Medium confidence at best.

**Adjustment:** An explicit standard of 4 meaning colours plus one colour per team (`color-standard.md`, team colours in the settings). Every new board MUST carry a visible Legend frame so the standard documents itself. Old boards without a legend still need heuristic extraction.

### Decision attribution was always weak

**Observation:** Decisions read from boards had no author or date, so the synthesizer marked most of them "Medium — no transcript".

**Adjustment:** The "What + By" minimum content for 🟢 Decision stickies, and the Decisions frame's how-to card asks for "What - By - Date". Adoption depends on team discipline — the skill can prompt but not enforce.

### Large Epics add frames of their own

**Observation:** A large Epic's board had well over a hundred items across many ad-hoc frames (Emails, Campaigns, Voucher Flow, Editor, …) beyond the standard frames.

**Adjustment:** The standard frames are the *minimum*, not the maximum. Custom frames are added without moving the standard ones: the flow row, the harvest row and the legend keep their positions and names, so the synthesizer can still find them.

---

## Patterns learned in use

### Describe the visual template, not just the frame names

**Observation:** A board built from an early version of the skill came out as a flat wall of stickies. The skill described frame names, sizes and starter-sticky text, but not the visual template that made the hand-built boards usable in a live session.

**Adjustment:** `frame-structure.md` encodes the full scaffold: per frame a coloured banner, subtitle, "How to use this frame" card and framing question at fixed positions; phase-coded banner colours; a board-level title block; exact strings. The scaffold is required, not decoration.

### Use exact Miro colour names

**Observation:** The colour standard once listed near shades (`dark_blue`, `yellow`, `pink`) instead of the names actually used on the legend (`blue`, `light_yellow`, `light_pink`). Stickies built from it didn't match the legend.

**Adjustment:** Team colours are exact Miro names, kept in the settings and copied verbatim; the settings list the valid names.

### `layout_create` drops items with non-ASCII punctuation

**Observation:** The bulk `layout_create` call returned HTTP 400 and silently dropped every item whose content contained an em-dash (—), an en-dash (–) or a pre-encoded entity (`&amp;`, `&lt;`). 20 of 47 items failed on a first pass; re-sending with ASCII-only content (hyphens, "and", "below") succeeded.

**Adjustment:** A hard constraint in `frame-structure.md` and `color-standard.md`: validate content is ASCII before sending, re-send only failed items, and never report full success when items failed.

### Pre-filled from the Epic: the current frame set

**Observation:** The first scaffold was a blank facilitation board with six flow frames (Start / Why / What / Product / Implementation / Integration). For Epics whose scope was already partly settled, teams wanted to walk into the session with the Epic's current state on the board, and the six-frame flow had overlapping frames.

**Adjustment:** The current standard:
- **5 flow frames:** Start / Why? / Requirements / Implementation Steps / Alignment ("What?" became Requirements, Product + Implementation became Implementation Steps, Integration became Alignment).
- **3 harvest frames:** Decisions / Open Questions / **Next Steps** (empty at creation, filled at session close).
- **Pre-fill is the default:** Why ← the Epic's Why, Requirements ← its ACs, Implementation Steps ← Cross-Team, Decisions and Open Questions ← those sections. This is the `epic-synthesizer` extraction contract in reverse; the two skills change together.
- **Requirements and Implementation Steps are text blocks, not stickies.** Stickies are for the harvest frames and anything the team adds live.
- **Alignment is a fixed 6-item readiness checklist,** the same on every board.
- **No flow connectors and no "Start here" pointer.**
- **Illustrations** can't be placed through the API; they are an optional manual step.

### Implementation Steps is a bullet list, not stickies

**Observation:** Implementation Steps was seeded as one team-coloured sticky per Cross-Team action. In use, a wall of ~9 stickies was harder to scan than the Requirements frame's bullet list, and the team colour duplicated what the grouping already said.

**Adjustment:** Implementation Steps pre-fills as **one bullet list grouped by owning team** (team name as top-level bullet, one action per sub-bullet), mirroring Requirements. Room to add live stickies stays.

### The Miro connector changed its tools, and the Start cards never fitted

**Observation:** A live build found that the connector no longer offered `layout_create`; the board was built with `canvas_create_from_svg` instead, and all 71 items landed. The same run found that the Start frame's two cards (each 683.59 wide, side by side) can't fit a 1200 px frame. Separately, Miro's free plan made the user's oldest board view-only when the new one was created, which the user learned only afterwards.

**Adjustment:** Tool steps name both generations of Miro tools and tell the skill to use whichever the connector offers. The Start cards are 520 wide with fixed centres. The build question mentions the free-plan board limit.

### Team colours belonged to names, not positions

**Observation:** Each team had its own emoji and colour in the settings, and the templates showed fixed pairs like "🔵 Backend". For an Epic owned by teams the settings didn't list, the skill had to make up colours. Teams are renamed, added and cut differently all the time.

**Adjustment:** A team has a number, and the number decides its colour, from one list in the shared rules that all four skills use. A renamed team keeps its number; a new one gets the lowest free number; a team only the Epic names gets the next free one for that board.
