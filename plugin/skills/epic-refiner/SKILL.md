---
name: epic-refiner
description: Refine an existing Jira Epic or create a new one in a canonical, lean format (Why / Acceptance Criteria / Cross-Team / Examples* / Assets / Decisions / Open Questions / Status & Roadmap; *conditional). Use whenever the user asks to "refine", "improve", "clean up", "restructure", "align" or "format" an Epic, referenced by key (e.g. EPIC-101) or URL. Also use for "create an epic", "set up a new epic", "draft an epic", "start a new initiative", "fold the discovery results into" an Epic, or when story refinement uncovers scope that warrants its own Epic. Reads every linked source first (comments, child stories, Confluence, Slack, notes, vendor docs), then decides by itself - enough info gives a full draft, small gaps give ⚠️ TBD markers, too many gaps start a short interview with suggested answers. Old content without a home goes to Migration Notes. Creation runs a duplicate-Epic check first. Every write shows a diff and waits for approval. Feeds epic-synthesizer and miro-discovery-template.
---

# Epic Refiner

## Settings and shared rules

Before the first tool call, read `references/working-rules.md`: the rules all four skills share (approval, sources, questions, writing to Jira, tool names), and where the user's settings come from. "Rules, section N" below means that file. Where a setting conflicts with this skill, the setting wins.

Steps name tools as examples (`getJiraIssue`); use whichever available tool does the job (rules, section 6).

## What this skill does

It brings every Epic, new or old, into one canonical format (`references/format-contract.md`): the format `epic-synthesizer` reads (`references/synthesizer-mapping.md`) and `miro-discovery-template` pre-fills boards from. Changing the format means changing those skills too.

**Governing principle: lean by default.** Every sentence adds information or is cut. Most rules in the format contract apply it.

If the intent is unclear (an Epic link with no ask; a topic without "Epic" or "create"), ask once: refine an existing Epic or create a new one? If the key turns out to be a story, switch to `story-refiner` without asking.

## Refine an existing Epic

### 1. Read everything

Read the Epic and every source it reaches (rules, section 3). Epic-specific additions:

- **Child stories**, by JQL: `parent = EPIC-101 OR "Epic Link" = EPIC-101` (drop the `"Epic Link"` clause if it errors). They are the realized scope.
- **Linked Epics and initiatives.** For a follow-on Epic, read the predecessor's board, child stories and done tickets: they often settle what looks open.
- **The discovery board**, if one exists (named as the settings say, section 6).
- **Invariants.** If the Epic relies on conditions that other Epics or stories maintain, run `references/cross-artifact-invariants.md`.

### 2. Closing a discovery loop

When the ask is to fold discovery results into the Epic, or Slack and meeting notes hold session outcomes:

- **Order:** meeting notes and Slack → the board → the Epic. The draft lists the board changes first, then the Epic diff; one question can approve both, and the board is written first.
- **Where things go:**
  - decisions → Decisions (choice, who, date); delete the matching Open Question;
  - new questions → Open Questions, with owner and B/D;
  - scope changes → the body sections;
  - action items → the board's Next Steps frame, one sticky per owner; not the Epic;
  - warnings that aren't decisions (a rate limit, a dependency at risk) → a violet risk sticky on the board, and the status of the related Open Question.
- **Attribution:** a decider is named only where the source makes it clear. A remark nobody confirmed ("email should be fine for v1") is not a Decision: it is an Open Question with a "leaning toward" status, unless an existing Decision already covers it.
- **Check against the stories.** Compare every new decision and question with the child stories' Decisions. If a story already decided the topic, or the session contradicts it, name the conflict and ask which stands. Never present a decided topic as open, and never overwrite a story's Decision silently.
- Board edits follow the colour standard in the settings (section 6) and the frames `miro-discovery-template` builds.

### 3. Decide: draft or ask

Check the six points in `references/readiness-criteria.md`, each clear, partial or missing. This check is yours alone: the user sees only its result, the path you take.

- **All six clear:** full draft.
- **Interview first** (rules, section 4) when sources contradict each other, when fewer than four are clear, or when three or more product questions are open that the user could settle now. Questions already listed in the Epic count: the user is here to answer them. Questions waiting for someone else don't. Then check again.
- **Otherwise:** draft with `⚠️ TBD - [what's missing]` markers.
- **Already in the format, and nothing new in the sources since:** say so in one sentence, leave the description alone and go straight to what helps now: the open questions the user could settle, a missing link, a missing partner story. Don't list what is fine.

