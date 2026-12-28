---
name: weather-forecast-alerts
description: Retrieves actual weather forecasts for the requested travel dates and route, plus official warnings such as red/orange alerts, cyclones, floods, landslides, heat waves, earthquakes and other natural disasters, using only official agencies as the basis for alerts. Use for trips starting within about 16 days or already under way.
---

# Weather Forecast and Alerts

Provide **what the official forecast says** for the travel dates, and **any active or imminent hazard alerts** for the destination and the route.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format. This skill covers **safety-critical** topics: **alerts are T1-only, never T3**.

## Inputs

- Destination and route waypoints (from [route-discovery](../route-discovery/SKILL.md) if available)
- `weather_scope`: `destination` (default), `corridor` (route only: waypoints, passes, ferry crossings, no destination-activity advice) or `both`. Set by the router from the run mode: plan → destination, route → corridor, all → both.
- Travel dates and times; today's date/time
- Activities (trek, boat, flight, drive) to determine sensitivity

## Forecast horizon rules

| Days to departure | Action |
|-------------------|--------|
| 0–3 | Detailed hourly/daily forecast, nowcasts, warnings |
| 4–10 | Daily forecast with uncertainty; medium-range model comparison |
| 11–16 | Trend only; flag low confidence |
| > 16 | Do **not** forecast. Say so, point to [destination-climate](../destination-climate/SKILL.md), and set a re-check date |

## Procedure

1. **Official forecast (T1)** from the national/regional met agency (IMD, NWS/NOAA, Met Office, JMA, BoM, etc.): temperature, rain probability and amount, wind, visibility, snow, sea state. Record issue time.
2. **Cross-check (T2)** with Open-Meteo, ECMWF, Meteoblue or similar. Report disagreement between sources rather than averaging it away.
3. **Alerts and hazards (T1 only)**:
   - Met agency colour-coded warnings (e.g. IMD green/yellow/orange/red) and the validity window
   - Cyclone/tropical-storm bulletins (e.g. IMD/RSMC, NHC, JTWC)
   - Flood bulletins (river-basin authorities, e.g. CWC in India), landslide advisories
   - Earthquake/tsunami (USGS, national seismology bodies, tsunami warning centres), volcanic activity
   - Heat/cold wave, fog, dust storm, avalanche, wildfire/air-quality advisories
   - Disaster-management agencies (NDMA/SDMA, FEMA, GDACS) and government travel advisories
   - Road/pass/route closures, ferry/flight suspensions from the operator or authority
4. **Cover the route, not just the destination** (when `weather_scope` is `corridor` or `both`): check each major waypoint and mountain pass/ferry crossing. With `destination` scope, skip this and cover the destination and its activity areas only.
5. **Translate to decisions**: go / go with changes / delay / avoid, with explicit triggers (e.g. "if orange alert for X is issued, reschedule trek day"). Include gear and timing advice (start early before afternoon storms, sunrise-sunset limits).
6. **Re-check schedule**: T-72 h, T-24 h, and morning of travel (or each day for long trips).

## Output

Use the output contract plus:

| Date | Place | Forecast summary | Temp | Rain/Snow | Wind | Alert level | Plan impact |
|------|-------|------------------|------|-----------|------|-------------|-------------|

- `active_alerts` list: issuer, level, area, valid from/to, link
- `recommendation`: go / adapt / delay / avoid, with reasoning
- `recheck_schedule`

## Quality checks

- Every forecast line has an issuing agency and issue time; no un-timestamped forecasts.
- Never downplay an official alert. Report it verbatim and with its level.
- If an alert source is unreachable, say so in `gaps` and tell the user to check the agency directly. Don't guess.
- Do not use Reddit, Quora, social media or forums for any alert-related claim, even with consent.
