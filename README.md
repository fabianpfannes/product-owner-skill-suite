![Product Owner Skill Suite: a pixel-art superheroine with a raised fist and a check mark on her chest](docs/banner.png)

# Product Owner Skill Suite

**Four Claude skills that run a Product Owner's workflow from rough idea to documented Epic: across Jira, Confluence, Slack, Miro and Google Drive, with a human approving every write.**

Built and used daily by a Product Owner in a multi-team product organisation. In that use, the suite took all hands-on Jira and Confluence work off the PO, cut discovery time by about 50%, and cut refinement time per story by 50–70%, because teams received detailed stories with the open questions already listed.

## Get started

**1. Add the plugin.** In the Claude app (web or desktop):

1. Open **Plugins** ([claude.ai/plugins](https://claude.ai/plugins)) and choose **Add > Add marketplace**. A marketplace is just the address Claude gets the plugin from.
2. Enter `fabianpfannes/product-owner-skill-suite`.
3. Install **Product Owner Skill Suite** from the list.

Is adding plugins blocked? Then your company manages them: send this page to your Claude admin.

**2. Connect Jira.** In Claude's settings, open **Connectors**, choose **Atlassian** and sign in. Confluence comes with it; Slack, Miro and Google Drive are optional.

**3. Start with an Epic you know:**

> Refine EPIC-123

You get a draft in the chat. Jira stays as it is until you approve.

The first time, Claude also asks two short questions about your teams and gives you a file with the answers. **Click Save skill on it:** until you do, the answers only count in that chat. The same goes for every later change to your settings.

<details>
<summary>Other ways to install</summary>

- **As a file:** download `product-owner-skill-suite.plugin` from the [latest release](../../releases), then choose **Plugins > Add > Upload plugin**.
- **Claude Code:** `/plugin install product-owner-skill-suite --marketplace fabianpfannes/product-owner-skill-suite`

</details>

## What you can ask

| Say | What happens |
|---|---|
| "Create an Epic for saved searches" · "Refine EPIC-101" | **Epic Refiner** turns a rough idea or a messy Epic into a complete one. It reads every linked source first, then drafts, or interviews you when too much is missing. |
| "Set up the discovery board for EPIC-101" | **Miro Discovery Template** builds the board, pre-filled from the Epic. |
| "Fold the discovery results into EPIC-101" | **Epic Refiner** brings decisions and open questions from the board, Slack and meeting notes back into the Epic. |
| "Break EPIC-101 into stories" · "Refine BE-2040" | **Story Refiner** writes the stories and puts each one in the right team's project. |
| "Synthesize EPIC-101" · "What changed since the last synthesis?" | **Epic Synthesizer** publishes a status page in Confluence: decisions, open questions, story status and sprint risks. Later runs update it. |

```mermaid
flowchart LR
    A[Rough idea] --> B[Epic Refiner<br>create Epic]
    B --> C[Miro Discovery Template<br>build board]
    C --> D[Discovery sessions]
    D -->|board, Slack,<br>transcripts| E[Epic Refiner<br>fold results back]
    E --> F[Story Refiner<br>stories per team]
    F --> G[Epic Synthesizer<br>Confluence status page]
    G -.->|update runs| G
```

## What you can rely on

- **Nothing is written without your go-ahead.** You see the draft first; "yes", "ok" or "push" approves exactly that version. If someone changed the issue in the meantime, the skill stops and shows you.
- **Nothing is invented.** Every claim traces to a source. Gaps are marked `⚠️ TBD`, not filled.
- **Every linked source is opened,** not guessed from its title. If one can't be opened, the draft says so.
- **You're asked only what nobody has answered yet,** each question with a suggested answer and where it came from.

## Your data

- The suite is a set of written instructions for Claude. It contains no program and no server, and sends nothing to the author.
- It runs in your own Claude account and sees only what your connected accounts can see. In Slack that can include your private channels and direct messages, because decisions are often made there.
- Changes in Jira and Confluence appear under your name, and the history of the issue or page shows what was there before.

Details are in the [privacy policy](PRIVACY.md).

## Your settings

The first run saves your Jira site, teams and naming as a small skill of your own, `product-owner-skill-suite-settings`. To change something, just say so: "Platform is a serving team, update my settings."

The first question is how your teams are cut, because it decides how work is split:

- **By feature** (Search, Checkout): an Epic usually belongs to one team; stories are slices of user value.
- **By layer** (Backend, Web): an Epic involves several teams; stories are split per team.
- **Mixed:** some teams build features, others serve them, like a platform or design team.

## Limits

- Creating Slack channels and ranking the Jira backlog stay manual.
- On Miro's free plan, a new board can make your oldest editable board view-only; the skill warns you first.
- Google Drive search only finds what you've given Claude access to. Otherwise, attach the notes to the chat.

## More

- [Guide](docs/guide.md): rolling it out to a team, Claude Projects, adapting the formats, how the repository works, what has been tested
- [Test kit](examples/acme-bookings/): a fictional company with sample content and test scenarios, to try the suite on a sandbox
- [Changelog](CHANGELOG.md)

Something doesn't work, or you have an idea? [Open an issue](../../issues).

[MIT licence](LICENSE) · Fabian Pfannes · [LinkedIn](https://www.linkedin.com/in/fabian-pfannes-1558a8aa/)
