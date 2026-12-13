# Seed 1: rough idea (for scenario 1, "create an Epic")

Paste the text below as your message after "Create an Epic for this:". It is deliberately written the way a PO jots down an idea: incomplete, a bit unordered, one open question, one exclusion that was already decided.

*Designed to test:* setup confirmation in one round-trip, the duplicate-Epic check, ⚠️ TBD instead of invention, the dropped exclusion landing in Decisions (not in an Out of Scope section), Cross-Team per team, and the follow-up offers (Slack channel name, Miro board).

---

Saved searches + price alerts

- people search hotels for their dates, prices move a lot, they leave and come back days later and the deal is gone. support gets "the price was lower yesterday" complaints every week
- competitors (e.g. the big OTAs) let you save a search and get an email when the price drops
- we want: customer can save a search (destination, dates, guests), see their saved searches in their account, get an email when price for one of the hotels in the results drops
- marketing wants this as a re-engagement lever, the returning-visitor conversion is our weakest number
- backend has to store searches and run a price check job, platform sends the emails (we have the email service), web needs the save button + "my saved searches" page, design needs to do the UX
- how often do we check prices?? daily? no idea what the supplier API allows
- we talked about WhatsApp alerts in the roadmap meeting on 20 Nov and dropped it for now, Head of Marketing said email only for v1
- would be Q1 2027, discovery first
