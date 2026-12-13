# Privacy policy

Product Owner Skill Suite, as of 2026-12-13

**In short:** the suite is a set of written instructions for Claude. It has no program, no server and no tracking of its own, and it sends nothing to the author.

## What it reads

The suite works through the accounts you have connected to Claude, and sees only what they can see. For the task you give it, it reads:

- **Jira:** the issue, its comments, links and attachments, and related issues. On the first run also your projects, link types and sprint field.
- **Confluence, Miro, Google Drive** (if connected): linked pages, the Epic's board, and meeting notes on the topic.
- **Slack** (if connected): channels and threads on the topic. The search includes private channels and direct messages you have access to, because decisions are often made there. On the first run also channel names.
- **Web pages** linked from those sources, such as a vendor's documentation. They are opened with Claude's web tool.

These sources can contain personal data, such as the names of colleagues and what they wrote.

## What it writes

- **Jira, Confluence and Miro:** only after you approve the draft you were shown. A draft can include names and decisions found in the sources, for example who decided something in Slack. Check it before you approve: afterwards, everyone with access to that issue, page or board can read it.
- **Your settings:** the first run saves your Jira site, teams, projects, channel names and optional notes as a separate skill, `product-owner-skill-suite-settings`. In the Claude app it is a file that you save yourself. In Claude Code it is written to `~/.claude/skills/product-owner-skill-suite-settings/` on your computer.

## Who gets the data

- **The author gets none of it.** If you install the suite from Anthropic's plugin directory, Anthropic shows the author usage figures, such as the number of installs and how often each skill is used. They don't contain your content.
- **Anthropic** processes your conversations with Claude, under its [privacy policy](https://www.anthropic.com/legal/privacy) or your company's agreement with it.
- **The services you connected** (Atlassian, Slack, Miro, Google) process requests under their own policies.

## How long it is kept

The suite keeps only your settings, until you delete that skill. Your conversations, and what you approved for Jira, Confluence or Miro, stay there as long as those services keep them. Removing the plugin doesn't delete your settings.

## Children

The suite is a work tool and isn't meant for anyone under 18.

## Questions

- A question: [open an issue](https://github.com/fabianpfannes/product-owner-skill-suite/issues). Issues are public, so leave out company and personal data.
- A security problem: [report it privately](https://github.com/fabianpfannes/product-owner-skill-suite/security/advisories/new).

Changes to this policy are listed in the [changelog](CHANGELOG.md).
