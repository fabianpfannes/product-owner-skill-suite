---
name: miro-discovery-template
description: Create a Miro discovery board for a Jira Epic with a fixed frame layout (Start / Why? / Requirements / Implementation Steps / Alignment, a harvest row Decisions / Open Questions / Next Steps, and a Color Legend) and a colour standard (green Decision, red To-be-clarified, violet Risk, gray Note, plus one colour per team, by team number). Frames are pre-filled from the Epic where a mapping exists - Why from the Epic's Why, Requirements from its Acceptance Criteria, Implementation Steps from Cross-Team grouped by team, Decisions and Open Questions from those sections. Use whenever the user asks to "create a Miro board", "set up a discovery board", "start the Miro for [Epic]", "build the board for EPIC-101", or wants a discovery template for a new Epic. Two modes - automated via the Miro API, or a Markdown setup guide to follow by hand (also the fallback when Miro is not connected). The board feeds epic-synthesizer, which reads its frames by name.
---

# Miro Discovery Template

## Settings and shared rules

Before the first tool call, read `references/working-rules.md`: the rules all four skills share (approval, sources, questions, writing to Jira, tool names), and where the user's settings come from. "Rules, section N" below means that file. Where a setting conflicts with this skill, the setting wins.

Steps name tools as examples (`board_create`); use whichever available tool does the job (rules, section 6).

## What this skill does

It builds discovery boards that all look the same: the same frames in the same order, pre-filled from the Epic, and a visible **Color Legend** top right so the meaning of each colour lives on the board, not in people's heads. `epic-synthesizer` reads these frames by name and the stickies by colour, so the structure and colours are a contract (`references/frame-structure.md`, `references/color-standard.md`).

## Two modes

- **A: built through the Miro API.** One step, pre-filled, end to end.
- **B: a Markdown setup guide** the user follows by hand (`references/markdown-setup-guide.md`): for full control over the layout, a guide to share with other POs, or when the API isn't available.

If Miro isn't connected, use B without asking and say why in one line. Otherwise ask once: "Should I build the board, or give you a setup guide?" With no preference, build it.

## Workflow

### 1. Confirm the Epic and the board

- **Epic key**, and the Epic itself, read as Markdown, for the pre-fill and the board name.
- **Board name** per the settings (section 6), e.g. `EPIC-150 Saved searches`.
- **Existing board?** Search Miro for the Epic key first. If one exists: "A board for EPIC-150 already exists at [URL]. Use it, or create a second one?"
- **Mode** A or B.

### 2. Show what will be built, and ask

List the board name and the pre-filled content per frame (`references/frame-structure.md` has the mapping):

- Why → frame 2, a text block with the customer and business outcome;
- Acceptance Criteria → frame 3, one bullet list;
- Cross-Team → frame 4, one bullet list grouped by team (by layer) or by slice (by feature, with other teams' dependencies as their own group; rules, section 8), one action per sub-bullet (not stickies);
- Decisions → green stickies in the Decisions frame; Open Questions → red stickies in the Open Questions frame.

Start, Alignment, Next Steps and the legend are fixed scaffold. On Miro's free plan, a new board can make the team's oldest editable board view-only: say so in this question. Build only after the user's yes (rules, section 2).

### 3A. Build the board

1. Create the board (e.g. `board_create`).
2. Build in batches with the connector's bulk build tool (`layout_create` on older connectors, `canvas_create_from_svg` on newer ones; search the connector's tool list if neither is listed), in the order `references/frame-structure.md` gives: (a) the 9 frames and the board title; (b) each frame's scaffold (banner, subtitle, how-to card, framing question) and its content, targeting the frames; (c) the legend. The scaffold is what makes the board usable in a live session: match the structure exactly.
3. **ASCII only** in all content: build tools silently drop items containing em-dashes, en-dashes or HTML entities (`references/color-standard.md`).
4. Read the frames back. Re-send only failed items (check for non-ASCII first). Report exactly what was and wasn't created; never "all done" when something failed.
5. Illustrations can't be placed through the API. If the settings name an illustration set (section 6), tell the user they can add one per flow frame; otherwise say nothing about it.

The API's positioning is approximate: the board is structurally right, but the user may want to nudge spacing.

### 3B. Write the setup guide

Follow `references/markdown-setup-guide.md`: create the board with the right name, lay out the 9 frames, add the legend, fill the frames from the Epic. Keep it reusable: placeholders like `[EPIC-KEY]` wherever another PO would substitute their own.

### 4. Hand over

- The board URL (A), or the naming pattern (B).
- Any content area left empty because its source wasn't available.
- Suggest adding the board link to the Epic's "Assets & Discovery Artifacts" section, but don't edit the Epic: that's a separate write the user asks for (`epic-refiner`).
- If the user wants help starting the session, offer two or three opening prompts ("What customer outcome are we solving for?", "Which three to five capabilities deliver it?", "What has to be built, and who owns each step?"), then step back: facilitation isn't this skill's job.

## When a tool isn't connected

Mode B is this skill's answer to a missing tool: the user still gets the full structure and the Epic's content, as a guide instead of a built board.

| Not connected | What changes |
|---|---|
| **Miro** | Mode B without asking, with a one-line reason. The existing-board search is skipped: ask whether a board already exists. |
| **Jira** | The Epic can't be read. Ask the user to paste its Why, ACs, Cross-Team, Decisions and Open Questions, or build the scaffold with empty content areas. Never invent frame content. |
| **Confluence, Slack, Google Drive** | No change. |

## Reference files

- `references/frame-structure.md`: the 9 frames, the pre-fill mapping, coordinates, scaffold text, build order
- `references/color-standard.md`: meaning colours, team colours, scaffold palette, sticky conventions
- `references/markdown-setup-guide.md`: the Mode B template

## Limits

- Colours stay meaningful only if the team keeps using the standard during sessions; the legend helps, but can't enforce it.
- Existing boards aren't migrated to the standard.
