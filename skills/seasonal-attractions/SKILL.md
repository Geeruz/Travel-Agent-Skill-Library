---
name: seasonal-attractions
description: Finds what is especially worth experiencing at a destination during the travel window, including seasonal attractions, festivals, treks, wildlife seasons, food specialities, exhibitions and events that are actually open or happening on those dates, with permits and booking requirements. Use when planning what to do or choosing the best time to visit.
---

# Seasonal Attractions and Events

Identify what is **uniquely good or only available** in the travel window, and confirm it is genuinely open/happening.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Destination and nearby radius the user is willing to travel
- Exact dates or month/season (flexible windows welcome)
- Traveller profile: interests, fitness, children/seniors, budget
- Optionally conditions from [destination-climate](../destination-climate/SKILL.md) and [weather-forecast-alerts](../weather-forecast-alerts/SKILL.md)

## Categories to cover (skip those not relevant)

- **Festivals and cultural events**: religious, harvest, music, film, food festivals, fairs, processions
- **Nature**: blooms, waterfalls at full flow, fall colours, aurora, snow, bird migrations, turtle nesting, whale/wildlife seasons and safari zone openings/closures
- **Adventure**: treks, passes, rafting, diving, skiing, paragliding; their season windows and difficulty
- **Food and drink**: seasonal produce, harvest dishes, regional specialities, food trails
- **Exhibitions, shows, sports and markets**: dated events, special exhibits, night markets
- **Heritage and sites**: places with seasonal hours, light-and-sound shows, special openings

## Procedure

1. **Build the candidate list** from T1 first: tourism board event calendars, park/forest-department notices, heritage authority pages (e.g. ASI, UNESCO), festival organisers' official sites, ministry/state tourism portals, official wildlife-season and safari-zone notices.
2. **Add T2**: guidebooks, established travel and local news, reputable event platforms, trek/operator organisations with published seasons.
3. **Verify each candidate**:
   - exact dates for the year in question (festival dates often follow lunar calendars; confirm the current-year date)
   - is it open/running? Check closures, maintenance, quota or ban periods (e.g. park closed during monsoon)
   - tickets, permits, quotas and lead times (trek permits, safari bookings, timed-entry slots)
   - cost, duration, fitness/age requirements, accessibility
   - location relative to the user's route/base so the itinerary stays feasible
4. **Rank** by fit with the user's interests, uniqueness to the season ("only now"), effort/logistics, and reliability (weather-dependent items flagged).
5. **Flag trade-offs**: crowd surges and price hikes during major festivals, accommodation sell-outs, noise/overtourism, religious observances that close shops or restrict behaviour (coordinate with [local-sentiment](../local-sentiment/SKILL.md)).
6. **Provide alternatives** for weather-dependent or sold-out options.
7. If verified sources are thin for a niche or hyperlocal event, list it as unverified in `gaps` or request consent for T3 per the source policy.

## Output

Use the output contract plus:

| Attraction / Event | Type | Dates (this year) | Verified by | Booking / permit | Cost | Best for | Weather-sensitive | Notes |
|--------------------|------|-------------------|-------------|------------------|------|----------|-------------------|-------|

and three lists: `must_do_this_season`, `good_if_time_permits`, `skip_this_season` (e.g. closed or poor-season options and why).

## Quality checks

- Never list an event with a date that isn't confirmed for the target year; mark as "date unconfirmed".
- Include source and retrieval date for every date, price and permit rule.
- Confirm that trek/wildlife items are actually accessible given current conditions.
- Distinguish "famous" from "worth it in this window".
