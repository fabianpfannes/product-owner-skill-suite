# Confluence Publishing Workflow

How to safely publish a synthesis page to Confluence with human-in-the-loop control.

## Core principle: never overwrite without permission

The constraint this workflow serves, in the words of the PO it was built for: "What I want to prevent is that you make changes to important documents without me knowing and without me being able to undo them."

For Confluence, this translates to:

1. **First publication of a synthesis = create new page.** Always create new on first run for an Epic.
2. **Updates = create new version of existing page**, but only after the user explicitly confirms which page to update.
3. **Never delete pages.** If a page becomes obsolete, suggest archiving by the user manually.

## Publishing a new synthesis page

### Step 1: Confirm scope with the user

Before calling `createConfluencePage`, confirm:
- **Parent page or space.** Propose the space and default parent page from the settings (section 1) and ask: "Should this live under [default parent] in [space], or somewhere else?" If the settings say `ask`, ask without a proposal. If the user approves but doesn't name a parent, a **draft** may go under the space homepage, since only the user sees it and it can be moved: say so in the reply. Publishing directly (no draft support) waits until the user names the parent.
- **Page title.** Default: `{EPIC-KEY} · {Epic Title} — Synthesis`. Confirm before creating.
- **Whether to also notify the team in Slack.** Default: no.

### Step 2: Create the page

Create the page with the Confluence tool (e.g. `createConfluencePage`, `createConfluenceContent`):
- **As a draft** where the tool supports one (some only offer drafts for classic pages, e.g. `contentType: page` with `draft: true`). If the tool can't create drafts, say so and ask before publishing directly.
- **Format:** Markdown (`contentFormat: "markdown"`, or `body.format: markdown`) keeps the synthesis as written. If the connector offers a format guide and recommends HTML, read the guide first and convert faithfully — tables, headings and links one-to-one, the Mermaid diagram as a code block.
- `cloudId`: from the settings (section 1)

### Step 3: Verify rendering

After creation, fetch the page back with `getConfluencePage` and check:
- Mermaid block rendered as a diagram (not as code). If the settings said `discover` for Mermaid, report what you saw and tell the user what to put in the settings (`yes` / `no`); if it rendered as code, see "Mermaid doesn't render" below
- Tables are formatted
- Links work

If anything failed to render, fall back to creating with `contentFormat: "html"` or report the issue to the user.

### Step 4: Report back to user

Provide:
- The Confluence URL
- Confirmation of which sections published cleanly
- Any rendering issues observed
- A note: "To update this page later, say 'Update synthesis for [Epic key]' and I'll produce a diff against this version."

## Updating an existing synthesis page (Update mode)

When the skill runs in Update mode (see `update-mode.md`), it produces a diff and a complete updated synthesis. The Confluence publishing flow for updates is:

### Step 1: Find the existing page

The page URL should already be known from Step 0 (mode detection). If not, use `searchConfluenceUsingCql` with CQL:
```
title ~ "{EPIC-KEY}" AND type = page
```

### Step 2: Present the diff to the user

Before touching Confluence, present the diff from `update-mode.md` Step U6:
- Auto-updated sections (item-level changes)
- Source-driven proposed updates
- Unchanged sections
- Drift warnings (if any sections were manually edited AND source changed)

Include the existing page URL and current version number (from `getConfluencePage`).

### Step 3: Resolve drift (if any)

If drift was detected in human-authored sections (TL;DR, Why, Acceptance Criteria, Examples), the user must decide per section: keep the Confluence version, take the source-derived version, or merge manually. Don't proceed until drift is resolved or explicitly accepted.

### Step 4: Ask explicit permission

Ask: "Push this update to Confluence? It will create version N+1 — the old version stays in history."

Wait for explicit confirmation. Don't proceed on ambiguous answers — confirm: "To be clear: I'll create version N+1 of the existing page. Proceed?"

### Step 5: Update

Use `updateConfluencePage` with `contentFormat: "markdown"` and the full updated synthesis.

### Step 6: Verify and report

Same as new page: fetch back, check rendering, report URL and new version number.

## What NOT to do

- **Never call `updateConfluencePage` without an explicit confirmation message from the user in the current turn.** If the user said "publish it" referring to a draft 10 turns ago, ask again. Permission decays with context.
- **Never modify pages that are not the synthesis page for this Epic.** Even if the user asks "also update the Epic Hub page", treat that as a separate task and confirm separately.
- **Never delete page sections silently.** If updating, point out what's being removed before doing it.

## Edge cases

**The page is locked or you lack permissions.** Report to the user. Don't retry with different content.

**Mermaid doesn't render.** Try with `contentFormat: "html"` and a properly escaped HTML Mermaid block. If still failing, fall back to an embedded image or ask the user to install a Mermaid macro.

**The user wants to publish but the synthesis has known gaps** (empty Slack channel, incomplete Miro extraction, etc.). Mention the gaps before publishing — "This synthesis has these known gaps: X, Y. Publish anyway?"
