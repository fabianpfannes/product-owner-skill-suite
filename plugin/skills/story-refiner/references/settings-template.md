<!-- Copy of shared/settings-template.md, made by scripts/build.py. Edit that file, not this copy. -->

# Product Owner Skill Suite: settings

The format of the user's settings. The first run fills it in from the connected tools and saves it as the skill `product-owner-skill-suite-settings`; nobody has to fill it in by hand. To roll the suite out to a team, fill in a copy and build with `python scripts/build.py --settings <your copy>`.

Text in double braces is an example from the fictional company *Acme Bookings*. `discover` means the skills look the value up when a task needs it.

---

## 0. About your setup

| Item | Value |
|------|-------|
| Company / product name | `{{Acme Bookings}}` |
| Your role in the workflow | `{{Product Owner}}` (the skills call you "the user"; on an Epic you are the **Driver**) |
| Language of Jira, Confluence and Miro content | `{{English}}` |

## 1. Atlassian instance

| Item | Value |
|------|-------|
| Site | `{{acme-bookings.atlassian.net}}` |
| `cloudId` | `{{discover}}` (look it up with the "accessible Atlassian resources" tool; use the entry whose URL matches the site) |
| Confluence space for synthesis pages | `{{PROD}}` |
| Default parent page for synthesis pages | `{{Epic Hub}}` (or `ask`) |

> If Jira or Confluence calls start failing with not-found or permission errors and nothing else changed, re-check the `cloudId` first.

## 2. Teams and projects

One row per team that receives work. Epics usually live in a roadmap project; their child stories live in the team projects. The **number** decides the team's colour and emoji everywhere (1 blue, 2 orange, 3 yellow, 4 pink, and so on). It stays with the team when the team is renamed; a new team gets the lowest free number.

| # | Team | Jira project key | Owns |
|---|------|------------------|------|
| 1 | `{{Backend}}` | `{{BE}}` | `{{Booking and loyalty services, admin tool}}` |
| 2 | `{{Web}}` | `{{WEB}}` | `{{Customer-facing web app}}` |
| 3 | `{{Platform}}` | `{{PLAT}}` | `{{Checkout and payment services, infrastructure}}` |
| 4 | `{{Design}}` | `{{DESIGN}}` | `{{UX/UI, supporting function}}` |

| Item | Value |
|------|-------|
| How teams are cut | `{{by layer}}` (`by layer`, `by feature` or `mixed`; see below) |
| Epic project (roadmap / cross-team backlog) | `{{EPIC}}` |
| Design project, if design requests are tickets of their own | `{{DESIGN}}` (or `none`) |
| Design tickets use the lean format (short description, bulleted state-explicit ACs) | `{{yes}}` |
| Service registry (optional) | `{{none}}` (or a file path / Confluence page that maps each service to its owning team and repo name) |

**How teams are cut** decides how the skills split work:

- `by layer`: each team owns a technical layer or system (Backend, Web, Platform). An Epic involves several teams; stories are split per team.
- `by feature`: each team builds features end to end for a product area (Onboarding, Users, Checkout, Growth). An Epic usually has one owning team; stories are vertical slices of user value.
- `mixed`: feature teams, plus teams that serve them (a platform team, a design team). Make the Owns column say which teams build features and which support them.

## 3. Jira mechanics

| Item | Value |
|------|-------|
| Epic issue type name | `{{Epic}}` |
| Story issue type name | `{{Story}}` |
| Projects whose template overwrites a description given at creation | `{{discover}}` |
| "Relates to" link type name | `{{discover}}` (some instances rename it) |
| "Must happen before/after" link type name | `{{discover}}` (`none` if there is no such type) |
| Sprint field id | `{{discover}}` (a `customfield_` id; find it by reading an issue that is known to be in a sprint) |
| Descriptions accept Markdown | `{{yes}}` |
| Descriptions accept collapsible (expand) blocks | `{{discover}}` (written as ADF or HTML, whichever the Jira tool accepts) |
| Mermaid renders in Confluence | `{{discover}}` |
| Roadmap cycle names | `{{Discovery / Delivery / Discovery & Delivery}}` |
| Where the roadmap quarter is kept | `{{Status & Roadmap footer in the description}}` (or the name of a custom field) |
| Sprint naming notes (optional) | `{{Teams name sprints by theme; backlog holding sprints are called "Refinement"}}` |

## 4. Slack

| Item | Value |
|------|-------|
| Dedicated Epic channel naming | `{{#epic-<number>-<slug>}}` (e.g. `#epic-101-saved-searches`) |
| Channels to search for Epic discussion | `{{#product, #backend-team, #web-team}}` |

Channel creation is manual: the skills suggest a name; the user creates it.

## 5. Discovery transcripts (Google Drive)

| Item | Value |
|------|-------|
| How meeting notes are titled | `{{Discovery: <topic> - <date>}}` |
| Where they come from | `{{Google Meet auto-notes}}` |

## 6. Miro

| Item | Value |
|------|-------|
| Board naming | `{{<KEY> <Epic Title>}}` |
| Illustrations for flow frames (optional) | `{{none}}` (or where your team's illustration set lives) |

**Colour standard.** Every board carries a visible **Color Legend** frame, top right. Meaning colours answer *what is this sticky*; team colours (by team number, section 2) answer *who owns it*.

| Colour | Emoji | Meaning |
|--------|-------|---------|
| `green` | 🟢 | **Decision**: settled outcome (what was decided, by whom) |
| `red` | 🔴 | **To be clarified**: open question awaiting an answer |
| `violet` | 🟣 | **Risk**: needs awareness, not yet a decision or question |
| `gray` | ⚫ | **Note**: background, no action |

Use the Miro colour names exactly as written. Frame names stay in **English**: `epic-synthesizer` finds frames by name.

**Boards that predate the standard** use ad-hoc colours: check the board's own legend before trusting a colour, and lower confidence on any decision read from colour alone.

## 7. People (optional)

Used only to suggest owners for open questions and to recognise names in sources. Leave it empty if you'd rather not list anyone.

| Person | Area |
|--------|------|
| `{{Name}}` | `{{Backend lead}}` |

## 8. Lessons (optional)

Your own adjustments to how the skills behave: format preferences, quirks of your Jira, approaches that didn't work. The skills read this section on every run and offer to add an entry when a run teaches something new. One entry each: what happened, and what to do differently. Entries adjust the skills' defaults; they never relax the working agreement.

- (none yet)
