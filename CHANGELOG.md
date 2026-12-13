# Changelog

All notable changes to this project are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## [1.0.2] - 2026-12-13

The skills themselves are unchanged.

### Changed

- The icon is no longer part of the plugin, because Claude's plugin directory refuses images it can't check. It is now in `docs/`.

## [1.0.1] - 2026-12-13

The skills themselves are unchanged.

### Added

- A privacy policy (`PRIVACY.md`): what the suite reads, writes and keeps.
- An icon.
- Links to the guide, support and privacy policy in the plugin's manifest.

### Changed

- The README inside the plugin now explains what you can ask, what the suite reads and writes, where your settings are saved and what to do when something doesn't work.

## [1.0.0] - 2026-12-13

First public release.

### Added

- Four skills: Epic Refiner, Story Refiner, Miro Discovery Template and Epic Synthesizer.
- One plugin for the Claude app and Claude Code, installable from this repository or as a single file built by `scripts/build.py`.
- No setup to fill in: on first use, a skill looks up your Jira site, projects, teams, Slack and Confluence, then asks only what it had to guess (which projects are teams, how teams are cut) as one-click questions, or as a short numbered list where buttons aren't available. It keeps the answers as a small skill of your own, `product-owner-skill-suite-settings`, which you can change by asking.
- Pre-filled builds for a team (`scripts/build.py --settings`), so nobody sees the setup questions.
- One set of shared rules (`shared/working-rules.md`): the working agreement, reading sources, the interview, writing to Jira and tool names. The setup has a file of its own that is read only on the first run.
- A team-model setting (`by layer`, `by feature`, `mixed`): Cross-Team sections, story splits (per team, or vertical slices of user value), synthesis pages and boards follow how the teams are cut.
- Works in Claude Projects with a coordinator (beta): Project instructions in the guide, settings are found in a Project thread, and an approval passed on by another agent never counts as the user's yes.
- `scripts/validate.py` to check the source and the built plugin.
- `examples/acme-bookings/`: a sandbox test kit with settings, seed documents, a setup guide and ten scenarios with checklists, plus a feature-team variant.
- Tool steps describe what they need and name known tools as examples, so they work with Claude app connectors and Claude Code MCP servers, and with older and newer connector versions.
- Every skill works with only Jira connected and names the sources it skipped.
- Approval before every write: any clear go-ahead counts ("yes", "ok", "push"), but only to the exact version shown; the target is re-read right before writing; nothing is created before a draft has been approved.
- Lessons from use go into the user's own settings, which survive plugin updates.
- Replies are short: the draft, what changed, what's missing, one question.
- Nothing is lost on rewrite: URLs move to Jira's Links panel, implementation notes are kept as a comment, and old text without a home goes to Migration Notes.
- Closing the discovery loop reads the Epic's own Slack channel and checks new decisions against the child stories.
