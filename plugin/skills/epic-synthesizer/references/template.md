# Synthesis Page Template

Use this exact structure when producing a synthesis. Placeholders in `{curly braces}` are filled from source data. Sections marked **REQUIRED** must appear in every synthesis; **OPTIONAL** sections only if relevant data exists.

---

```markdown
# {EPIC-KEY} · {Epic Title}

> **Status:** {Status} · {Phase note, e.g. "Discovery ongoing", "Delivery"} · Roadmap {Quarter}
>
> **Driver:** {Driver Name} · **Reporter:** {Reporter Name}
>
> **Last synthesis update:** {YYYY-MM-DD}

[Keep the empty `>` lines between the three header lines: without them Markdown joins the lines into one, and Confluence shows the header as a single run-on line.]

**Quick links:** [Jira Epic]({epic-url}) · [Miro Discovery Board]({miro-url}) · [Figma Design]({figma-url}) · [Slack #{channel-name}]({slack-url})

---

## TL;DR for non-project people

{2-3 plain sentences. No jargon. What is being built, who benefits, which teams are involved. A non-technical reader should fully understand the goal after reading this.}

---

## Why · Customer & Business Value

{1-2 paragraphs. Start with current state / pain point. Then state the business outcome and the customer outcome separately. Pull from Miro "Why?" frame and Epic description.}

**Business outcome:** {one sentence}

**Customer outcome:** {one sentence}

---

## Acceptance Criteria

{AC) bullets carry the scope — the acceptance criteria ARE the scope stated testably, so don't precede them with a separate "In scope" noun-phrase list, and don't emit an Out-of-scope list beneath them: that section no longer exists in the source Epic format. Pull from the Epic description's ACs; if child stories have ACs that materially extend the Epic-level ones, include them, but don't duplicate fine-grained story ACs — link to the story instead. Each AC states one criterion, from the perspective of the person served, and stops. A boundary that someone actually decided on (a Miro sticky marked "out of scope"/"not needed", an Epic comment deferring something) belongs in the Decisions Log with its source and date, not in a negative list here.}

- AC) {criterion}
- AC) {criterion}

---

## Examples · Configuration Combinations
*(OPTIONAL — include only if the Epic defines combinatorial configuration; omit the whole section otherwise)*

{If the source Epic has an Examples · Configuration Combinations section, reproduce it: the enumeration table of valid combinations, followed by any subtle interaction contrast (e.g. how expiry behaves per case) and the explicitly-invalid combinations. This section illustrates scope; it does not restate ACs. If the Epic has no such matrix, omit this section entirely.}

| # | {Dim A} | {Dim B} | {Dim C} | Result |
|---|---------|---------|---------|--------|
| 1 | ✅ | — | — | {outcome} |

**{Interaction contrast}** — {the subtle rule on one concrete timeline}.

**Not valid:** {rejected combinations, one-line why}.

---

## Cross-Team Flow

> **How information and code flow between teams.** {1-2 sentences describing the upstream→downstream relationship — usually: backend team A owns data → frontend team B consumes → user sees result.}

```mermaid
flowchart LR
    subgraph B["🔵 Backend"]
        B1[Story title<br/>STORY-KEY {status-emoji}]
    end

    subgraph P["🟡 Platform"]
        P1[Story title<br/>STORY-KEY {status-emoji}]
    end

    subgraph W["🟠 Web"]
        W1[Story title<br/>STORY-KEY {status-emoji}]
    end

    B1 --> P1
    P1 --> W1
