# Seed 4: Slack thread (for scenarios 6 and 7)

Post these messages in the Epic's channel (`#epic-<n>-saved-searches`, with the Epic's real number) after scenario 1 has created the saved-searches Epic. Post them from one account and start each with the speaker's name, as written. In a no-tools run, paste the thread into the chat instead.

*Designed to test:* a decision with a named decider and date (the threshold), a statement that sounds decided but was never confirmed by the PO (email-only for v1 — should become an Open Question with a "leaning toward" status, or a Decision only if the skill can name who decided), and a genuinely open question (price history).

---

**Alex (PO):** Quick one on price alerts: do they trigger on any price drop, or only above a threshold?

**Sam (Backend lead):** Only above a threshold, otherwise we spam people with 2-euro drops. I'd say 5% or €10, whichever is bigger.

**Alex (PO):** Agreed, let's go with that. Decision: alerts only fire when the price drops by at least 5% or €10, whichever is bigger.

**Robin (Platform lead):** Email should be fine for v1 anyway. Push needs the mobile app, which won't be ready before Q3.

**Jordan (Design):** Do we show the price history on a saved search? I don't think we've decided that.
