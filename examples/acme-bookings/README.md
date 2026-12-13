# Test kit: Acme Bookings

A fictional company to try the suite on, and a set of test scenarios with expected behaviour. Use it to see how the skills work before pointing them at your real Jira, or to check that a change to a skill didn't break anything.

**Acme Bookings** is a travel-booking product. Four teams receive work:

| Team | Jira project | Owns |
|------|--------------|------|
| Backend | `BE` | Booking and loyalty services, admin tool |
| Web | `WEB` | Customer-facing web app |
| Platform | `PLAT` | Checkout and payment services, infrastructure (incl. email and push notifications) |
| Design | `DESIGN` | UX/UI |

Epics live in the `EPIC` project.

## What's in here

| File | What it is |
|------|------------|
| [`sandbox-setup.md`](sandbox-setup.md) | How to set up free Jira, Confluence, Miro, Slack and Google Drive accounts for testing |
| [`settings.md`](settings.md) | Optional settings for the sandbox, so runs are reproducible; scenario 0 runs without them |
| [`seed/`](seed/) | Content to paste into the sandbox: a rough idea, a messy Epic with comments, a story, a Slack thread, a meeting transcript |
| [`scenarios.md`](scenarios.md) | Ten test scenarios: the prompt to type, what has to be set up first, and what good behaviour looks like |

## Three ways to use it

1. **No tools connected (5 minutes).** Paste a seed file into a chat with the skills enabled and run scenarios 1, 2, 3, 5 and 8 from `scenarios.md`. This tests the judgement work: when to draft and when to ask, format, "never invent", the interview path, and the fallbacks when tools are missing.
2. **Jira and Confluence sandbox (about an hour to set up).** Follow `sandbox-setup.md` up to step 3, then run every scenario that doesn't need Miro, Slack or Drive. This tests reading and writing for real: setup mode, two-step creation, links, Confluence publishing, update mode.
3. **Full workflow.** Add Miro, Slack and Google Drive (steps 4 to 6 of the setup) and run all scenarios, including closing the discovery loop.

## Recording results

For each scenario, `scenarios.md` lists checks. Tick what passed, note what didn't, and keep the chat. A failed check is either a bug in a skill (fix the skill, and record why in `docs/lessons-learned/`) or a gap in the expected behaviour (fix the scenario).
