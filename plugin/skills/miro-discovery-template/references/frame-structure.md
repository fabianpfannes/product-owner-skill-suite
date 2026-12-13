# Frame Structure

The discovery board is a **facilitation scaffold prefilled from the Epic**. Every frame carries the same internal visual template (banner, subtitle, "how to use" card, framing question) plus frame-specific content. Where the Epic already has content, the matching frame is **pre-filled** from it so the team walks into the session with context, not a blank canvas. This file is the reference — match it exactly.

## Frames at a glance

**5 flow frames** (left to right) + **3 harvest frames** (row below) + **Color Legend** (top-right).

Flow: `1 Start` -> `2 Why?` -> `3 Requirements` -> `4 Implementation Steps` -> `5 Alignment`.
Harvest: `Decisions` · `Open Questions` · `Next Steps`.

Each flow frame maps to an Epic section (this is also the `epic-synthesizer` extraction contract):

| Frame | Pre-filled from Epic section | Rendered as |
|-------|------------------------------|-------------|
| 2 Why? | Why / Customer & Business Value | one TEXT block (Customer outcome / Business outcome) |
| 3 Requirements | Acceptance Criteria | one rich-text bullet list of the ACs (NOT stickies) |
| 4 Implementation Steps | Cross-Team | one rich-text bullet list grouped by owning team (team as top-level bullet, one action per sub-bullet; with feature teams grouped by slice, other teams' dependencies as their own group) — NOT stickies |
| Decisions (harvest) | Decisions | green stickies |
| Open Questions (harvest) | Open Questions | red stickies |

`1 Start`, `5 Alignment`, `Next Steps`, and the legend are **fixed scaffold** — not pre-filled from the Epic.

## Board-level layout (coordinates)

Board-absolute coordinates; board center is (0,0).

**Flow — 5 frames, 1200x900, at y=0, centers spaced 1350 apart:**

| # | Frame | Center x | Banner fill |
|---|-------|----------|-------------|
| 1 | Start | -3375 | gray `#888780` |
| 2 | Why? | -2025 | blue `#2d9bf0` |
| 3 | Requirements | -675 | blue `#2d9bf0` |
| 4 | Implementation Steps | 675 | violet `#7f77dd` |
| 5 | Alignment | 2025 | green `#1d9e75` |

**Harvest row — 3 frames, 1500x900, at y=1232, under the flow:**

| Frame | Center x | Banner fill |
|-------|----------|-------------|
| Decisions | -2525 | dark gray `#5f5e5a` |
| Open Questions | -825 | dark gray `#5f5e5a` |
| Next Steps | 875 | dark gray `#5f5e5a` |

**Color Legend — approx 1285x900, top-right at x=3418 y=0** (right of the flow).

**Title block** (board-level TEXT, not in any frame):
- Board title: `TEXT x=0 y=-720 w=2600` 52pt open_sans `#1a1a1a` center. Content: `Discovery - <Epic Title> (<KEY>)`
- Subtitle: `TEXT x=0 y=-640 w=2600` 26pt open_sans center. Content: `Follow frames 1 to 5 - decisions and open questions move to the harvest below`

(No flow connectors and no "Start here" pointer in the current standard.)

## Per-frame internal template

Every flow frame contains this scaffold at these **exact** parent-relative coordinates (frame top-left = 0,0):

1. **Banner** — `SHAPE x=600 y=85 w=1120 h=120 type=round_rectangle fill=<phase color> fill_opacity=1.0 color=#ffffff font=plex_sans size=40 align=center valign=middle border_opacity=0.0` — content `<N> - <Frame Name>` (e.g. `2 - Why?`).
2. **Subtitle** — `TEXT x=600 y=180 w=1060 color=#5f5e5a font=open_sans size=18 align=center`.
3. **How-to card** — `SHAPE x=600 y=300 w=1080 h=130 type=rectangle fill=#f1efe8 fill_opacity=1.0 color=#444441 font=plex_sans size=18 align=left valign=middle border_opacity=0.0` — content `<p>How to use this frame - approx N min</p><p><instruction></p>`.
4. **Framing question** — `TEXT x=600 y=425 w=1040 color=#1a1a1a font=open_sans size=24 align=center`.
5. **Frame-specific content** (text block / stickies / checklist — see below), plus an **illustration** (see "Illustrations").

### Per-frame content (exact strings)

- **1 Start** (gray banner) — subtitle `Welcome and setup - how this discovery runs`. No question. Two beige cards side by side, top-aligned: each `w=520`, with 60 px margins and a 40 px gap, so their frame-relative centres are x=320 and x=880 (two wider cards don't fit the 1200 px frame and overlap):
  - Agenda card (`h=250`): `<p><strong>Agenda - approx 60 min</strong></p><p></p><p>1 Why</p><p>2 Requirements</p><p>3 Implementation Steps</p><p>4 Alignment</p><p></p><p>Then: harvest Decisions, Open Questions, Next Steps.</p>`
  - Ground-rules card (`h=220`): `<p><strong>Ground rules</strong></p><p></p><p>One observation per sticky.</p><p>Colours follow the legend (top-right).</p>`
- **2 Why?** (blue banner) — subtitle `Understand the problem - for whom and why`; how-to `How to use this frame - approx 15 min` / `Collect concrete pain points from the customer and the business view. No solutions yet.`; question `What problem are we solving - for the customer and for the business?`; content = TEXT block (`x=426 y=575 w=773` 18pt left) pre-filled from the Epic Why: `Customer outcome: <...>` blank line `Business outcome: <...>`.
- **3 Requirements** (blue banner) — subtitle `Outline the solution - capabilities, not implementation`; how-to `How to use this frame - approx 15 min` / `Capabilities that deliver the outcome. Outcomes over features.`; question `Which capabilities solve the problem from Why?`; content = ONE rich-text bullet list (`TEXT x=446 y=673 w=773` 18pt left) = the Epic's ACs verbatim, `AC)` prefixes, sub-points indented. NOT stickies.
- **4 Implementation Steps** (violet banner) — subtitle `Break the solution into build steps - per team`; how-to `How to use this frame - approx 20 min` / `One bullet per action, grouped by team. Refined live.`; question `What has to be built, and who owns each step?`; content = ONE rich-text bullet list (`TEXT x=446 y=673 w=773` 18pt left) grouped by owning team — team name as the top-level bullet, one action per indented sub-bullet — seeded from the Epic Cross-Team section. Mirrors the Requirements frame format (NOT stickies). Team ownership is shown by the grouping/label, not sticky colour. Leave room for the team to add stickies live if they want.
- **5 Alignment** (green banner) — subtitle `Confirm we are ready to build`; how-to `How to use this frame - closing round` / `Tick each item together before leaving the session.`; question `How do we build it - and where does the work sit per team?` (optional — the checklist is the substance); content = FIXED 6-item checklist: a `TEXT x=577 y=663 w=779` 30pt left with the six lines below, and six square checkbox `SHAPE`s (`w=35 h=37 type=rectangle fill_opacity=0.0 border_color=#1a1a1a`) down the left at x=152, y approx 559 / 603 / 648 / 693 / 737 / 781:
  1. `Do we have a shared understanding?`
  2. `Is the scope clear?`
  3. `Are the design requirements clear?`
  4. `Are all dependencies known?`
  5. `Do we need a slack channel?`
  6. `Do we need regular check-ins?`

### Harvest frame template (Decisions, Open Questions, Next Steps)

Banner (`x=750 y=85 w=1420 h=120`, dark gray `#5f5e5a`) + subtitle (`x=750 y=180 w=1360`) + how-to card (`x=750 y=290 w=1380 h=110`) + content stickies + (for Open Questions / Next Steps) a wide dashed dropzone (`x=750 y=790 w=1360 h=150`).

- **Decisions** — subtitle `What did we decide?`; how-to `Harvest - ongoing. Format: What - By - Date. These are settled going into the session.`; content = green stickies (`w=248`) pre-filled from the Epic Decisions.
- **Open Questions** — subtitle `What is still open - and who clears it?`; how-to `Harvest - ongoing. Owner and B/D per question. B = Business, D = Dev/Design.`; content = red stickies pre-filled from the Epic Open Questions; dropzone label `New open questions from the session land here - red`.
- **Next Steps** (fixed scaffold, empty at creation) — subtitle `What happens after this session?`; how-to `Harvest - closing. Concrete follow-ups, each with an owner.`; content = none at creation; dropzone label `Follow-ups from the session land here`.

### Legend frame (approx 1285x900, top-right)

Two columns. Header TEXT `Meaning` (x=272 y=64) and `Team` (x=926 y=64), 30pt open_sans bold. Meaning column (x=272): green `Decision` y=195, red `To-be-clarified` y=388, violet `Risk` y=581, gray `Note` y=774 — all `w=190 shape=square`. Team column (x=926): one square per team from the settings (section 2), plus any other team the Epic's Cross-Team section names, in number order, each in the colour of its number (shared rules, section 8) and labelled with the team name, at y=195 / 388 / 581 / 774. For more than four teams, continue every 193 down and grow the legend frame's height to fit.

## Illustrations (optional manual step — API cannot place them)

A flow frame can carry a small vector illustration in its lower area. The bulk build tool (e.g. `layout_create`) **cannot reliably create or place images** — on read they appear as "skipped unsupported items". Do NOT attempt to add them via DSL. If the settings name an illustration set (section 6), tell the user after building: "You can add one illustration per flow frame from [the set named in the settings]." If none is configured, say nothing about illustrations. Never a blocker.

## CRITICAL: content character constraints (build-tool fragility)

Miro's bulk build tools (confirmed for `layout_create`) return **HTTP 400 and silently fails the item** for content containing em-dashes (—), en-dashes (–), or pre-encoded HTML entities (`&amp;`, `&lt;`). Use **ASCII only** in all content strings: hyphen `-` not em/en-dash, "and" not `&`, "below" not `<`, plain `'` for apostrophes. In practice, ASCII-only content has built boards of 70+ objects with zero failures. Note: text the user types directly in the Miro UI may contain dashes — that is fine; the constraint applies only to programmatic creation. Validate ASCII before sending.

## Build order (Mode A)

The build tool is `layout_create` on older Miro connectors and `canvas_create_from_svg` on newer ones; the order and the content are the same.

1. `board_create` -> get URL.
2. First build call: all 9 frames (5 flow + 3 harvest + legend) + board-level title block TEXT.
3. Second build call: per-frame interiors (banner, subtitle, how-to, question, and frame-specific content) — target each frame by its URL via `parent=`. Batch by frame group if a single call is too large.
4. Third build call: legend contents.
5. If any batch reports failures, re-send only the failed items (check for non-ASCII first). Never report full success when items failed.

Frames first, then children — the DSL requires parents to exist before children when targeting by URL across calls.

## Naming conventions

- Frame titles in English, exact names above (the synthesizer matches on them).
- No emojis in frame titles (Miro truncates them oddly).
- Board name: `<KEY> <Epic Title>`.

## Pre-fill vs. live input

The board is pre-filled from the Epic wherever a mapping exists (Why, Requirements, Implementation Steps, Decisions, Open Questions — see the table at top). This is the default now, not an adaptation: the team should see the current state of the Epic when the session starts. Frames without an Epic mapping (Start, Alignment, Next Steps) are fixed scaffold. During the session the team refines everything — adds Implementation-Steps actions, moves resolved Open Questions into Decisions, fills Next Steps. After the session, results feed back into the Epic (a separate `epic-refiner` task). If an Epic section is empty, render the frame scaffold with an empty content area rather than inventing content.
