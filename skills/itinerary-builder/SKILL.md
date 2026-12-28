---
name: itinerary-builder
description: Combines the outputs of the selected travel skills (routes, traffic, climate, forecasts and alerts, local sentiment, tourist reviews, seasonal attractions) into a practical, day-by-day itinerary with timings, bookings, contingencies and a verified-sources appendix. Use last, after skill-router has run the needed analysis skills, or when the user asks for a trip plan or tour booking guidance.
---

# Itinerary Builder

Turn skill findings into a **realistic, safe, bookable plan**. This skill does no new research beyond filling small gaps; it integrates, reconciles and schedules.

Follow [source-policy](../../shared/source-policy.md). Consume the [output-contract](../../shared/output-contract.md) blocks from the other skills. Invoked by [skill-router](../skill-router/SKILL.md).

## Inputs

- `run_mode`: `plan`, `route` or `all` (set by the router; see its [Run modes](../skill-router/SKILL.md#run-modes))
- `request_profile` (origin, destination(s), dates, travellers, budget, interests, mode)
- Output blocks from whichever skills ran, plus `skills_skipped` with reasons
- `open_consent_requests`

Work only with outputs that exist. Never imply a check was done if its skill was skipped.

## Output by run mode

| `run_mode` | Produce | Must not include |
|------------|---------|------------------|
| **plan** | The day-by-day plan for the destination (format below), **without** the origin→destination leg. Day 1 starts at an assumed or user-given arrival time; state that assumption. | Route comparisons, traffic estimates, tolls, departure windows |
| **route** | A **route brief** (format below). No day plan. | Attractions, hotels, reviews, local-sentiment, daily itinerary |
| **all** | The full itinerary, including travel legs on the first and last days (and any transfers) scheduled with S2's departure windows and buffers | – |

Steps 3–8 below apply as written to **plan** and **all**. In **route** mode, use only the safety and feasibility parts (step 2, items 1–2), the contingency and re-check steps (6, 8), and tolls/fuel from step 7.

### Route brief format (route mode)

```
# <Origin> → <Destination> – <date>
## Recommendation
- Route, distance, expected time range, best departure window, estimated toll/fuel cost
## Alternatives and when to switch
| Option | Distance | Typical | Worst case | Cost | Risks | Switch trigger |
## Traffic outlook
- Historic pattern, predicted peaks, hotspots (with source and confidence)
## En-route alerts and weather (corridor)
- Official alerts, closures, ghat/pass/fog hazards (T1 sources)
## Stops and logistics
- Fuel/charging, rest stops, FASTag/toll notes
## Contingency and re-check schedule
## Gaps & Sources
```

## Procedure

1. **Normalise inputs.** List what each skill concluded; note conflicts (e.g. a seasonal festival vs. a red alert; a "best route" vs. a forecast landslide zone).
2. **Apply constraints in priority order**:
   1. **Safety**: alerts, closures, legal/cultural rules, night-area advice
   2. **Feasibility**: opening days, permits, quotas, travel times with traffic buffers
   3. **Traveller fit**: pace, age, mobility, children, budget
   4. **Value**: seasonal highlights, tourist-experience verdicts, cost
   5. **Delight**: scenic detours, local food, flexible time
3. **Resolve conflicts explicitly.** When skills disagree, prefer T1 over T2, fresher over older, and the more cautious option for safety. Record the decision under `decisions`.
4. **Sequence**:
   - Place travel legs at the recommended departure windows from [future-traffic-prediction](../future-traffic-prediction/SKILL.md); add buffers (≥ 20–30 % on mountain/ghat legs, more on festival days).
   - Put weather-sensitive activities on the best forecast days; weather-proof items as fallback.
   - Align events and festivals to confirmed dates; schedule the busiest sites at off-peak hours from review findings.
   - Respect cultural calendar (prayer times, closed days) and local-sentiment guidance on conduct and areas.
   - Cap driving at sensible daily limits (~6–7 h for most travellers, less with children/seniors); avoid night driving on risky roads.
   - Keep realistic pacing: 2–3 major activities per day for most groups.
5. **Add booking guidance** (advanced tour booking): what to book, in what order, lead time, refundable vs. non-refundable, permits and ID needed, official booking channel links (T1 first), cancellation windows aligned with forecast re-checks, insurance suggestions. Never claim a booking has been made.
6. **Build contingencies**: Plan B for each weather-dependent or sold-out item, alternate route and triggers to switch, buffer days, emergency contacts and nearest hospitals for remote legs (T1 sources).
7. **Budget**: itemise only sourced costs (tickets, tolls, fares, stays); mark estimates; give a range, plus a contingency percentage.
8. **Schedule re-checks**: forecasts/alerts at T-72 h, T-24 h; live traffic at T-1 h; and any pending consent-based items.

## Output format (plan and all modes)

```
# <Trip title> – <dates>
## At a glance
- Route, total distance/time, best departure, weather outlook, overall risk level, est. budget
## Key warnings
- Active alerts, closures, cultural/legal must-knows (with source)
## Day-by-day plan
### Day N – <date> – <theme>
| Time | Activity / travel leg | Location | Notes (traffic, weather, booking) | Source |
Plan B for the day:
## Bookings checklist
| Item | Official link | Book by | Refundable | Status |
## Budget
## Contingency plan
## Decisions & trade-offs
## Re-check schedule
## Gaps & open questions
## Sources
(list grouped by tier; T3 shown separately and only if user consented)
```

## Quality checks

- Every time, price, date and rule in the plan traces to a finding or a labelled assumption.
- No safety-critical statement rests on T3.
- Travel times include the traffic-based range, not only the optimistic figure.
- Skipped skills are listed with reasons; missing checks are declared in `gaps`.
- If a critical alert makes the trip unsafe, lead with that and recommend delaying or re-routing, rather than producing a normal itinerary.
- Present T3-derived items in a distinct, labelled section (`Community opinions (unverified, shared with your consent)`).
- Keep the plan concise and scannable; link to details instead of dumping all findings.
