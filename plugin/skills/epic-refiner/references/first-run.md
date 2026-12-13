<!-- Copy of shared/first-run.md, made by scripts/build.py. Edit that file, not this copy. -->

# First run: set up once

Read this only when the rules (section 1) find no settings, or to change saved settings (last section). It comes before the user's task: a quick look around, two short question steps, a lookup, the saved settings, then the task.

## 1. Look around

Only what the questions need; don't start on the task yet.

- The Atlassian site and `cloudId` (if several sites, the one the user's link or key points to); the Jira projects with their descriptions; where Epics live (the project of the Epic in the request, or where issues of type Epic are); which tools are connected (Confluence spaces, not counting personal ones; Slack; Miro; Google Drive).
- **Candidate teams:** every Jira project other than the Epic project. Name from the project name, without a company prefix shared by all projects, everywhere you show it ("Acme Backend" is "Backend"), "owns" from the project description. If the description is empty, leave Owns empty: never fill it from issues, Epics or the project name. Number them in the order you show them; the number gives each its emoji and colour (rules, section 8, Team colours).

## 2. Ask, in two steps

Each step is one card, asked once per conversation; never a role or team the user didn't give.

**The tool:** the one this environment has for clickable options (`ask_user_input` in the Claude app, `AskUserQuestion` in Claude Code and Project threads). If it has no typed answer, add "Something else" as the last option. If it has a preview, put the examples there; if not, the description is the whole explainer.

**The questions.** Write any text as ordinary Markdown chat text before the question tool, never inside the tool's question or intro field (the card shows that as one grey block on every page). Each card holds only short, plain questions. Nothing is marked as suggested.

**Step 1.** Intro, then the card. Exactly this shape; list only connected tools:

```
**One-time setup**, then I'll refine EPIC-123.

✓ **Jira** acme.atlassian.net · Epics in EPIC
✓ **Connected** Slack · Confluence (PROD) · Miro · Google Drive

Two quick steps:
```

- **How are your teams cut?** Three options, always in this order, none preselected. Each description is a short plain explainer:
  1. **By feature:** "Each team builds whole features for one product area, like search or checkout. An Epic usually belongs to one team."
  2. **By layer:** "Each team owns one technical part, like backend or web app. An Epic needs several teams; work is split per team."
  3. **Mixed:** "Some teams build features; others serve them, like a platform or design team. You'll pick which in the next step."

  Where the tool shows a preview for the focused option, give each option a small example of what it changes. Colourful, several teams at work, each line starting with the team's emoji, a team name in bold the first time it appears. By feature uses two made-up example teams with their own Epics (marked as an example, two emoji none of the user's teams uses); By layer uses the user's teams; Mixed uses made-up roles on the user's teams, marked as an example:

  ```
  **By feature** · each team owns its Epics *(example teams)*

  🩵 **Search team** → Epic "Saved searches"
  🩵 save a search, see it listed
  🩵 get an alert when prices drop

  🟤 **Bookings team** → Epic "Group bookings"
  🟤 request rooms for a group
  🟤 Sales approves or rejects
  ```

  ```
  **By layer** · one Epic, split per team

  Epic "Group bookings"
  🔵 **BE** hold rooms at the hotel
  🟠 **WEB** request form, group price
  🟡 **PLAT** emails, payment
  🩷 **DESIGN** form design
  ```

  ```
  **Mixed** · a feature team owns the Epic, serving teams get requests *(example)*

  🟠 **WEB** → Epic "Group bookings"
  🟠 request rooms for a group
  🟠 Sales approves or rejects
  🩷 **DESIGN** ← mock-ups for the request form
  🟡 **PLAT** ← group payment at checkout
  ```

  Use an Epic from the user's request in the examples. Never a meaning colour (🟢 🔴 🟣 ⚫).
- Only when you couldn't tell, in the same card: where Epics live (several candidate projects), which Confluence space (several spaces), which Atlassian site (several sites).

**Step 2**, after the answer, depends on it. Its intro is one line of chat text naming the step:

- **By feature or By layer** · "**Step 2 of 2** · which of your Jira projects are teams?" Card: **Which of these Jira projects are teams?** Multi-select, one option per candidate with its emoji ("🔵 BE Backend"), all preselected.
- **Mixed** · "**Step 2 of 2** · which teams build features, and which serve them?" One card, two multi-select questions over the same candidates, nothing preselected:
  - **Which teams build features?** ("Own Epics and build them end to end")
  - **Which teams serve the others?** ("Get requests from feature teams, like platform or design work")

  The typed answer covers a team with no Jira project of its own ("UX, no Jira project, serves"). A project in neither answer is not a team. A project in both: keep it as a feature team and say so in the setup line.

The tool shows at most four options per question. With more than four candidates, ask step 2 as text instead: the projects numbered, and how to answer ("Reply e.g. 'feature 1 3, serve 2 4', or 'teams 1 2 3'").

