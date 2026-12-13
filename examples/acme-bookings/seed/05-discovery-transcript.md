# Seed 5: discovery meeting notes (for scenario 6)

Put the text below into a Google Doc titled `Discovery: Saved searches - <today's date>`. In a no-tools run, paste it into the chat instead.

*Designed to test:* reading the transcript as a first-class source, a decision with named deciders, a new open question with an owner, a risk (which belongs on the board as violet, not in Decisions), and a business question that needs another department.

---

Discovery: Saved searches - meeting notes (auto-generated)

Attendees: Alex (PO), Sam (Backend lead), Robin (Platform lead), Jordan (Design)

Summary
- The team discussed limits, alert duration and the supplier price feed for saved searches with price alerts.

Discussion and outcomes
- Limit per customer: Alex proposed a maximum of 10 saved searches per customer to keep the price-check job affordable. Sam agreed; the team settled on 10.
- Alert duration: unclear how long alerts should run. Options raised: until the check-in date, or a fixed 90 days. Alex to decide after checking with Marketing.
- Price feed: Robin warned that the supplier's price API is rate-limited (roughly 1 request per hotel per hour on our contract). A daily check for all saved searches might hit the limit during peak season. No decision; Robin to get the exact contract limits.
- Consent: Jordan asked whether price-alert emails count as marketing emails that need separate consent. Nobody knew. Needs Legal.

Action items
- Alex: decide alert duration (with Marketing)
- Robin: get the supplier's exact rate limits
- Alex: ask Legal about consent for alert emails