Epic-specific interview rules:
- Interview for missing **decisions**, not for missing detail. Epics legitimately start sparse; ⚠️ TBD is often the right day-one state.
- If the scope looks like several Epics (three or more distinct initiatives), "one Epic or several?" gates everything: ask it alone.
- A scope answer usually invalidates Cross-Team answers given in the same round.
- When an answer narrows or widens scope, check whether the invariant picture moved with it.

### 4. Draft

- **Format:** `references/format-contract.md`.
- **Old content without a home** → Migration Notes at the end (`references/content-preservation.md`). Stale-looking notes are kept by default and named in the push question; never in the interview.
- **Redundancy check before showing anything:** the *what* → an AC; the *why and who chose* → Decisions; the *who builds* → Cross-Team; the *illustration* → Examples. Decisions are provenance only, never a second copy of a rule.
- **Distil dense sources.** From a tech spec, a long thread or an engineer's findings, carry over only what changes what the team will build, own or decide. Mechanism asides, verification notes, resolved questions (deleted, not marked resolved), implementation detail (child stories) and operational advice stay in the source.
- **Don't reword what the user wrote,** especially Why. If a source suggests a change, propose it separately. Moving existing text into its section is mapping, not rewording: keep the words, add only what the section requires and a source supports.
- **ACs name who they serve and what that person can observably do.** "A customer can pay at checkout with their bank account", not "bank transfer is registered as a payment method".
- **Bullets over prose.** Cross-Team gets one bullet per piece of work, organised by the team model (rules, section 8); Why stays a few tight sentences.

### 5. Push

As in the rules (section 5): show the change, ask once, edit the description, add the links, confirm with key and URL.

## Create a new Epic

1. **Duplicate check, always.** Search Jira (and Confluence, if connected) for the project and topic keywords. If an Epic overlaps, say so before anything else: "EPIC-96 covers related ground. Distinct scope, link, or merge?" Never merge without confirmation.
2. **Setup confirmation, one message** (`references/setup-confirmation.md`): title, project (settings, section 2), quarter and cycle (section 3), the substance known so far (Why, ACs, teams, exclusions already decided → Decisions), and placement. A reply to it confirms these values, nothing more.
3. **Ask before drafting** when the brief leaves three or more product questions open that the user could answer now (the interview, rules, section 4). Put them in the setup confirmation if you send one; don't leave them to the Epic's Open Questions.
4. **Draft** per the format contract; ⚠️ TBD for what is genuinely unknown, never a fabricated Why.
5. **Show the draft and ask once:** "Create as a new Epic in [project], [placement]?" The rules (section 2) say which replies count as a yes.
6. **Create** (rules, section 5), always without a description first and then edit it in: that is safe in every project. Use the Epic issue type and any quarter field the settings name (section 3). Add the links; read the Epic back.
7. **Offer follow-ups in one message:** a Slack channel name in the settings' format (section 4; the user creates the channel), and a discovery board (`miro-discovery-template` builds it, not this skill). No synthesis page for a brand-new Epic. Create none of them as a side effect.
8. **Confirm:** key, URL, description applied, placement (ranking is manual), follow-ups chosen.

## When a tool isn't connected

The general rule is in the rules (section 3). What changes here:

| Not connected | What changes |
|---|---|
| **Confluence** | Linked pages are listed as unread; requirements that may live there are gaps. Ask the user to paste a page if it looks central. |
| **Slack** | Not searched. Ask once whether decisions were made in Slack; otherwise name it in the sources line. |
| **Google Drive** | Meeting notes can't be found. If a session is known to have happened, ask the user to paste the notes. |
| **Miro** | The board can't be read or updated. Ask the user to paste its harvested Decisions and Open Questions, or carry on without them. A board can still be offered: `miro-discovery-template` has a manual mode. |
| **Web fetch** | Vendor docs are listed as unread. |
| **Jira** | Nothing can be read or written. Offer to work from pasted Epic text: the result is a draft to paste by hand, with no push step. |

## Reference files

- `references/format-contract.md`: the sections, their templates and the redundancy check
- `references/examples.md`: four passages from good Epics; read it only when unsure how a section should look
- `references/readiness-criteria.md`: the six points behind "draft or ask"
- `references/setup-confirmation.md`: the one-message setup for creation
- `references/content-preservation.md`: Migration Notes for old content without a home
- `references/cross-artifact-invariants.md`: checking that conditions other Epics or stories maintain actually hold
- `references/synthesizer-mapping.md`: how each section maps to the synthesis page

## Limits

- Slack channel creation and backlog ranking are manual.
- The duplicate check is keyword-based; a genuinely novel topic with unusual wording can slip past.
- Migration Notes are a holding area: later refinements promote their content into sections or child stories, or remove it.