**If there is no such tool**, both steps go in one text message, after the same intro (its last line is "Two quick questions:"). Keep `<keys>` in the last line as it is: an example with the user's own projects would suggest an answer.

```
1. **How are your teams cut?** **By feature** (each team builds whole features for one product area) · **by layer** (each team owns one technical part; an Epic needs several teams) · **mixed** (some teams build features, others serve them, like platform or design)
2. **Your Jira projects:** 🔵 BE Backend · 🟠 WEB Web · 🟡 PLAT Platform · 🩷 DESIGN Design. Which are teams? If mixed: which build features, which serve them?

Reply like this: "by feature; teams <keys>" or "mixed; feature <keys>; serve <keys>".
```

**Never guess a role or a team.** Use exactly what the user picked. An answer that leaves something open (step 2 skipped, a reply that doesn't say) leaves that value `discover`, named in the setup line ("Team roles: not set; I'll ask when a task needs them"). The answers confirm settings only; they never approve a write the task will propose later.

## 3. Look up the rest

Before saving, make these calls; don't skip them, the user is waiting anyway:

- issue type names of the Epic and team projects;
- the link types (list them): the "relates" type, and a type that only expresses order (before/after), or `none`. Blocks is a dependency, not an order: never enter it here;
- the sprint field: search one issue in a sprint (JQL `sprint is not EMPTY`, one result) and take the Sprint field's `customfield_` id;
- Slack: one channel search per team, with the team's name as the keyword (`backend`, then `web`; several names in one search find nothing), and one for channels named after Epics (they give the naming pattern);
- Google Drive: titles of discovery notes, if any (they give the title pattern).

**Check:** sections 1-3 of the settings hold `discover` only where a call failed or found nothing; name those in the setup line. Use defaults for the rest without asking: Epic channels named like the existing ones, else `#epic-<number>-<slug>`; boards named `<KEY> <Epic title>`; the quarter in the Epic's Status & Roadmap line; cycle names Discovery / Delivery; the language of the issues you read. The Confluence parent page is asked when publishing.

## 4. Save

The settings are a small skill of their own, `product-owner-skill-suite-settings`: a folder with one file, `SKILL.md`. It starts with exactly this, followed by the sections and tables of `references/settings-template.md`:

```
---
name: product-owner-skill-suite-settings
description: The user's settings for the Product Owner Skill Suite (Jira site, teams, projects, Slack, Miro). Load it together with epic-refiner, story-refiner, miro-discovery-template or epic-synthesizer, before their first tool call. Also use it when the user wants to see or change these settings.
---

# Product Owner Skill Suite: settings

Created on first run, <date>, for <site>. `discover` means a skill looks it up when a task needs it.

To change a value: edit it here, keep everything else, and save the whole skill again over the old one.
```

Fill in values only: drop the template's introduction, example hints and alternatives (a row reads `ask`, not `ask (or ask)`), and mark nothing ⚠️.

- **Owns, for Mixed:** start it with the role the user gave: "Builds features" or "Serves the feature teams".
- **Team numbers:** exactly those the question showed: the project with the first emoji (🔵) is 1, the second (🟠) is 2, and so on. Don't renumber to match an existing board or Epic: the user has just seen these colours. A project the user left out leaves its number free.
- **Projects the user left out:** one line under the teams table, "Not a team: PLAT (setup answer, <date>)".
- **The user's role:** Product Owner, unless they said otherwise.
- **What only shows in use** (whether a project overwrites new descriptions, whether collapsible blocks or Mermaid work): leave `discover` and don't mention it.

**Where it goes:**

- **Claude Code on the user's own computer:** write it to `~/.claude/skills/product-owner-skill-suite-settings/SKILL.md`.
- **Claude app, Project threads and other cloud sessions:** zip the folder (the folder itself at the root of the archive) as `product-owner-skill-suite-settings.skill` and attach it. If you can't create it, attach the settings as `product-owner-skill-suite-settings.md` and say the file has to be added to each new chat, or once to a Project.

**The next message** opens with these lines, nothing more, then a rule (`---`), then the task as usual.

In the Claude app nothing is kept until the user clicks, so never write "saved" there:

```
✓ **Setup done:** 4 teams, cut mixed (WEB, BE build features; PLAT, DESIGN serve them).

👉 **One click left:** **Save skill** on the attached file. Until then I only know this in this chat.
```

In Claude Code it is kept already:

```
✓ **Setup saved:** 4 teams, cut mixed (WEB, BE build features; PLAT, DESIGN serve them). Tell me any time to change it.
```

## Changing the settings later

Change only what the user asked for and store the whole skill again the same way. The message is one line per value that changed, then, in the Claude app, exactly this:

```
👉 **Not active yet.** Click **Save skill** on the attached file and replace the old `product-owner-skill-suite-settings`. Until then, new chats use the old settings.
```

If the user says there is no such button: download the file and upload it under Skills. If they ask whether it worked: in a new chat, "Show my Product Owner Skill Suite settings" shows what is stored.