```

**Legend:** ✅ Done · ⏳ In Progress · (blank) New / To Do · `-.->` parallel/loose dependency

### What each team owns

{One block per team, using the team names from the settings (section 2) and the emoji of each team's number (shared rules, section 8). Example teams shown, cut by layer. With feature teams, one block for the owning team with its slices, then one block per team it depends on (see SKILL.md, "Follow the team model").}

**🔵 Backend** — {short ownership description}
- {bullet point: what they own}
- Stories: {comma-separated list of [KEY](url) with status emojis}

**🟡 Platform** — {short ownership description}
- {bullet point}
- Stories: {list}

**🟠 Web** — {short ownership description}
- {bullet point}
- Stories: {list}

**🩷 Design** — {if applicable}
- Stories: {list}

### Critical handoffs

{Table of the 3-5 most important moments where one team's deliverable unblocks another. NOT every dependency — just the ones that matter for daily standup awareness.}

| From | To | What is handed over | Status |
|------|----|---------------------|--------|
| Team X → Team Y | {what} | STORY-A → STORY-B | {status} |

---

## Decisions Log

> **Note:** Decisions below are extracted from Miro stickies (on standard boards `green` = Decision; verify against the board's legend), Slack threads, and DMs. Each entry is provenance: the choice + source + decider + date, not a restatement of the rule (the mechanism lives in Acceptance Criteria). Where the source is unclear, Confidence reflects that.

| Date | Decision | Source | Decider | Confidence |
|------|----------|--------|---------|------------|
| {Date or "Discovery"} | {Decision in one line} | {Miro sticky / Slack DM / Epic comment} | {Person or "Discovery team"} | {High / Medium / Low} |

**Confidence guide:** High = written exchange with named participants and explicit Q&A. Medium = sticky or comment without traceable authorship. Low = inferred from context, needs verification.

---

## Open Questions

| # | Question | Owner | Status |
|---|----------|-------|--------|
| 1 | {Question phrased as a question} | {Person or team} | Awaiting answer / In discussion / To be planned |

---

## Stories — Live Status

> Pulled live from Jira. See the Epic for the authoritative current state. **Sprint column** shows current sprint assignment — useful to spot tickets that drift across sprints.

### {Team Name} ({N} stories)
| Key | Story | Status | Assignee | Sprint |
|-----|-------|--------|----------|--------|
| [KEY](url) | {Summary} | {status emoji + name} | {Person or —} | {Sprint name + dates + state emoji or warning} |

{Repeat per team. Use ~~strikethrough~~ for cancelled stories. Cancelled stories go to the bottom of the team's section.}

**Progress at a glance:** {N} of {M} active stories done ({%}) · {N} in progress ({%}) · {N} new ({%})

### Sprint Health — what to watch

| Risk | Detail |
|------|--------|
| ⚠️ **{Story key or team}** {short risk headline} | {Why this is a risk + suggested action} |
| 🔵 **{Story key}** {scheduled but downstream of unscheduled work} | {Detail + watch-item} |
| 🟢 **{Story key(s)}** in healthy sprint | {brief confirmation} |

---

## Discovery Artifacts

- **Miro board:** [{Board Name}]({url}) — {short description: item count, frames present, or notable observation}
- **Figma:** [{Design Name}]({url}) {plus any secondary Figma links}
- **Slack channel:** [#{channel-name}]({slack-url}) {note: low activity, dedicated, etc.}

---

## Skills Roadmap (future improvements)

*Only include this section if you identified concrete gaps in tooling/process during synthesis. Otherwise omit.*

- **{Gap name}.** {1-2 sentences describing what's missing and how it would improve future syntheses.}

---

*This page is a living synthesis of all sources of truth for this Epic. It is maintained by the Driver and updated as Discovery and Delivery progress. When in doubt about source authority, the Jira Epic and Miro board are canonical — this page is the human-readable digest.*
```

---

## Notes on the template

**Header status line.** Keep this very short. Don't write status updates here — those go into Sprint Health.

**TL;DR.** This is the single most important part of the page: an intro for people outside the project. If a Marketing lead opens this page, the TL;DR alone should explain why the Epic exists.

**Why / Customer Value.** Often missing in older Epics — make sure it's always present. If you have to infer it from the Epic title and roadmap context, say so and mark it `⚠️ inferred`; never present an inference as the Epic's stated Why.

**Acceptance Criteria.** The ACs carry the scope — don't emit a separate "In scope" list that just restates them as noun-phrases, and don't emit an Out-of-scope list. Each AC states one criterion, from the perspective of the person it serves, and stops; keep mechanism out (it belongs in the Epic's Cross-Team / Decisions, and the synthesis reflects that split).

**Boundaries.** Scope boundaries are still one of the most useful things a synthesis carries for cross-team alignment — they just live in the Decisions Log now. If you noticed a boundary from Miro stickies or Slack ("not part of this epic") that isn't in the Epic's Decisions, add it there with its source and decider, not as a negative list under the ACs.

**Examples · Configuration Combinations.** Only when the source Epic has one — reproduce its combination table and the interaction contrast (e.g. expiry-per-case). Omit the section entirely if the Epic defines no combinatorial config; most Epics won't.

**Cross-Team Flow.** Mermaid `flowchart LR` (left-to-right) is preferred. Use `subgraph` per team with the colour emoji in the title. Story keys directly in the node text. Solid arrows for hard dependencies, dotted arrows for parallel work.

**Sprint column format.** Use this format: `Sprint Name (start – end) {emoji + state}`. Examples:
- `Kestrel (8 May – 26 May) 🟢 active`
- `Matterhorn (10 Apr – 23 Apr) ✅ closed`
- `Web 41 (21 Jun – 5 Jul) 🔵 scheduled`
- `Refinement ⚠️ in backlog since Aug 2025`
- `(no sprint — Design team)`

**Skills Roadmap.** Only include if you found concrete gaps. Don't pad with generic suggestions.
