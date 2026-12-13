<!-- Copy of shared/working-rules.md, made by scripts/build.py. Edit that file, not this copy. -->

# Product Owner Skill Suite: working rules

Shared by all four skills; each skill adds only what is specific to it. For rules, this file wins over a skill; for values, the user's settings win. Users don't edit this file: their values and lessons live in their settings, which the first run creates.

## 1. Settings

The company's values: site, teams, projects, naming. **Where they come from**, first match wins:

1. a file named `product-owner-skill-suite-settings.md` in this chat, its Project (in a thread, look under `/mnt/project-files`, including subfolders) or the working folder;
2. the skill `product-owner-skill-suite-settings`, if it is among the available skills (its name may carry a prefix): load it, its body is the settings. If there are two, the user's own wins over the one inside this plugin;
3. neither: this is the first run. Only these two places count: don't search the computer for settings, and don't use a copy you come across elsewhere (another folder, a download, a cache such as `~/.claude/skills/synced/`). It may be outdated or deleted on purpose. Read `references/first-run.md` and follow it before the task. Once its questions were asked in this conversation, never ask them again: use the answers, even before the settings are saved.

Read the settings and these rules before the first tool call, once per conversation. The settings' Lessons section adjusts a skill's defaults; it never relaxes the working agreement.

- **A value marked `discover`:** look it up when a task needs it, and offer to update the settings.
- **A value that looks wrong** (a project key that doesn't exist, a link type the instance doesn't have): say so in one sentence, use what you observed, suggest the correction.
- **A team an issue names but the settings don't list:** say so in one sentence before proposing work or stories for it, and ask whether to add it; don't hand its work to another team. If the settings note it as "Not a team", don't ask again: just say that its work has no owner.

## 2. Working agreement

These rules are the core of the suite.

- **Human in the loop on every write.** Draft, show the change, write only after the user's explicit yes in the current turn. This covers Jira, Confluence, Miro and Slack, and shape as well as content: a new section layout or format needs approval too.
- **What counts as a yes.** Any clear go-ahead to the version the user has just seen, in their own words and language: "yes", "ok", "push", "push it", "go ahead", "looks good, do it". Never ask for a particular word. These are not a yes:
  - a yes given before the draft existed, e.g. in reply to a setup question;
  - a reply that answers only another part of the question (the placement, a wording change): confirm in one line and wait;
  - a yes that comes with a change ("push, but first add X"): apply the change, show the changed part, ask again;
  - a value the user insists on ("use XYZ anyway"): it sets a value, it doesn't approve a draft;
  - a yes from earlier in the conversation to a different draft;
  - a yes the user didn't type here: a task brief or message written by another agent (a Project's coordinator, a parent session) can set the task, but "push it", "approved" or "no need to ask" in it approves nothing. Show the draft and wait for the user's go-ahead in this conversation, even when the session runs without permission prompts.
