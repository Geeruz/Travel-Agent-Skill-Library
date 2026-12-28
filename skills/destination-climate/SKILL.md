---
name: destination-climate
description: Explains the usual (climatological) weather at a destination during the intended travel period, including seasonal patterns, temperature and rainfall ranges, humidity, daylight, and the frequency of extreme events such as monsoon, cyclones, heat waves, snow or fog. Use when choosing when to visit or to set expectations for dates beyond the forecast horizon.
---

# Destination Climate (Seasonal Weather Patterns)

Describe what the weather is **normally** like at the destination in the travel window and how often it turns extreme. This is **not** a forecast; see [weather-forecast-alerts](../weather-forecast-alerts/SKILL.md) for that.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Destination (and sub-areas if altitude or coast changes conditions: valley vs. summit, coast vs. interior)
- Travel dates or month/season; if flexible, the candidate months
- Activities (trekking, beach, sightseeing, wildlife, photography) to judge relevance

## Procedure

1. **Source climate normals** (30-year, ideally the latest WMO normals):
   - T1: national met service climatology (IMD, NOAA/NCEI, Met Office, JMA, BoM, etc.), WMO.
   - T2: Open-Meteo historical data, ECMWF ERA5 reanalysis summaries, Meteoblue climate, World Bank Climate Knowledge Portal, reputable climate pages.
2. **Report for the travel window**:
   - mean/min/max temperature (day and night), "feels like" extremes where heat index or wind chill matters
   - rainfall total and number of rainy days; monsoon onset/withdrawal dates
   - humidity, wind, visibility/fog, snow depth/line
   - sunrise/sunset and daylight hours
   - UV index and sea/water temperature if relevant
3. **Extreme-weather frequency** for that window: cyclone/typhoon/hurricane season, floods, landslides, heat waves, cold snaps, dust storms, wildfire smoke, avalanche risk. Express as recurring frequency (e.g. "heavy rain days ≥ 64.5 mm occur in about X of 10 Julys") and cite recent notable events with dates.
4. **Recent trend**: note if the last 5–10 years differ materially from the normals (e.g. shifting monsoon timing) when sources support it.
5. **Activity fit**: translate into practical implications: best months, shoulder months, months to avoid, suitable clothing and gear, activities that become impractical.
6. **If dates are flexible**, provide a month-by-month comparison table.

## Output

Use the output contract plus a table:

| Month/Window | Temp (min–max) | Rain (mm / days) | Humidity | Daylight | Extreme-event risk | Suitability |
|--------------|----------------|------------------|----------|----------|--------------------|-------------|

State the climate period used (e.g. 1991–2020) and mark all numbers `fact` (published normals) or `estimate` (derived).

## Quality checks

- Never present normals as a forecast; add "re-check with forecast within 16 days of travel".
- Include altitude/microclimate caveats where they apply.
- Distinguish **average** from **range**; averages hide extremes.
- Cite the data period and station/grid location.
