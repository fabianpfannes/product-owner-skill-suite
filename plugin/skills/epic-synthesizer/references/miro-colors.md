# Miro Color Coding

> **Canonical colour definitions:** meaning colours in the settings (section 6),
> team colours in the shared rules (section 8). This file covers *reading* an existing board — how to interpret colours,
> and how to handle boards that predate the standard. Don't restate the palette here.


How to interpret sticky colours on Miro discovery boards. There are **two regimes**: the formal standard (boards built by the `miro-discovery-template` skill) and legacy boards built before the standard existed. Always determine which regime a board is in **before** trusting colour — read the board's own legend cluster first.

## The formal standard (current)

Boards created by `miro-discovery-template` carry a **Color Legend** frame (top-right) that is the authoritative mapping. The standard is:

### Meaning colours

| Color | Meaning | Notes |
|-------|---------|-------|
| `green` | **Decision** | settled outcome; usually "What + By whom" |
| `red` | **To-be-clarified** | an open question awaiting an answer |
| `violet` | **Risk / watch-out** | identified risk, not yet a decision or question |
| `gray` (some boards show `dark_gray`) | **Note / context** | neutral background, definitions, references |

### Team colours

One colour per team, by the team's number (shared rules, section 8). The board's legend shows them; where it differs from the numbers, the legend wins for that board.

### Project-specific team extension (optional, per board)

Some Epics add teams beyond the standard ones via a third legend column `Team · project-specific` — for example `cyan` = Copywriting, `black` = SRE, `dark_green` = Legal. These are **board-local** — always read the board's legend rather than assuming, because the same colour may mean different things on different boards.

> **Critical for extraction:** on standard boards, **`green` = Decision and `red` = To-be-clarified (open question)**. A common legacy convention is the opposite, with red meaning "decided". Getting this backwards inverts the entire Decisions / Open Questions split. Check for the legend frame to tell the regimes apart.

## Legacy boards (pre-standard)

Boards that predate a legend often use an informal, inconsistent convention. A pattern seen in practice:

| Color | Likely legacy meaning | Confidence |
|-------|----------------------|------------|
| `red` | Decided / "will not be built" / closed | Medium — legacy only |
| `violet` | Open question / to-be-clarified | Medium |
| `light_yellow` | Note / default | Low |
| `yellow` | Highlighted note | Low |
| `orange` | Conditional / "only if X" | Low |
| `light_blue` / `light_green` | A team marker | Low |
| `dark_blue` / `dark_green` | Technical proposal / confirmed concept | Low |

On a legacy board, colour is a weak hint only — lean on sticky text and proximity, and put inferred decisions at Low confidence.

## How to tell which regime a board is in

1. **Look for the Color Legend frame** (a labelled cluster mapping colours to Decision/To-be-clarified/Risk/Note and to team names). Its presence ⇒ formal standard; use the legend as the authoritative mapping for that board.
2. **No legend cluster** ⇒ treat as legacy; fall back to text and proximity, Low confidence.
3. When a board's own legend disagrees with this document, **the board's legend wins** — it is the ground truth for that board.

## Frame structure

Standard boards have these frames:

- **Flow row**, left to right: **Start** → **Why?** → **Requirements** → **Implementation Steps** → **Alignment**
- **Harvest row**, below: **Decisions** → **Open Questions** → **Next Steps**
- **Color Legend**, top-right

Map frames -> synthesis sections:

- Why? -> Why / TL;DR
- Requirements -> Acceptance Criteria (and, if the board enumerates combinations, the optional Examples section)
- Implementation Steps -> Cross-Team Flow / Stories (a bullet list grouped by owning team; stickies the team added live may be team-coloured)
- Alignment -> readiness checklist, NOT synthesized into a content section (skip, or note unresolved items as Open Questions)
- Decisions -> Decisions Log
- Open Questions -> Open Questions
- Next Steps -> a "Next steps / follow-ups" note

Older boards may use a previous frame set: What? -> Acceptance Criteria, Product / Implementation -> Cross-Team Flow, Integration -> Cross-Team Flow. They may also end in a feedback frame or use frame names in another language. Larger Epics add custom frames (e.g. "Emails", "Campaigns", "Voucher Flow", "Editor", "My Bookings", "Checklist") — never assume the standard frames are the whole board; scan the full frame list.

## Extraction guidance

1. **Read the legend first** (see regime detection above). It sets the colour→meaning and colour→team mapping for the whole board.
2. **On standard boards:** green → Decisions Log, red → Open Questions, violet → Risks (surface in Cross-Team / Risk callouts), gray → context only.
3. **On legacy boards:** verify each red sticky by text (could be "decided" or "urgent open issue"); violet usually = question.
4. **Group related stickies by proximity.** Miro places related stickies near each other; a decision sticky next to a question often means the question was resolved.
5. **Confidence:** decisions from a standard board with a legend can be Medium (colour + legend agree); without date + author per sticky, avoid High. Legacy boards stay Low.

## What to do when colours are ambiguous

- Read the text — it usually disambiguates.
- Check adjacent stickies for context.
- If still unsure, put the entry under Open Questions rather than Decisions, at Low confidence.
- When in doubt, ask the user rather than guessing.
