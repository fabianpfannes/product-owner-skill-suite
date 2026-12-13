# Product Owner Skill Suite

Four skills that take a Product Owner from rough idea to documented Epic, across Jira, Confluence, Slack, Miro and Google Drive. Claude drafts, you approve: nothing is written to your tools before you say yes.

## Start

1. Connect **Atlassian** in Claude's settings under **Connectors**. Jira is required; Confluence, Slack, Miro and Google Drive are optional.
2. Ask for something, with an Epic you know: "Refine EPIC-123".

You get a draft in the chat. The first time, Claude also looks around your Jira, asks two short questions about your teams and saves the answers.

## What you can ask

| Say | What happens |
|---|---|
| "Create an Epic for saved searches" · "Refine EPIC-101" | **Epic Refiner** turns a rough idea or a messy Epic into a complete one. It reads the linked sources first, and interviews you when too much is missing. |
| "Set up the discovery board for EPIC-101" | **Miro Discovery Template** builds the board, pre-filled from the Epic. |
| "Break EPIC-101 into stories" · "Refine BE-2040" | **Story Refiner** writes the stories and puts each one in the right team's project. |
| "Synthesize EPIC-101" · "What changed since the last synthesis?" | **Epic Synthesizer** creates or updates a status page in Confluence: decisions, open questions, story status and sprint risks. |

## What it reads and writes

- **No program, no server.** The plugin is a set of written instructions for Claude and sends nothing to the author.
- **It reads** what your connected accounts can see and the task needs: the issue with its comments and links, linked pages, boards, meeting notes and web pages. Slack searches include your private channels and direct messages, because decisions are often made there.
- **It writes** to Jira, Confluence and Miro only after you approve the exact draft you were shown. Changes appear under your name.
- **It saves your settings** (Jira site, teams, naming) as a separate skill, `product-owner-skill-suite-settings`. In the Claude app, you click **Save skill** to keep it. In Claude Code, it goes to `~/.claude/skills/`. To change something, just say so; to remove it, delete that skill.

Details: [privacy policy](https://github.com/fabianpfannes/product-owner-skill-suite/blob/main/PRIVACY.md).

## If something doesn't work

- **Claude can't reach Jira:** check that Atlassian is connected under **Connectors**.
- **The setup questions come back in every chat:** the settings weren't saved. Click **Save skill** on the attached file.
- **Meeting notes aren't found:** Claude may only have access to some Google Drive files. Attach the notes to the chat.

Anything else: [open an issue](https://github.com/fabianpfannes/product-owner-skill-suite/issues), or [report a security problem privately](https://github.com/fabianpfannes/product-owner-skill-suite/security/advisories/new).

## More

To install it from GitHub in Claude Code: `/plugin install product-owner-skill-suite --marketplace fabianpfannes/product-owner-skill-suite`

[Guide and test kit](https://github.com/fabianpfannes/product-owner-skill-suite) · MIT licence · Fabian Pfannes
