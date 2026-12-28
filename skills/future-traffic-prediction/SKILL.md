---
name: future-traffic-prediction
description: Estimates traffic conditions on a route for specific future dates and times, using historic patterns, scheduled events, holidays, roadworks and weather, then recommends departure windows and alternative routes. Use after route-discovery and historic-traffic-analysis, or when a user asks when to leave or which road to take.
---

# Future Traffic Prediction

Turn historic patterns and known upcoming factors into a **departure-time and route recommendation** with honest uncertainty.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Route candidates (from [route-discovery](../route-discovery/SKILL.md))
- Historic patterns (from [historic-traffic-analysis](../historic-traffic-analysis/SKILL.md)); if not available, gather the minimum yourself
- Travel dates, flexible window, vehicle type, traveller constraints (avoid night driving, children, etc.)
- Forecast context if available (from [weather-forecast-alerts](../weather-forecast-alerts/SKILL.md))

## Procedure

1. **Collect forward-looking drivers** (T1/T2):
   - Public holidays, long weekends, school calendars, exam dates
   - Festivals, pilgrimages, sports events, concerts, political rallies/elections, exhibitions on or near the route (official event and municipal/police notices)
   - Scheduled roadworks, planned closures, diversions, toll or truck-ban rules (highway authority / traffic police)
   - Forecast weather on the corridor (rain, fog, snow) that depresses speeds or closes passes
   - Predictive features from providers: Google Maps/Routes API with `departure_time` in the future, TomTom/HERE predictive routing, where accessible
2. **Estimate per route and per departure slot** (e.g. every 2 h across the window): expected duration range (optimistic / likely / pessimistic) based on historic delay multipliers adjusted for the drivers above. Show the method; this is an `estimate`.
3. **Choose recommendations**:
   - Best departure window and the one(s) to avoid
   - Best route for each window (the route that is best at 06:00 may not be best at 17:00)
   - Rest-stop timing and fuel/charging plan if the drive exceeds ~4 h
   - A fallback route and a trigger to switch (e.g. "if the primary has > X min delay or closure at checkpoint Y")
4. **State the confidence** and what would change it (e.g. a forecast not yet issued; an event schedule not yet published).
5. **Set a re-check time**: live traffic is the final arbiter. Recommend checking T-24 h and T-1 h before departure.

## Output

Use the output contract plus:

| Route | Depart | Likely duration | Range | Confidence | Main risk |
|-------|--------|-----------------|-------|------------|-----------|

- `recommended_departure`, `avoid_windows`, `fallback_plan`, `recheck_schedule`
- Every number is labelled `estimate` with confidence; none is presented as a guarantee.

## Quality checks

- Don't predict beyond what the data supports. If no historic data was found, use `low` confidence and say it is based on general corridor behaviour.
- Predictions must name the drivers (holiday, event, weather) that move them.
- Surface safety-critical items (closures, landslide-prone sections, night driving through wildlife/ghat areas) as `risks`.
