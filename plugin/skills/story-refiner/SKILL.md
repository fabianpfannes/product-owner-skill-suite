---
name: story-refiner
description: Refine an existing Jira story or create a new one in a canonical, lean format (Background / User Story / Acceptance Criteria / Decisions / Design / Dependencies / Open Questions; most sections conditional). Use whenever the user asks to "refine", "improve", "clean up", "restructure" or "format" a Jira story, referenced by key (e.g. BE-2040) or URL, or to "break an Epic into stories". Also use for "create a story", "add a story to [Epic]", "draft a new ticket", "create a design ticket for the UX team", "split off a story from [existing story]", or a Jira URL shared with intent to work on it. Reads every linked source first, then picks a full draft, a draft with ⚠️ TBD markers, or a short interview. ACs are user-perspective, grouped by capability, one criterion each; Decisions hold provenance only. Creation routes each story to the owning team's project and asks backlog placement first. Design tickets use a leaner format. Every write shows a diff and waits for approval.
---

# Story Refiner

## Settings and shared rules

Before the first tool call, read `references/working-rules.md`: the rules all four skills share (approval, sources, questions, writing to Jira, tool names), and where the user's settings come from. "Rules, section N" below means that file. Where a setting conflicts with this skill, the setting wins.

Steps name tools as examples (`getJiraIssue`); use whichever available tool does the job (rules, section 6).

## What this skill does

It brings stories into one format the teams recognise (`references/format-contract.md`): a short collapsed Background, a User Story, ACs from the user's perspective grouped by capability, Decisions as provenance, and Open Questions split into Business and Development.

If the intent is unclear (a story link with no ask; a need without "create"), ask once: refine an existing story or create a new one? If the key turns out to be an Epic, switch to `epic-refiner` without asking.

## Refine an existing story

### 1. Read everything

Read the story and every source it reaches (rules, section 3). Story-specific additions:

- **The parent Epic:** the why the story itself may lack, and the Decisions the story must respect.
- **Sibling stories:** the Epic's other children, found by search (e.g. `parent = EPIC-101`) and read by their ACs, not just their titles. Siblings are rarely linked to each other.
- **Linked issues:** dependencies and blockers.

### 2. Cross-story invariant check

When the story relies on a condition other stories must maintain ("every archived item is deactivated", "only one active promotion per code"), check it from both sides, even if everything else looks complete:

1. **Name the invariant** in one testable sentence.
2. **Find the partner stories** that maintain it on each side (per entity, operation, state): the siblings first, then a keyword search across the other teams' projects (settings, section 2). Never call a partner story missing without having searched, and name the search in the sources line.
3. **Read their ACs and Decisions;** a title is not enough.
4. **Partner story missing:** say so as a structural gap and recommend a new partner story, not a wider current story.
5. **Partner story exists but doesn't enforce it:** an Open Question here, or a suggested follow-up edit to that story.

Invariants spanning stories fail silently: each ticket looks fine on its own. In one case an archive rule held for vouchers through a partner story but had no enforcement for campaigns; only reading the partner stories caught it. A missing partner story doesn't make the current story less ready.

### 3. Decide: draft or ask

Check the six points in `references/readiness-criteria.md`, each clear, partial or missing. This check is yours alone: the user sees only its result, the path you take.

- **All six clear:** full draft.
- **Interview first** (rules, section 4) when sources contradict each other, when fewer than four are clear, or when three or more product questions are open that the user could settle now. Questions already listed in the story count: the user is here to answer them. Questions waiting for someone else don't. Then check again.
- **Otherwise:** draft with `⚠️ TBD - [what's missing]` markers.
- **Already in the format, and nothing new in the sources since:** say so in one sentence, leave the description alone and go straight to what helps now: the open questions the user could settle, a missing link, a missing partner story. Don't list what is fine.

### 4. Draft

- **Format:** `references/format-contract.md`. Background, User Story and ACs are required; the other sections appear only when they have content.
- **Redundancy check before showing anything:** the *what* → an AC; the *why and who chose* → Decisions; the *context* → Background; the *cross-team need* → Dependencies.
- **ACs state what a person can do or experience,** never how the system works inside. "User must re-enter their password before changing 2FA", not "the identity service validates the password". Each AC states its criterion and stops: no trailing mechanism or rationale.
  - No scope prefix that repeats what the title and Background set ("On the admin-tool cancellation path, …").
  - No negative ACs ("the frontend is untouched"). A deliberate exclusion someone decided is a Decision with source and date; an undecided one isn't written.
  - An AC nobody could test is deleted, not reworded.
