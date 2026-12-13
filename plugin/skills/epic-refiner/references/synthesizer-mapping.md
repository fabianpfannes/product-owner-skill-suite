# Synthesizer Mapping

The contract between `epic-refiner` (creates and refines the Epic) and `epic-synthesizer` (produces the Confluence digest). Every section in the Epic maps to a section in the synthesis page. This explicit mapping is the reason the synthesizer can produce consistent results — it knows exactly where to find what.

## Mapping table

Epic sections are identified **by name** — Epic headings carry no number, so a conditional section being absent shifts nothing. The synthesis page's own sections keep their numbers: it is a fixed full-page template where every section is always present.

| Epic section (this skill) | Synthesis section (epic-synthesizer) | Notes |
|---------------------------|--------------------------------------|-------|
| Why · Customer & Business Value | 2. TL;DR + 3. Why · Customer & Business Value | Synthesizer derives the TL;DR by compressing the Why paragraph |
| Acceptance Criteria | 4. Acceptance Criteria | Direct mapping — one section on each side. The ACs *are* the scope, so the synthesis emits no separate Scope list and no Out-of-scope list; deliberate exclusions reach the synthesis through the Decisions Log instead. Story-level ACs are added by synthesizer from child Stories |
| Cross-Team | 6. Cross-Team Flow (Mermaid diagram + per-team blocks + critical handoffs) | Synthesizer takes the bullet list, layouts it as a flowchart, and pulls in live story status |
| Examples · Configuration Combinations *(conditional)* | 5. Examples · Configuration Combinations *(conditional)* | Present only when the Epic has one. Synthesizer reproduces the combination table and the interaction contrast; if absent, the synthesis omits the section |
| Assets & Discovery Artifacts | 10. Discovery Artifacts | The Epic's Assets section now holds only the Miro board, Slack channel, and any status assertion — related tickets/docs/pages live in the Jira **Links panel**, so the synthesizer must read issue/web links from there (not just the description body) and merge them with artifacts found via Slack/comments |
| Decisions | 7. Decisions Log | Decisions are now provenance-only (choice + source + date). Synthesizer extracts them + decisions found in Miro stickies + Slack threads, then adds a Confidence column. Because the Epic no longer restates mechanism here, the synthesizer must read the *body* (Acceptance Criteria / Cross-Team) for the what, and Decisions only for the who/when |
| Open Questions | 8. Open Questions | Direct mapping; synthesizer may add questions found in Miro/Slack. Multi-option questions may appear as sub-sections rather than table rows |
| Status & Roadmap | 1. Header (status line) | Used to populate "Status / Phase / Quarter / Driver / Reporter" at the top |

## What flows in vs. flows out

The Epic is the **declarative source**: it says what the Epic is supposed to be. The Synthesis is the **descriptive aggregate**: it says what the Epic actually is, right now, across all sources.

Sections that come **only from the Epic**:
- Why / TL;DR
- Roadmap quarter

Sections the synthesizer **enriches from other sources**:
- Cross-Team Flow → adds child Story keys, status, sprint info
- Decisions → adds Miro Decision stickies (`green` on standard boards) + Slack-documented decisions
- Open Questions → adds Miro To-be-clarified stickies (`red` on standard boards) + Slack-surfaced questions
- Discovery Artifacts → reads the Jira Links panel (issue/web links) + adds links found in comments/Slack

Sections that come **only from outside the Epic** (synthesizer-only):
- Sprint Health analysis
- Cross-team Critical Handoffs table
- Stories Live Status tables per team

## What this means in practice

When the Epic is well-formed at creation, the synthesizer produces a clean digest with minimal inference. When the Epic has `⚠️ TBD` blocks or weak sections, the synthesizer either inherits the gap (flagging it) or works harder to recover the missing content from Slack/Miro.

**Rule of thumb:** the better the Epic, the cheaper the synthesizer's job.

## Versioning

If the Epic format changes (e.g., a new section is added), the synthesizer's mapping must change in lock-step. Change both in the same commit and note it in the CHANGELOG. Drift between the two formats is the highest-risk failure mode of the Product Owner Skill Suite.
