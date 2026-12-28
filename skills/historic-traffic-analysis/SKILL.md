---
name: historic-traffic-analysis
description: Analyses what traffic was like on a given route during comparable past dates (same weekday, holiday, festival, school-break or season) and summarises current live conditions and incidents. Use for road trips, long drives, holiday travel and departure-time decisions.
---

# Historic Traffic Analysis

Understand **how this route behaved before** on comparable dates, and **what is happening right now**, so later skills can predict and the itinerary can schedule around known congestion.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Route candidates and waypoints (from [route-discovery](../route-discovery/SKILL.md)) or a user-fixed route
- Intended travel dates and departure window
- Vehicle type (heavy vehicle restrictions matter)

## Defining "comparable dates"

Pick 3–5 comparison periods, prioritising:

1. Same event/holiday in previous years (e.g. Diwali weekend, long weekends, Christmas–New Year, school vacation start/end, festival or pilgrimage peaks)
2. Same weekday and month in previous year(s)
3. A normal baseline weekday/weekend outside holidays (for contrast)

State which periods you chose and why.

## Procedure

1. **Segment the route** into meaningful stretches: city exits/entries, toll plazas, ghats/mountain passes, bypasses, bridges, border checks, ferry points, tourist-town approaches.
2. **Collect historical evidence**, in this order:
   - T1: traffic police / highway authority statements, toll-plaza traffic statistics, transport department data, official advisories and diversions issued in past years, road-works notices.
   - T2: traffic data providers' historical/typical-traffic features (Google Maps "typical traffic", TomTom Traffic Index/Stats, HERE, INRIX), reputable news reports of jams on those dates, published mobility studies.
   - Record the specific dates and sources.
3. **Collect current conditions** (live): live traffic from a routing/traffic provider, active incidents, current roadworks/closures, and official advisories posted in the last 24 h. Timestamp every live item.
4. **Extract patterns**: peak hours by direction, worst days, typical delay vs. free-flow (as % or minutes), recurring bottlenecks, seasonal disruptions (landslides, flooding, fog, harvest-season trucks), enforcement such as truck-ban windows.
5. **Compare to now**: is today's live condition better/worse than typical for this time?
6. **Quantify uncertainty**: note thin data or single-source numbers.

## Output

Use the output contract. In findings, include per-segment observations:

- `segment`, `period_compared`, `typical_delay`, `peak_window`, `cause`, `source`

Also supply:
- **Congestion heat table** (segment × time-of-day: low / medium / high)
- **Recurring hotspots** list
- **Current-conditions snapshot** with timestamp
- Handoff for [future-traffic-prediction](../future-traffic-prediction/SKILL.md): patterns that should carry forward

## Quality checks

- Never present typical-traffic charts from a map app as "actual" counts; label them `estimate`.
- If no historic data exists for the route, say so in `gaps` and fall back to nearby comparable corridors, clearly labelled.
- Don't cite individual social-media posts as traffic evidence. If the user wants community anecdotes, request consent per the source policy.
- Live data older than 30 minutes is stale; refresh or flag it.
