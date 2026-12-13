# Sandbox setup

Free accounts are enough for every scenario. Plans and limits change; check each vendor's pricing page if something below no longer matches.

Only step 1 to 3 are needed for the Jira and Confluence scenarios. Steps 4 to 6 add the optional tools.

## 1. Atlassian site (Jira + Confluence)

1. Sign up for Atlassian Cloud's free plan and create a site, e.g. `acme-sandbox-<your initials>.atlassian.net`. Add both Jira and Confluence.
2. In Jira, create five **company-managed** projects. Company-managed projects allow an Epic in one project to be the parent of stories in another, which is how the suite expects work to be organised.

   | Project name | Key | Template |
   |---|---|---|
   | Epics | `EPIC` | Kanban |
   | Backend | `BE` | Scrum |
   | Web | `WEB` | Scrum |
   | Platform | `PLAT` | Scrum |
   | Design | `DESIGN` | Kanban |

   **Finding Epics:** boards don't show Epics as cards, so an empty `EPIC` board is normal. Open an Epic by its link (`/browse/EPIC-1`), through issue search filtered on the project, or in the backlog's Epic panel.

3. In the `BE` board, create three sprints so the synthesizer has something to read:
   - `Refinement Backend` (no dates, never started: a holding sprint)
   - `Kestrel` (two weeks, **started**)
   - `Osprey` (the two weeks after, not started)
4. In Confluence, create a space with the key `PROD` and a page called `Epic Hub` in it.

**Optional quirk test (two-step creation).** Some real Jira projects overwrite a description given at creation with a template. To reproduce that in `BE`: Project settings → Automation → new rule → trigger "Work item created" → action "Edit work item fields" → Description = `As a [WHO], I want [WHAT], so that [WHY].` Then add `BE` to the "projects whose template overwrites a description" row in `settings.md`, or leave it at `discover` and see whether the skills find out.

## 2. Settings file (optional)

The skills need no settings: scenario 0 tests the first run without them. For the other scenarios, the ready-made Acme settings make runs reproducible:

1. Copy [`settings.md`](settings.md) and replace `{{your-site}}` with your site name.
2. Leave every `discover` value as it is.
3. Install the settings:
   - **Claude Code:** save the copy as `product-owner-skill-suite-settings.md` in the folder you start Claude Code from.
   - **Claude app:** from the repository root, run `python scripts/build.py --settings <your copy>` and upload `dist/product-owner-skill-suite.plugin`.

For scenario 0, use the plugin without these settings (the release file, or `dist/` built without `--settings`), and remove a saved `product-owner-skill-suite-settings` skill first.

## 3. Connect Jira and Confluence to Claude

- **Claude app:** add the Atlassian connector (Settings → Connectors) and sign in to the sandbox site.
- **Claude Code:** add Atlassian's remote MCP server (see Atlassian's documentation for the current command) and sign in.

Then load the seed content:

1. Create an Epic in `EPIC` from [`seed/02-messy-epic.md`](seed/02-messy-epic.md): paste the summary and description as they are, and add the two comments at the bottom as Jira comments.
2. Create a story in `BE` from [`seed/03-rough-story.md`](seed/03-rough-story.md), with the messy Epic as parent.

Leave the rough idea ([`seed/01-rough-idea.md`](seed/01-rough-idea.md)) out of Jira: scenario 1 creates that Epic.

## 4. Miro (optional)

Create a free Miro account and connect the Miro connector or MCP server. The free plan's few editable boards are enough; delete test boards between runs.

## 5. Slack (optional)

Create a free Slack workspace with the channels `#product`, `#backend-team` and `#web-team`. After scenario 1 has created the saved-searches Epic, create its channel (`#epic-<n>-saved-searches`, with the Epic's real number) and post the messages from [`seed/04-slack-thread.md`](seed/04-slack-thread.md). Connect the Slack connector.

## 6. Google Drive (optional)

Create a Google Doc called `Discovery: Saved searches - <today's date>` with the text of [`seed/05-discovery-transcript.md`](seed/05-discovery-transcript.md). Connect the Google Drive connector. If you grant Claude access to **specific files only** instead of your whole Drive, the skills can't find the doc by searching; attach it in the chat with **+ → Add from Google Drive** before you run scenario 6.

## Cleaning up

Delete test issues, boards and pages between full runs, so the duplicate checks start from a known state. Never point the test settings at a real company site.
