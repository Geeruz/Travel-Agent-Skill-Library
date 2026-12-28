---
name: route-discovery
description: Finds and compares the best routes between a user's origin and destination across road, rail, air, bus, ferry or mixed modes, with distance, duration, cost, toll, stop, terrain and reliability trade-offs. Use when a trip needs transport options or the user asks for the best way to get from A to B.
---

# Route Discovery and Comparison

Produce 2–4 genuinely different, ranked route options and recommend one.

Follow [source-policy](../../shared/source-policy.md) and return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Required: origin, destination
- Helpful: dates/time window, mode(s), vehicle type (car/SUV/EV/bike/bus), number of travellers, budget, priorities (fastest / cheapest / scenic / safest / fewest changes), mandatory waypoints, constraints (no night driving, no ghat roads, wheelchair access)
- Missing inputs: assume a sensible default (fastest door-to-door by the most common mode), state it in `assumptions`.

## Procedure

1. **Normalise places.** Resolve origin/destination to precise locations (city + region + country, coordinates). Disambiguate same-named places; ask the user only if ambiguity changes the route.
2. **Identify candidate modes.** For distances under ~300 km consider road and rail first; 300–800 km add overnight rail/bus; over ~600 km or across water consider air. Include multimodal combos (e.g. train + taxi).
3. **Gather route data** (prefer in this order):
   - T1: official rail/airline/bus operator timetables and booking sites, national highway/transport authorities (road classes, tolls, closures), official ferry operators.
   - T2: routing APIs and maps (Google Maps Platform / Routes API, HERE, TomTom, OSRM/OpenStreetMap), aggregated timetable sites for rail/flights.
4. **Build alternatives that differ meaningfully** (different highway/corridor, different mode, different gateway airport/station), not minor variants of the same road.
5. **Compare** on every option:
   - distance, typical and worst-case duration (not just the optimistic figure)
   - door-to-door time including transfers/check-in/last mile
   - cost: fuel/energy, tolls, fares (note currency and fare date), parking
   - terrain/road quality, ghat/mountain sections, night-driving share, rest-stop/fuel/EV-charging availability
   - reliability exposure: known choke points, seasonal closures (monsoon, snow), level crossings, ferry schedule dependency
   - comfort/safety/accessibility for this traveller profile
   - booking lead time and availability (for trains/flights/buses)
6. **Rank** using the user's stated priorities; if none, weigh time 35 / cost 25 / reliability 25 / comfort & safety 15, and say so.
7. **Flag hand-offs** for the router: list the candidate road routes and waypoints so historic-traffic-analysis, future-traffic-prediction and weather-forecast-alerts can run on them.

## Output

Use the output contract. Additionally include a comparison table:

| Option | Mode | Distance | Typical time | Worst-case | Cost | Key risks | Best for |
|--------|------|----------|--------------|------------|------|-----------|----------|

and a `recommended_route` with reasoning and a `fallback_route`.

Put waypoints for each road option in `findings[].applies_to` or a `route_geometry_summary` list (named waypoints / highways) for downstream skills.

## Quality checks

- Each option has at least one source and a retrieval date.
- Durations are labelled as typical vs. live vs. worst-case.
- Tolls/fares are not quoted without a source and date; otherwise report as a gap.
- Don't recommend a route that crosses a known closure or restricted area (check with T1 authorities).
- Never present a single option; if only one exists, say why.
