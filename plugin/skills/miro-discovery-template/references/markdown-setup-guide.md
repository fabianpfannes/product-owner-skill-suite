# Mode B: Manual Setup Guide (Markdown)

When the user prefers to build the board by hand (or the Miro API is unavailable), produce a Markdown checklist based on this template. Fill in the Epic-derived content (Why, ACs, Cross-Team actions, Decisions, Open Questions) from the actual Epic before handing it over.

---

## Step 1: Create the board

- Name: per the board naming convention in the settings, section 6 (e.g. `EPIC-150 <Epic Title>`)
- Open a blank board.

## Step 2: Lay out the 9 standard frames

5 flow frames (left to right), 3 harvest frames (row below), 1 legend (top-right). Flow frames 1200x900; harvest frames 1500x900; legend approx 1285x900.

| # | Frame | Position | Banner colour |
|---|-------|----------|---------------|
| 1 | Start | far left | gray |
| 2 | Why? | right of Start | blue |
| 3 | Requirements | right of Why? | blue |
| 4 | Implementation Steps | right of Requirements | violet |
| 5 | Alignment | right of Implementation Steps | green |
| - | Decisions | harvest row, left | dark gray |
| - | Open Questions | harvest row, middle | dark gray |
| - | Next Steps | harvest row, right | dark gray |
| - | Color Legend | top-right | (white frame) |

Use the **exact frame titles** above (English). This matters because `epic-synthesizer` matches frames by name.

Each flow frame gets: a coloured banner (`N - Name`), a one-line subtitle, a beige "How to use this frame" card, and a framing question. Copy the exact strings from `frame-structure.md` into the guide (a table of frame / subtitle / how-to / question works well): the person following the guide doesn't have that file. Include the Start frame's two cards.

## Step 3: Place the color legend

Two columns in the legend frame. Meaning: green Decision / red To-be-clarified / violet Risk / gray Note. Team: one square per team from the settings (section 2), in the colour of its number (shared rules, section 8), labelled with the team name.

## Step 4: Pre-fill frames from the Epic

Unlike the old "starter prompts" approach, frames are now pre-filled from the Epic:

- **Frame 2 Why?** — paste the Epic's Customer outcome and Business outcome as one text block.
- **Frame 3 Requirements** — paste the Epic's Acceptance Criteria as one bullet list (AC) prefixes). Not stickies.
- **Frame 4 Implementation Steps** — a bullet list grouped by owning team (team as top-level bullet, one action per sub-bullet), derived from the Epic's Cross-Team section. NOT stickies.
- **Decisions** — one green sticky per settled decision from the Epic.
- **Open Questions** — one red sticky per open question from the Epic.
- **Start / Alignment / Next Steps** — fixed scaffold, no Epic content. Alignment carries the fixed 6-item readiness checklist (see `frame-structure.md`).

## Step 5: Add illustrations (optional)

Only if the settings name an illustration set (section 6): add one vector illustration per flow frame from it. Purely visual; leave this step out of the guide otherwise.

## Verification checklist

- [ ] 9 frames present, named correctly, in order
- [ ] Legend shows the 4 meaning colours and one colour per team
- [ ] Why / Requirements / Implementation Steps / Decisions / Open Questions pre-filled from the Epic
- [ ] Alignment has the fixed 6-item checklist
- [ ] Next Steps present and empty
