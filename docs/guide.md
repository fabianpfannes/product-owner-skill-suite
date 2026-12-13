# Guide

Everything beyond [getting started](../README.md#get-started).

## Roll it out to a team

Fill in the settings once, and nobody on the team sees the setup questions:

1. Copy [`shared/settings-template.md`](../shared/settings-template.md) and fill it in, or take the settings from your own first run.
2. Build (Python 3.9+, standard library only):

   ```
   python scripts/build.py --settings my-team.md
   ```

3. Share `dist/product-owner-skill-suite.plugin`; everyone uploads it under **Plugins > Add > Upload plugin**.

Keep the filled file out of version control.

## Where settings come from

The skills use the first one they find:

1. A file named `product-owner-skill-suite-settings.md` in the chat, the Claude Project or the working folder. Use it to override your settings for one project.
2. The skill `product-owner-skill-suite-settings`, which the first run creates. In Claude Code it's saved to `~/.claude/skills/product-owner-skill-suite-settings/`.

The settings also have a Lessons section. When a run teaches something new, such as a quirk of your Jira, the skill offers to record it there.

## In a Claude Project with a coordinator

You don't need a Project. If you use one, it usually has a coordinator (a beta): the project conversation hands work to threads, and the skills run in a thread. Paste this under **Project settings > General > Project instructions**:

```
Epic and story work uses the Product Owner Skill Suite: epic-refiner, story-refiner,
miro-discovery-template and epic-synthesizer.

In the project conversation: always start a thread for such a request, one per
issue, and pass my words on unchanged. Don't do the work yourself, and don't
approve anything for me. When a thread has questions or a draft to approve, don't
ask me here: tell me which thread to open and answer in.

In a thread: load the matching skill before anything else and follow it. If the
skill or Jira isn't available, say so and stop; don't improvise. Ask me your
questions and show me drafts in the thread. Any clear go-ahead I type there
("yes", "ok", "push") approves the draft I just saw; nothing else does.
```

Answer questions and approve drafts inside the thread, not in the project conversation.

## Adapt it

- **Section formats:** edit `references/format-contract.md` in both refiners **and** `references/template.md` in the synthesizer together. They are one contract.
- **Board layout:** edit `references/frame-structure.md` in the board builder and the frame names the synthesizer reads.
- **Shared behaviour** (approval, reading sources, questions, writing to Jira) and the first run: edit the files in `shared/`, then run `python scripts/build.py`. It copies them into every skill, because a skill in the Claude app can only count on the files in its own folder. Never edit the copies.
- [`docs/lessons-learned/`](lessons-learned/) records why each rule exists. Read it before removing one.

## Repository layout

```
.claude-plugin/marketplace.json   makes the repository installable
plugin/                           the plugin, for the Claude app and Claude Code
  skills/                         the four skills
shared/                           rules, first run and settings template (copied into each skill)
scripts/build.py                  copies shared files, checks everything, builds dist/product-owner-skill-suite.plugin
scripts/validate.py               the checks on their own
examples/acme-bookings/           test kit
docs/lessons-learned/             why each rule exists (not shipped)
docs/icon.png, docs/icon.svg      the icon; kept out of plugin/, because Claude's plugin directory refuses images there
docs/banner.png                   the README's banner, also the repository's social preview
```

## What has been tested

Against a real sandbox with Jira, Confluence, Slack, Miro and Google Drive, in scripted Claude Code sessions:

- the first run and the saved settings
- mixed teams and feature teams from start to finish: setup, creating an Epic, splitting it into stories, the status page, including the writes to Jira
- teams by layer: splitting an Epic into stories, as drafts
- refining a story, and creating a status page in Confluence
- approval: a change together with the go-ahead, approving only some of the drafts, and an issue someone else edited in the meantime
- building a Miro board, then folding the results of a mock discovery session back into the Epic and the board, including a decision that contradicted a story
- working with only Jira connected

In the Claude app, the current version refined a story from the first question to the push to Jira. An earlier version also ran the first setup there, updated a status page, refused to delete an issue and worked in a Claude Project with a coordinator.