- **Group ACs by capability** or user journey ("User list / Audit log / Access control"), not one flat list. If a grouping feels forced, ask once.
- **Open Questions** under "Business / Product" (B1, B2, …) and "Development / Design" (D1, D2, …).
- **Decisions are provenance:** the choice, the road not taken where it adds information, a source and a date. No real alternative means it isn't a Decision. Implementation choices (the approach, the data model, error handling) belong to the team, never in Decisions; a plain dev story under a refined Epic usually has no Decisions section at all.
- **Implementation notes in the old description** leave it, but never silently: someone wrote them, and "use SDK v3" may be a real constraint. Notes that add information go into a comment on the same story, posted with the push and named in the push question; notes that only restate an AC are dropped. Say both in "What changed".
- **Links go to the Links panel** (rules, section 5). The one exception is the Design section's Figma link: it names the specific design in scope and anchors the gap list.
- **Bullets over prose,** except Background: one tight paragraph that bullets would fragment.

### 5. Push

As in the rules (section 5): show the change, ask once (naming the links and any implementation-notes comment), then edit the description, add the links and post the comment. Background is a collapsed block where the settings say collapsible blocks work (`references/format-contract.md`, Background); otherwise a plain heading.

## Break an Epic into stories

Split by the team model (rules, section 8):

- **By layer:** one story per team-sized piece of the Epic's Cross-Team section, each in that team's project.
- **By feature:** vertical slices of the Epic's ACs, each a capability a user can see and that ships on its own, all in the owning team's project. Put the smallest usable slice first. A story for another team only where Cross-Team names something the owning team needs from it.
- **Mixed:** vertical slices in the feature team's project, plus a story for each supporting team's contribution.

Design work becomes a Design ticket where the settings have a Design project. Show all drafts, ask about placement, and create them as below.

**Keep the Epic in step.** The user's answers along the way often settle the Epic's Open Questions, add or change one of its ACs, or settle that a team has nothing to build. Without an update the Epic goes on asking what is already decided. So show the change to the Epic after the stories ("**EPIC-101, updated:**", only the sections that change: the question goes, the answer becomes a Decision with the user's name and today's date) and name it in the same push question. It's written with the same go-ahead, unless the user leaves it out.

Stories under a refined Epic stay lean: the Epic holds the why, the stories hold what each one delivers. Link stories that depend on each other.

## Create a new story

1. **Scope:** title, parent Epic (must be explicit; ask if missing) and project (the team that builds it, usually clear from the Epic's Cross-Team section; confirm if not).
2. **Placement:** where it goes (rules, section 5).
3. **Draft** per the format contract, with the same check: ⚠️ TBD markers for gaps, the interview if too much is missing.
4. **Show the draft and ask once:** "Create as a new story under [Epic], [placement]?" The rules (section 2) say which replies count as a yes.
5. **Create** (rules, section 5): two-step where the settings say the project overwrites descriptions, or while that value is `discover`. Use the story issue type from the settings (section 3), or the type confirmed for the Design project. Add the links; link related stories with the instance's link types.
6. **Confirm:** key, URL, content applied, placement (ranking is manual).

### Design tickets

A design request for the UX team goes in the settings' Design project (section 2) as a child of the feature Epic. Where the settings say design tickets use the lean format (the default), designers know the product, so anything they already know is noise:

- **Description: one or two sentences:** what to design, and that the approved mockups are attached. No feature background or rationale; the Epic holds it.
- **ACs as bullets,** each a thing the delivered design must cover, **naming the exact states** (enabled / disabled / read-only; empty, loading, error). "Design the X" is not enough.
- **No ACs about using the design system:** designers apply it by default.
- **One ticket per surface.** Two closely related pieces on one surface (an editor field and its confirmation modal) can share a ticket; a different surface or design library gets its own.
- **Mockups can't be attached through the API.** After creating, ask the user to attach them by hand.
- Before the first design ticket, read a recent ticket in the Design project to confirm its issue type; don't assume "Story".

## When a tool isn't connected

The general rule is in the rules (section 3). What changes here:

| Not connected | What changes |
|---|---|
| **Confluence** | Linked specs are listed as unread; requirements that may live there are gaps. Ask the user to paste a page if it looks central. |
| **Slack** | Not searched. Ask once whether decisions were made in Slack; otherwise name it in the sources line. |
| **Google Drive, Miro** | Usually no change. If the parent Epic's board or meeting notes are named as a source, list them as unread. |
| **Web fetch** | Vendor docs are listed as unread. |
| **Jira** | Nothing can be read or written. Offer to work from pasted story text: the result is a draft to paste by hand, with no push step. |

## Reference files

- `references/format-contract.md`: the sections, their templates and the redundancy check
- `references/readiness-criteria.md`: the six points behind "draft or ask"

## Limits

- A comment like "let's do X" without a confirming reply is ambiguous: default to an Open Question.
- Capability grouping is judgement, not an algorithm.
- Mockups and backlog ranking are manual steps.
