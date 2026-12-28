---
name: tourist-experience
description: Analyses what previous visitors actually experienced at a destination, attraction, hotel or tour operator, covering review themes, recommended attractions, common complaints, crowding, scams, and value for money. Uses reputable review platforms and editorial sources; asks before using Reddit or Quora. Use when comparing options, deciding if something is worth it, or booking tours.
---

# Tourist Experience and Reviews

Synthesise **what visitors really experienced**, weighting recurring evidence over single stories.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Destination / attraction / hotel / tour operator / specific tour package
- Travel dates or season (experiences differ by season, so filter reviews by period)
- Traveller profile and budget
- Alternatives being compared (optional)

## Procedure

1. **Collect review evidence (T2 aggregate platforms)**: Google Maps reviews, Tripadvisor, Booking.com/Agoda/Airbnb (stays), Viator/GetYourGuide/Klook (tours), airline/rail/bus rating sites, plus editorial coverage (guidebooks such as Lonely Planet, reputable travel press).
2. **Collect verified context (T1/T2)**: official ticket prices, opening hours, quotas, entry rules (tourism boards, operators, park authorities), regulator or consumer-authority registrations for tour operators (licences/accreditations), recent news on incidents or closures.
3. **Weight evidence**:
   - Prefer recent reviews (last 12–24 months) and those matching the travel season.
   - Prefer patterns across many reviews: use rating distribution and recurring phrases.
   - Down-weight suspected fake/incentivised reviews (bursts of 5★, generic phrasing, near-identical text, owner-reply-only praise) and note the concern.
   - Don't treat an individual review as a verified fact; treat it as a signal.
4. **Extract**:
   - **Highlights**: most-praised attractions/experiences and why
   - **Common complaints**: crowding, queues, cleanliness, touts/scams, hidden fees, safety, noise, service, accessibility
   - **Value for money**: typical spend (entry, food, local transport, guide), whether visitors felt prices were fair, cheaper/better alternatives
   - **Timing tips**: best time of day, avoid-days, booking-ahead needs
   - **By traveller type**: families, seniors, solo, couples, adventure seekers
5. **Booking safety** for tours/operators: check licence, refund and cancellation terms, what's included/excluded, insurance, group size, and red flags (cash-only, no written terms, pressure to prepay off-platform).
6. **Handle gaps**: if reviews are sparse or low-quality (new operator, remote site), list in `gaps` and add a `consent_requests` entry offering Reddit/Quora, per source policy. Do not query them unprompted.
7. If the user consents, include T3 as clearly separated `community-opinion` findings.

## Output

Use the output contract plus:

| Item | Rating signal (platform, n, date range) | Top praises | Top complaints | Value-for-money | Verdict for this traveller |
|------|------------------------------------------|-------------|----------------|-----------------|----------------------------|

and `worth_it` (yes / yes-with-caveats / depends / no) with reasoning for each key attraction or package.

## Quality checks

- Always report sample size and date range for rating claims.
- Never quote a rating without naming the platform and retrieval date.
- Separate subjective taste from objective issues (closed, overpriced vs. "didn't like the food").
- Flag conflicts between review sentiment and official information.