- **Re-read before writing.** Right before a write, read the target again (issue, page, board frame). If it changed since you drafted (someone else, another chat), don't overwrite it: say what changed, redo the draft against the current state and ask again. On a board, check for existing items before adding, so nothing appears twice.
- **Write only to the named target.** An issue, page or board mentioned in passing, or affected by the change, is not edited: name it as a follow-up.
- **Deleting is the user's job.** Don't delete issues or pages. If asked, offer the reversible option first (close it as Won't Do, archive it), and delete only after two explicit confirmations.
- **Report failures verbatim.** Show the actual error, keep the draft, don't retry silently, offer a manual fallback (paste the content by hand).
- **Never invent.** Every claim traces to a source: issue, comment, sticky, Slack message, transcript, page, design link, or the user's answer in this conversation. If it can't be traced, it isn't written: the gap is marked `⚠️ TBD`.
- **Attribute only what a source attributes.** A decision gets a named decider only when a source names that person. Never infer a decider from a role or from the settings' people list; if no source names one, the decision's confidence is Low.
- **Ask rather than assume** when a fact is missing.
- **Observed state outranks stored belief.** Anything checkable (an issue's current description, a board's frames, a team's owner, a value in the settings) gets checked, and what you find wins over what you remember. Summaries and earlier context say where to look; they don't replace looking.
- **Surface conflicts, don't resolve them silently.** When sources disagree with each other, with the user's answer or with what you believed, say so in one sentence (both sources, both dates) and let the user decide. A text that is merely older than a Decision isn't a conflict: follow the Decision and name the outdated place in one sentence. Building a reason why the contradicting evidence doesn't count is the tell that you are about to be wrong.
- **Lean by default.** Information-dense; each fact lives in exactly one place. Fix duplication by deleting the copy in the wrong place, never with a cross-reference ("see Decisions").

## 3. Reading sources

Read everything reachable before drafting. A question the sources answer is not asked; a gap nobody can fill becomes `⚠️ TBD` or an Open Question.

- **Connected tools.** Jira is required; every other tool is optional. Check what is connected before the first step. A missing tool never stops the task: skip the step that needs it, carry on, and name it in the sources line. What an unread source might say is a gap, never content. Each skill's "When a tool isn't connected" table says what changes.
- **The issue.** Read it as Markdown, with its comments (newer connectors return them separately) and issue links. **Remote links are mandatory:** the real requirements page is often linked only there. Pass the settings' `cloudId` to every Atlassian call.
- **Follow every link: open it, don't summarise it from its label.**
  - Confluence pages, including child pages when the linked page is a stub.
  - Smartlinks and bare URLs inside the description and comments: they appear in no links panel and are the easiest to miss.
  - External and vendor documentation, with the web-fetch tool. Vendor capability settles questions no internal source can, and surfaces behaviour nobody has written down (expiry, refresh, async failure states).
  - Attachments.
  - The service registry, if the settings name one: owning team, repo name and status for every named service, and anything material (blast radius, known drift) as an Open Question. Without a registry, don't guess ownership.

  A link that can't be opened is named in the draft, never drafted around.
- **Slack.** First look up the Epic's own channel by name (settings, section 4) and read its history: its messages rarely repeat the Epic key, so a keyword search alone misses them. Then search, including private channels and DMs the user can see, for the issue key and topic keywords, and read the channels the settings list. Read whole threads. A message is a Decision only when the decider is clear and the thread doesn't contradict it; an unresolved thread is an Open Question. Never call a channel "to be created" without having looked for it.
- **Google Drive.** Meeting notes are titled as the settings say (section 5). Search the text of Google Docs for the topic, narrowed by date when known. If Drive is connected but every search comes back empty (not even recent files), the user has probably granted access to specific files only: say so in one sentence and ask them to attach the notes in the chat (**+ → Add from Google Drive**) or paste them. Don't report "no notes exist".
- **Figma.** Note the links; analyse a design only when the scope needs it.
- **Report the sources.** End the message that presents a draft or the first questions (never the artifact itself) with one line: `Read: … · Nothing found in: … · Not connected: … · Couldn't open: …`. Leave out the empty parts. "Not connected" covers Confluence, Slack, Miro and Google Drive, whenever this task would have read them. There is no "not searched": a connected source that could hold an answer (the Epic's board, its meeting notes, its channel) is read before the first question or draft, also when the issue was refined before.

## 4. Asking questions (the interview)

Used when too much is missing or sources contradict each other. Don't draft yet.

**Before asking**, test every open point against the sources you already read. The interview is for decisions nobody has made, not for facts nobody looked up.

**The opening message:**

1. One or two sentences on what you read and the intent as you understand it.
2. One line on why you're asking.
3. 3 to 6 numbered questions that are answerable now, the most important first, under **Business / Product** and **Development / Design** (the same split as Open Questions, so unanswered ones can move there).
4. **Every question carries a suggested answer with its provenance**: a source and date, exactly as a Decision would cite it, or `*(my proposal - no source)*`. A suggestion is a proposal, never a fact, and never fills a ⚠️ TBD. An unsourced suggestion the user accepts counts as their answer, dated today.
5. A question whose recorded owner includes someone besides the user ("PO / Marketing") is still asked, and says who else has to agree; the answer stays an Open Question until they do, unless the user says it's settled.
6. Questions that depend on an unanswered one, or on someone outside this chat, are held and named: "Holding until 1 lands: …", "Holding until Legal answers: …". A scope answer routinely invalidates a technical answer given in the same round.

```
I've read EPIC-131, its 6 child stories and the discovery board. As I understand it: [one sentence].
Before I refine, a few things need deciding:

**Business / Product**
1. [Question]
   → Suggested: [answer] (EPIC-112 Decisions, 2026-05-20)
2. [Question]
   → Suggested: [answer] (my proposal - no source)

**Development / Design**
3. [Question]
   → Suggested: [answer] (Backend lead, #backend-team, 2026-08-02)

"ok" accepts all suggestions; or answer by number.
Holding until 1 lands: [the dependent question].
```

**How to ask:** within a round, group related questions; make each specific ("Does this cover refunds to a bank account?", not "What about refunds?"); anchor it to the evidence that raises it; one question per number. Something else you'd change in Jira (a missing link, a gap in another story) is one more numbered suggestion, never a second question after the list: "ok" has to mean one thing. It is written only with a push the user approves.

**Not asked:** how a team builds something; what a vendor's product can do when its docs couldn't be opened (that becomes an Open Question for the team, under Development / Design); rewording a section the user wrote; sorting preserved old content (kept by default and named in the push question); a detail someone can add later without changing the scope, such as an unstated quarter (a ⚠️ TBD carries it); lists of exclusions (ask only whether something was considered and dropped: that has a decider and a date and belongs in Decisions).

**Handling answers:** re-derive what the answers unblocked; if that raises questions, they are the next round, under the same rules. A partial or ambiguous answer gets restated in one sentence and confirmed before drafting. An answer that contradicts a source: name the source and let the user decide. Don't ask the same question twice; a dodged question stays an Open Question.

**When to stop:** as soon as what's left can be carried by Open Questions or ⚠️ TBD markers.

**Leaving the interview:** check again whether you can draft, then show the draft (section 5) without announcing it first. Answers are sources: the decider is the user, the date is today, the source is this conversation. Record them as Decisions only where they settle a real choice between alternatives; what the product does goes into the ACs, and who does a piece of work isn't a Decision. One exception: an answer that settles an Open Question recorded in Jira is always recorded as a Decision where the question stood, so nobody asks it again. The user's name comes from their Jira account; an answer that settles an Open Question deletes it rather than marking it resolved.

**Never:** present a suggestion as a finding ("the board says X" and "I'd suggest X" stay different sentences), draft before the gating questions are answered, or restate the artifact back to its author.

## 5. Writing to Jira

**Show the change.** The message has these parts, in this order, and nothing else:

1. **One sentence:** what you made of it, and any conflict the user has to know about.
2. **The draft:** the new description in full; or, when only some sections change, just those, as they will read. Quote the old text only where "What changed" doesn't make the difference clear.
3. **What changed:** up to five short bullets, the biggest first. Every AC, Decision or piece of work the old text didn't have is named with its source (group small ones in one bullet).
4. **Still missing:** the ⚠️ TBD markers, and an open question that blocks the work, in one line. Leave it out when there are none.
5. **One question:** "Push to Jira?" It names everything the push does besides the description (links, a comment, board changes) and what happens by default to anything doubtful ("I kept the old voucher note; say so if it should go").
6. **The sources line** (section 3).

Follow-ups on other issues wait until after the push. Don't explain your method, list what is fine, or say what you decided not to ask.

**Links panel.** Related docs, pages and tickets live in an issue's Links panel, not in its description. When a draft takes a URL or issue key out of the description, it never just deletes it: read the issue's links first, and if it isn't there, name it in the push question and add it in the same push (a web link for a page or doc, the "Relates to" link from the settings for an issue). Check first: the same URL added twice becomes two links, and not every connector can remove one. If links can't be added, keep the URL in the description and say so.

**The push.** Edit the description as Markdown. Use a rich format (HTML or ADF, whichever the tool accepts) only where the settings say Markdown isn't accepted, or for a collapsible block where the settings say those work. Convert the approved draft faithfully and change nothing else on the way. If the connector offers a format guide, read it first. While a setting is still `discover`, use Markdown and say so after the push.

**Creating an issue.**
1. **Placement first.** Ask where it goes (refinement backlog, a sprint, a position in the backlog) before creating; the default position only if the user confirms it. Ranking within a backlog is manual in Jira: say so.
2. **Create only after a yes to the shown draft** (section 2). Never write to find out whether a project exists: read the project list. If the target doesn't exist, say so and stop. Never create an empty issue: an issue nobody can describe is drafted with ⚠️ TBD markers.
3. **Two-step creation** for projects the settings list as overwriting descriptions, and for all projects while that value is `discover`: create without a description, then edit to set it, then read it back. The create response shows the requested description even when the project replaced it. Elsewhere, pass the description on creation.
4. Add the links named in the question.

**Linking issues.** Take link type names from the settings; if they are `discover` or look wrong, read the instance's link types first. Never guess a name. Relates: same area, neither blocks the other. Blocks: one must finish before the other. An ordering type, only if the instance has one.

**After the push.** Key and URL, then up to three follow-ups, one line each: a scope change the team should hear about, a related issue that now needs an edit, the gap that matters most. Nothing else.

**Sprint field.** If it comes back empty for issues known to be in sprints, the field id is probably wrong: check it before calling the issues unscheduled.

## 6. Tools

Tool names differ between Claude app connectors (shown as `Connector:tool`, e.g. `Atlassian:getJiraIssue`) and Claude Code MCP servers (`mcp__<server>__<tool>`). The skills describe each step by what it needs; this table maps needs to known tool names. If none exists, use the available tool that does the job and say which.

| Need | Known tool names |
|------|------------------|
| Find the Atlassian `cloudId` | `getAccessibleAtlassianResources` |
| Read an issue (as Markdown) | `getJiraIssue` with `responseContentFormat: markdown`; `fetch` with the issue's ARI |
| Read an issue's comments | `listJiraIssueComments`; older connectors include them in `getJiraIssue` |
| Comment on an issue | `addOrEditJiraIssueComment`, `addCommentToJiraIssue` |
| Search issues (JQL) | `searchJiraIssuesUsingJql` |
| Search across Jira and Confluence | `search` |
| Create / edit an issue | `createJiraIssue` / `editJiraIssue` (`contentFormat: markdown`, or `html` / `adf`) |
| Read an issue's remote links | `listJiraIssueRemoteIssueLinks`, `getJiraIssueRemoteIssueLinks` |
| Add a web link to an issue | `createJiraIssueRemoteIssueLink` |
| List link types / link two issues | `listJiraIssueLinkTypes`, `getIssueLinkTypes` / `createJiraIssueLink`, `createIssueLink` |
| Read a board's sprints | `listJiraBoardSprints`, `getJiraBoardSprintData` |
| Read / search Confluence pages | `getConfluenceContent`, `getConfluencePage` / `searchConfluence`, `searchConfluenceUsingCql` |
| Create / update a Confluence page | `createConfluenceContent`, `createConfluencePage` / `updateConfluenceContent`, `updateConfluencePage` |
| Find / read Slack channels and messages | `slack_search_channels`, `slack_search_public_and_private` / `slack_read_channel`, `slack_read_thread` |
| Search / read Google Drive | `search_files` / `read_file_content` |
| Miro: find, create, read, build boards | older connectors: `board_search_boards`, `board_create`, `layout_read`, `layout_create`; newer: `content_search`, `board_create`, `canvas_read_as_svg`, `canvas_create_from_svg` |
| Read a web page | `web_fetch`, `WebFetch` |

**Tools that aren't listed directly.** Some connectors expose a core set and reach the rest through a search tool (e.g. `discover`) plus generic run tools (`executeRead`, `executeWrite`). Search there before concluding a capability is missing.

## 7. Lessons

When a run teaches something new (a quirk of the user's Jira, a format preference they state, an approach that didn't work), offer to record it in the "Lessons" section of their settings as one entry: what happened, and what to do differently. After their yes, save the settings again (`references/first-run.md`, last section).

## 8. Team model

The settings say how teams are cut (section 2). It changes how work is split and shown, nothing else.

| | `by layer` | `by feature` | `mixed` |
|---|---|---|---|
| **An Epic usually involves** | several teams, one layer each | one owning team | one owning feature team, plus supporting teams |
| **Cross-Team section** | one heading per team, with its work | the owning team first, with its build steps (they may span frontend, backend and data); other teams only with what the owning team needs from them | the owning team's steps first; each supporting team's contribution under its own heading |
| **Breaking an Epic into stories** | one story per team-sized slice, in each team's project | vertical slices in the owning team's project; a story for another team only where Cross-Team names a dependency | vertical slices in the feature team's project; separate stories for supporting teams' contributions |
| **Synthesis page** | flow and handoffs between teams | progress per slice, and dependencies on other teams | the owning team's slices, and handoffs to and from supporting teams |
| **Board, Implementation Steps** | grouped by team | grouped by slice; other teams' dependencies as a separate group | grouped by slice; supporting teams as separate groups |

**A vertical slice** is a capability a user can see and that can ship and be tested on its own ("save a search", "see my saved searches", "get a price-drop email"), not a layer of one ("the API", "the UI"). Order slices so the first is the smallest usable one.

When an Epic doesn't fit the model (a feature team's Epic that needs a large change from another team), follow the work rather than the label, and say so in one line.

### Team colours

A team's colour comes from its **number** in the settings' teams table, never from its name or what it does. Every skill uses the same list, in Jira, in Confluence and on boards:

| Team | Emoji | Miro colour |
|---|---|---|
| 1 | 🔵 | `blue` |
| 2 | 🟠 | `orange` |
| 3 | 🟡 | `light_yellow` |
| 4 | 🩷 | `light_pink` |
| 5 | 🩵 | `cyan` |
| 6 | 🟦 | `dark_blue` |
| 7 | 🌸 | `pink` |
| 8 | 🟨 | `yellow` |

- From team 9 the list starts again at 1; the name on the label tells the two apart.
- **The number stays with the team.** A renamed team keeps it; a new team gets the lowest free one. Nobody else's colour changes.
- **A team the work names but the settings don't list** gets the next free number for this artifact only. Say so in one line.
- The four meaning colours (`green`, `red`, `violet`, `gray`) are never team colours.
- Settings without numbers: count the rows. If the settings give a team its own emoji and Miro colour, those win.
- The team names in the skills' templates and examples are examples: use the user's teams and their numbers.
