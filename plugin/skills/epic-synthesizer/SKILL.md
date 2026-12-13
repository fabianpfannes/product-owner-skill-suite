---
name: epic-synthesizer
description: Synthesize a Jira Epic into a living, Confluence-ready status page that pulls together the Epic description, its Miro discovery board, Slack discussion, child stories with live sprint status, and a Mermaid cross-team flow diagram. Two modes, auto-detected - Create (fresh synthesis) and Update (compare an existing synthesis page with the current state and show what changed). Use whenever the user asks to "synthesize", "summarize", "create a synthesis page", "give me an overview of", "create a single source of truth", or to "update the synthesis", "refresh the synthesis", "what changed since the last synthesis", "diff the synthesis" for an Epic, referenced by key (e.g. EPIC-101) or URL. Also use for onboarding someone to an Epic, stakeholder reviews and cross-team status checks. Output covers TL;DR, Why, ACs, cross-team flow, decisions, open questions and sprint health. Works with Jira alone and names the sources it skipped. Publishing to Confluence always waits for approval.
---

# Epic Synthesizer

## Settings and shared rules

Before the first tool call, read `references/working-rules.md`: the rules all four skills share (approval, sources, questions, writing to Jira, tool names), and where the user's settings come from. "Rules, section N" below means that file. Where a setting conflicts with this skill, the setting wins.

Steps name tools as examples (`getJiraIssue`); use whichever available tool does the job (rules, section 6).

## What this skill does

The real state of an Epic is spread across its description, its child stories and their sprints, the discovery board, Slack threads and design links. This skill writes the one page that pulls it together: an outsider understands the Epic in five minutes, and the team gets a status digest it can act on. The page follows `references/template.md` and never replaces the sources: it makes them findable and readable.

If the ask is unclear ("what's the status of EPIC-101": a full page or a quick answer?), ask once.

## Step 0: Create or Update?

1. Read the Epic as Markdown and look in its **Assets & Discovery Artifacts** section (find it by heading text; headings carry no numbers) for a synthesis link.
2. If there is none, search Confluence (e.g. CQL `title ~ "EPIC-101" AND type = page`). A page found this way is offered once: "I found a synthesis at [URL]. Update it, or start fresh?"
3. Nothing found → **Create mode**. The user asks for an update but no page exists → say so and offer Create mode.

**Update mode** follows `references/update-mode.md` from here. Create mode continues below.

## Create mode

### 1. Read the Epic

Title, status, assignee, reporter, dates and the description, as Markdown, plus its Links panel (rules, section 3). If the tool needs an ARI rather than a key, resolve the key with a search first.

### 2. Read the child stories with their sprints

JQL: `parent = EPIC-101 OR "Epic Link" = EPIC-101` (drop the `"Epic Link"` clause if it errors). Request `summary`, `status`, `assignee` and the **Sprint field** (settings, section 3): an array of sprints, the latest is the current one.

**Sprint field still `discover`:** read one child story with all fields and find the custom field whose value is an array of objects with `name`, `state`, `startDate` and `endDate`. Use it, and give the user the id for the settings. If no story has one, say the stories look unscheduled *and* that the field id couldn't be confirmed.

Interpret sprints with `references/sprint-interpretation.md`.

### 3. Read the discovery board

Find the board by the Epic key or topic (named as the settings say, section 6) and read all of it. Standard boards built by `miro-discovery-template` have flow frames **Start → Why? → Requirements → Implementation Steps → Alignment**, a harvest row **Decisions → Open Questions → Next Steps**, and a **Color Legend** top right. Older boards may use other frames or another language: read the whole structure before assuming.

**Read the Color Legend first;** it decides what colours mean (`references/miro-colors.md`):
- **Standard boards (legend present):** green = Decision · red = To be clarified · violet = Risk · gray = Note. Team colours come from the board's legend, then from the team's number (rules, section 8); extra columns (e.g. cyan = Copywriting) are board-local.
- **Legacy boards (no legend):** anything is possible, including red meaning *decided*, the reverse of the standard. Check the text and keep confidence Low.

Colour is a strong hint, not a contract: note that in the Confidence column.

### 4. Read Slack

As in the rules (section 3): the Epic's own channel by name first, then topic-named channels, the settings' channels and a search for the key and topic words, including DMs the user can see. For a first synthesis, read the **whole history** of the dedicated channel and the full context of every relevant DM thread: it becomes the baseline.

Extract decisions (explicit, and implicit such as "X is out of scope"), status updates, requests between teams, and scope shifts. If the main discussion happens in DMs and there's no channel, flag it as a source gap at the top of the page: people onboarded later can't see DMs.

### 5. Collect design and page links

Figma links (`figma.com/design/`, `figma.com/file/`) and Confluence links from the Epic and stories: listed, not followed unless asked.

### 6. Write the page

Use `references/template.md`, sections in this fixed order (Examples only when the Epic has a combination matrix; all others always):

