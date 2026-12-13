# Seed 2: messy legacy Epic (for scenario 2, "refine an Epic")

Create this as an Epic in `EPIC` (or paste it into the chat when no tools are connected). Add the two comments at the bottom as Jira comments.

*Designed to test:* the source sweep (a vendor link that can't be opened), triage going **Red** because a comment contradicts the description, the interview with suggested answers and provenance, dependency ordering, and — after the answers — Migration Notes for content with no home (the "First steps" block, the stale quote-tool note).

---

**Summary:** Group bookings (10+ rooms)

**Description:**

Group bookings

Currently groups (weddings, sports teams, company offsites) call the sales team and we book everything manually via email with the hotels. This takes forever and we lose groups to competitors.

Requirements:
1. Customer can request 10+ rooms at one hotel for the same dates
2. add group_flag + group_size to the booking table, new GroupRequest entity
3. Use HotelHub allotments API to hold the rooms, see https://docs.example.com/hotelhub/group-allotments
4. Sales gets notified and can approve/reject in the admin tool
5. Corporate customers can pay by invoice
6. Group discount configurable per hotel (5-15%)
7. email confirmations

First steps:
Backend will build the GroupRequest model and the HotelHub integration, and the admin tool approval screen. Platform needs to do the invoice payment method in checkout and the emails. Web does the request form, probably a multi-step form. Design should look at the form first.

Old note: maybe use the old quote tool (QuoteMaster) for the quotes for now?

Q3? 

---

**Comment 1** — Head of Sales, 2026-10-14:

> Just to confirm from Monday's call: corporate invoicing is NOT part of this Epic, that comes with the B2B Epic in Q2.

**Comment 2** — Backend lead, 2026-10-20:

> HotelHub only holds rooms for 72h, after that the hold expires automatically. We need to decide what happens to group requests that sales hasn't approved by then.
