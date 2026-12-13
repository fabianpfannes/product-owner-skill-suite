# Sprint Interpretation

How to read the Sprint field on Jira issues (its `customfield_` id is in the settings, section 3) and turn it into actionable Sprint Health observations.

## The data structure

The Sprint field returns an **array** of sprint objects. Each sprint object looks like:

```json
{
  "id": 5512,
  "name": "Kestrel",
  "state": "active",
  "boardId": 12,
  "goal": "Campaign editor redesign\nLoyalty conditions in the admin tool\nNew refund confirmation email",
  "startDate": "2026-05-08T12:06:09.580Z",
  "endDate": "2026-05-26T14:00:00.000Z",
  "completeDate": null
}
```

If the array has multiple entries, the **last entry is the current assignment** (older entries are historical sprint moves). For most stories the array has one entry.

`state` can be:
- `active` — currently running
- `future` — scheduled, not yet started
- `closed` — completed

`null` for the Sprint field means no sprint assigned (often the case for Design tasks).

## Sprint name patterns

Many teams use themed sprint names, and backlog "holding" sprints with names like "Refinement" or "Planning". The settings (section 3, sprint naming notes) describe your teams' patterns. An example from the fictional Acme Bookings:

| Team | Sprint name style | Example |
|------|-------------------|---------|
| Backend | Bird names | "Kestrel", "Osprey" |
| Backend backlog | "Refinement Backend" / "Planning Backend" | — |
| Platform | Mountain names | "Matterhorn" |
| Web | Numbered | "Web 41" |

Themed names are insider knowledge — always include start/end dates in the synthesis so external readers understand. If the settings say nothing about sprint naming, recognise holding sprints by their missing dates and by names like "Refinement", "Planning" or "Backlog".

## Slip risk heuristics

Apply these rules when generating Sprint Health observations.

### High risk (⚠️) — flag prominently

**Story is in a "Refinement" or "Planning" backlog sprint.** These are not real sprints — they're holding pens. If the story has no work assigned and is in backlog, that's normal. If the story is meant to be active per the Epic timeline and is still in backlog, that's a slip signal.

**Sprint dates are months old** (e.g., a "Refinement" sprint from 2025 still containing the story in 2026). This is a strong indicator the story has been forgotten or deprioritized.

**Story is a dependency for currently-active work and is not in an active or future sprint.** This means the downstream work will block once it tries to consume from this story.

### Medium risk (🔵) — note but don't alarm

**Story is in a future sprint but its upstream dependency is still in Refinement.** The story can't start until upstream completes — if upstream slips, this story slips. Flag as "watch upstream".

**Story is in an active sprint but with no assignee.** Probably an oversight; mention briefly.

### Healthy (🟢) — confirm positively

**Story is in an active sprint, with an assignee, and the sprint goal mentions the Epic's topic.** This is the gold standard — work is committed, in progress, and explicitly part of the sprint goal.

**Story is `Done`/closed in a *previous* sprint.** Just acknowledge — no action needed.

**Story is `Done`/closed in the *currently active* sprint.** Highlight this as a **recent completion** — these are wins worth surfacing in Sprint Health because they show momentum from the current cycle, not just historical progress. Phrase it like: "✅ BE-2213 completed this sprint (Sprint Name)" rather than just "Done".

## How to phrase Sprint Health entries

The Sprint Health table is the most actionable part of the synthesis. Use this style:

| Bad ❌ | Good ✅ |
|-------|---------|
| "PLAT-3310 is in Refinement" | "**PLAT-3310 has been sitting in Refinement since August 2025** — Platform's checkout work is critical for end-to-end completion. **Action:** align with the Platform lead on when this enters an active Platform sprint." |
| "BE-2214 is new" | "**BE-2214 + BE-2216 still in Refinement / Planning** — these are Backend's next two stories after BE-2213 completes. They need to be pulled into the next Backend sprint to avoid breaking the dependency chain to WEB-880." |
| "WEB-880 is scheduled" | "**WEB-880 scheduled for Web 41 (21 Jun)** — Web is downstream of BE-2214. If BE-2214 slips, WEB-880 will likely slip with it. **Action:** confirm BE-2214 is committed before Web 41 starts." |

The pattern is: **State the fact + Why it matters + Concrete next action.**

## Edge cases

**Story has been moved between multiple sprints.** Check the Sprint field's array length. Multi-entry arrays mean the story has been carried over — possibly more than once. Worth flagging if the user is interested in carry-over patterns.

**Sprint has no `startDate` / `endDate`** (often the case for Refinement backlogs). Display the state without dates and use the `⚠️ refinement backlog` marker.

**Story is `Cancelled`.** Show with strikethrough in the table, move to the bottom of its team section, and don't include it in progress counts.