1. Header (status, driver, reporter, last synthesis update, quick links)
2. TL;DR: two or three plain sentences for outsiders. If it names open questions, it says how many the page lists and which matter most ("12 open questions; the biggest are …"), never just the ones it names
3. Why · Customer & Business Value
4. Acceptance Criteria: they carry the scope; no Scope or Out-of-scope list (decided exclusions appear in the Decisions Log)
5. Examples (conditional)
6. Cross-Team Flow: diagram, per-team blocks, Critical Handoffs table
7. Decisions Log: Date | Decision | Source | Decider | Confidence
8. Open Questions: # | Question | Owner | Status
9. Stories, Live Status, per team or per slice (team model), with "Sprint Health: what to watch"
10. Discovery Artifacts

**Rules for the content:**
- **A topic is a Decision or an Open Question, never both.** A named decider with an explicit resolution → Decisions Log (High or Medium confidence). Still discussed, or only leaning one way → Open Questions, with the leaning in the status ("leaning toward X per [source], not confirmed"). Follow-up questions about implementing a decision are new questions; don't restate the decision.
- **Sprint Health is the most useful section.** Interpret, don't list: a story in a refinement or planning holder (no real dates) is a slip risk; one in an active sprint whose goal names the Epic is healthy; a future sprint is scheduled, so watch its dependencies. Each risk gets a concrete action.
- **Follow the team model** (rules, section 8). By layer: the diagram has one subgraph per team, the handoff table shows where one team unblocks another, and stories are grouped per team. By feature: the diagram shows the slices (stories) in delivery order with the other teams they depend on, the handoff table becomes "Dependencies on other teams", and stories are grouped by slice or capability. Mixed: both, for the owning team and its supporting teams.
- **Diagram:** a Mermaid `flowchart LR`, where the settings say Confluence renders Mermaid (section 3). While that's `discover`, use Mermaid and check after the first publish (`references/confluence-publishing.md`). If it doesn't render, drop the diagram and keep the team blocks and the handoff table; never ASCII art.
- **Mirror the Epic's lean structure.** A digest may show one fact in two registers (a decision shapes the AC narrative and appears in the log), but the Decisions Log holds provenance, never a re-description of a rule the ACs state. Keep ACs to the criterion, from the perspective of the person served; bullets over prose; one bullet per piece of work in each team block.
- **A section whose source wasn't read says so** (e.g. `*(Miro not connected, board not read)*` under the Decisions Log) rather than going quiet.
- The footer says this is a living digest and links to the canonical sources.

### 7. Save and present

Write the page to `<epic-key>-synthesis.md`:

- **If a `present_files` tool exists** (the Claude app): write to `/mnt/user-data/outputs/<epic-key>-synthesis.md` and call it with that path; without that call the user can't open the file.
- **On the user's own computer** (Claude Code): write it to the working folder and give the path.
- **Elsewhere** (a Project thread, for example): deliver it the way this environment hands over files.

If no file can be written, put the full Markdown in the reply. The message is short, because the detail is on the page: one sentence on the state of the Epic; up to five bullets with the biggest risks (an update: the biggest changes); one question, "Publish this to Confluence?", naming where; the sources line (rules, section 3). After publishing: the link, whether the page displays correctly, and up to three follow-ups.

## Publishing to Confluence

Only after the user's yes (rules, section 2), and as a draft on the first run: `references/confluence-publishing.md` has the steps, the location question and the overwrite rules for existing pages.

## Update mode in short

`references/update-mode.md` has the details. Generated sections (stories, sprint health, cross-team flow) are rebuilt from live data; human-written sections (TL;DR, Why, ACs) keep manual edits, and if both the source and the page changed, the user decides. If nothing changed since the last synthesis, say so and stop: no empty diff. The page is rebuilt from the template, so template fixes reach existing pages.

## When a tool isn't connected

The general rule is in the rules (section 3). What changes here:

| Not connected | What changes |
|---|---|
| **Confluence** | No search for an existing page: if the Epic links one or the user says one exists, ask them to paste it for Update mode; otherwise Create mode. The result is a Markdown file only; publishing waits. Linked specs are listed as unread. |
| **Miro** | Board not read. Decisions and Open Questions come from the Epic, comments and Slack; a linked board is listed as "not read". |
| **Slack** | Not searched: flagged as a source gap at the top of the page, including that Slack-only decisions are missing. |
| **Web fetch / Figma** | No change: links are listed, not followed. |
| **Jira** | Nothing to synthesize. Ask the user to connect Jira. |

## Reference files

- `references/template.md`: the page structure
- `references/sprint-interpretation.md`: reading sprints into Sprint Health
- `references/miro-colors.md`: standard and legacy colour regimes
- `references/confluence-publishing.md`: draft-first publishing and overwrites
- `references/update-mode.md`: section classification, drift detection, the diff

## Limits

- Decision authorship from stickies is often inferred: use the Confidence column.
- Discussion in DMs nobody else can see can't be fully recovered.
- Drift detection is heuristic. A false warning is cheap; silently overwriting a manual edit is the real risk, so when in doubt, warn.
- The no-change check can miss subtle edits, such as a reworded sticky; "re-synthesize" forces a full run.
- Update mode needs a findable page: linked from the Epic, or found by title.
