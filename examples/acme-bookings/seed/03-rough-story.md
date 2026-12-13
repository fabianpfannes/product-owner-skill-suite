# Seed 3: implementation-voiced story (for scenario 5, "refine a story")

Create this as a story in `BE`, with the Group bookings Epic from seed 2 as its parent (or paste it into the chat when no tools are connected).

*Designed to test:* ACs rewritten from the user's perspective and grouped by capability, implementation detail kept out of Decisions (it's the team's call), a short collapsed Background, and the cross-story invariant check: the description promises that customers see when their hold expires, but no Web story does that.

---

**Summary:** Group bookings: hold rooms via HotelHub

**Description:**

Implement POST /groups/hold which calls the HotelHub allotments API and stores the returned hold_id on the GroupRequest. A cron job runs every hour and releases holds older than 72h (DELETE on HotelHub). Customers see when their hold expires on the group request page (Web).

ACs:
- endpoint returns 201 with hold_id
- hold_id persisted on GroupRequest
- cron job runs hourly
- expired holds are released in HotelHub
- use the HotelHub SDK v3, not raw HTTP
