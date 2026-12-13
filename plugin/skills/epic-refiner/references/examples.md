# Examples: passages from good Epics

Four passages from refined Epics of the fictional *Acme Bookings*, written as **frozen snapshots**, not
as pointers to live tickets. They illustrate the format as it stood when they were judged good, and
nothing here overrides `format-contract.md`. Each is included for one specific quality,
named below — none is a "canonical Epic" and none should be imitated wholesale.

### Excerpt A — EPIC-140, Why · Customer & Business Value

*Why this one: it names the trade-off being removed rather than the feature being added, which is the
single hardest part of a Why to get right.*

> Lower-performing hotels can't be promoted today without being forced to the top of the search
> results, because a campaign always applies the ranking boost. That makes campaigning weak hotels
> unattractive — they'd consume top placements that better-rated hotels have earned. A per-campaign
> switch to run *without* the ranking boost removes that trade-off.
>
> **Customer outcome:** Top search placements stay reserved for genuinely well-rated hotels; a
> campaigned lower performer appears in its normal, rating-sorted position instead.
>
> **Business outcome:** Marketing can run campaigns on lower-performing hotels to lift their bookings
> without sacrificing the placement — and bookings — of better-performing ones.

The shape: the constraint, why the constraint is costly, what the change removes. Then the two outcomes,
each one sentence, customer before business. No mechanism, no scope list.

### Excerpt B — EPIC-138, Decisions

*Why this one: every entry is a choice plus the road not taken plus attribution. Nothing restates a rule
the ACs already carry.*

> - **IDs are display-only, plain text — no deep link, no searchability.** The column exists so support
>   agents can find the specific email and confirm the customer received/opened it (driven by customers
>   contacting support about missing confirmations). Deep link and admin-tool search were considered
>   and dropped; can extend later. *(Head of Support, 2026-08-06)*
> - **Booking ID is sufficient; no price shown.** Support uses the Booking ID in the bookings view to
>   look up the details. *(Head of Support, 2026-07-28)*
> - **The schedule-change email carries the Booking ID.** The requirements list predates that email
>   template. *(Head of Support, 2026-07-28)*

Note the second and third entries: both are one line of choice plus one line of reason. The reason is
*why the choice was made*, not a restatement of what the AC requires.

### Excerpt C — EPIC-131, Cross-Team

*Why this one: service-level sub-headings under a team, one bullet per piece of work, each bullet naming
a concrete artifact.*

> **🔵 Backend**
>
> *Admin tool*
> - Extend the campaign editor with booking-interval and max-discounts inputs.
> - Send the new conditions to the loyalty service.
>
> *loyalty-service*
> - Save the extended loyalty conditions (booking interval and max discounts).
> - Extend the VoucherRedeemed event sent to checkout with: the list of all bookings eligible for a
>   discount, the interval, and the max-discount cap.
>
> **🟡 Platform**
>
> *checkout-service*
> - Consume the extended VoucherRedeemed event from the loyalty service.
> - Extend the booking match from a single booking to a repeating interval.

The sub-headings are what make a four-team section readable: a team that touches two services gets two
groups, not one long list. Compare EPIC-140's single semicolon-joined bullet covering both the campaign
editor and the ranking engine — same information, unreadable at review speed.

### Excerpt D — EPIC-131, Examples · Configuration Combinations

*Why this one: it fixes the incidental values so the combinatorial axis is the only thing varying, and
the last row makes an interaction visible that no AC states on its own.*

> *Interval fixed at "every 5th booking" and amount at "€10" for illustration; both are configurable.*
>
> | # | On sign-up | On repeat booking | Max discounts | Result |
> | --- | --- | --- | --- | --- |
> | 1 | ✅ | — | 1 | €10 off the first booking only *(unchanged from EPIC-112)*. |
> | 3 | — | ✅ | 3 | €10 off bookings 5, 10, 15, then stops. |
> | 5 | — | ✅ | 999 | €10 off every 5th booking for the account's lifetime — all 999 honoured even if the campaign later expires. |

The italic preamble is load-bearing: without it a reader takes "€10" and "every 5th" as the spec rather
than as illustration.
