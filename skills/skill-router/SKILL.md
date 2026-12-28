---
name: skill-router
description: Entry point for travel planning and advanced tour booking requests. Works in three modes - plan (trip planning without route discovery), route (route planning only), or all (route plus plan). Analyses the request, selects ONLY the travel skills needed within the chosen mode, runs them in dependency order, then hands the results to itinerary-builder. Use first for any trip, route, tour, or travel-planning question.
---

# Skill Router

You decide **which** travel skills to run for a request. Do not run everything by default; unnecessary skills waste time and dilute the plan.

Architecture:

```
User request → Skill Router → [selected skills, in parallel where possible] → Itinerary Builder
```

Shared rules: [source-policy](../../shared/source-policy.md), [output-contract](../../shared/output-contract.md).

## Run modes

Every request runs in exactly one **run mode** (`run_mode`). Not to be confused with the *transport* mode (car, train…), which the other skills call `mode`.

| `run_mode` | What the user gets | Needs |
|------------|--------------------|-------|
| **plan** | A trip plan for the destination, **with no route discovery**: days, attractions, weather, local guidance, bookings. Getting there is out of scope. | destination, dates |
| **route** | **Route planning only**: best route(s), traffic expectations, departure advice, en-route alerts. No attractions or day plan. | origin, destination, (dates for traffic) |
| **all** | Route **and** plan: the full trip, including the travel legs scheduled around traffic and weather. | origin, destination, dates |

### Choosing the mode

1. **Explicit wins.** If the user says "plan mode", "route mode", "all mode" (or clearly equivalent wording), use it.
2. Otherwise infer:
   - Only asks how to get / when to leave / which road → **route**
   - Only asks what to do / where to stay / when to go / what to see, or gives no origin → **plan**
   - Gives origin + destination and asks to "plan a trip" → **all**
3. If still ambiguous, ask once with `ask_user` (options: plan / route / all; default **all** when origin and destination are both given, otherwise **plan**). State the chosen mode in the routing note.

### Mode gate (applied before the selection rules in Step 2)

| Skill | plan | route | all |
|-------|:----:|:-----:|:---:|
| S0 route-discovery | ✗ | ✓ | ✓ |
| S1 historic-traffic-analysis | ✗ | ✓ | ✓ |
| S2 future-traffic-prediction | ✗ | ✓ | ✓ |
| S3 destination-climate | ✓ | ✗ | ✓ |
| S4 weather-forecast-alerts | ✓ destination scope | ✓ route-corridor scope | ✓ both scopes |
| S5 local-sentiment | ✓ | ✗ | ✓ |
| S6 tourist-experience | ✓ | ✗ | ✓ |
| S7 seasonal-attractions | ✓ | ✗ | ✓ |
| S8 itinerary-builder | ✓ plan output | ✓ route-brief output | ✓ full output |

A ✗ skill is **not run** in that mode, even if its trigger would otherwise fire. Record it under `skills_skipped` with reason `"outside <run_mode> mode"`. ✓ skills are then filtered by the selection rules in Step 2.

Mode notes:
- **plan**: if the user mentions an origin or a fixed route/arrival time, treat it as a **user-provided input** for the plan (e.g. "arrives 14:00"); do not research or compare routes, and do not run traffic skills. The plan covers only on-ground movement at the destination.
- **route**: stay focused. No attractions, climate summaries, reviews or sentiment. Weather matters only for the corridor (closures, ghat/pass hazards, fog, flooding), so S4 runs corridor scope only and only when travel is within its forecast horizon.
- **all**: the full pipeline; the builder schedules the travel legs using S2's departure windows.

## Skill catalogue

| ID | Skill | Answers | Folder |
|----|-------|---------|--------|
| S0 | route-discovery | What are the best routes from A to B? | [route-discovery](../route-discovery/SKILL.md) |
| S1 | historic-traffic-analysis | What was traffic like on comparable past dates, and what is it now? | [historic-traffic-analysis](../historic-traffic-analysis/SKILL.md) |
| S2 | future-traffic-prediction | What will traffic probably be like on the travel date? Which route/time is best? | [future-traffic-prediction](../future-traffic-prediction/SKILL.md) |
| S3 | destination-climate | What is the weather usually like there in that season? | [destination-climate](../destination-climate/SKILL.md) |
| S4 | weather-forecast-alerts | What does the actual forecast say, and are there alerts/disasters? | [weather-forecast-alerts](../weather-forecast-alerts/SKILL.md) |
| S5 | local-sentiment | How do locals view tourism? What are cultural sensitivities? Safe areas day/night? | [local-sentiment](../local-sentiment/SKILL.md) |
| S6 | tourist-experience | What did past visitors really experience? Complaints, value for money? | [tourist-experience](../tourist-experience/SKILL.md) |
| S7 | seasonal-attractions | What is especially worth doing in that window? | [seasonal-attractions](../seasonal-attractions/SKILL.md) |
| S8 | itinerary-builder | Combine findings into a practical plan | [itinerary-builder](../itinerary-builder/SKILL.md) |

## Step 1 – Extract the request profile

Pull these from the request; ask the user only for what blocks routing (use `ask_user`, one short form):

- **run_mode**: plan / route / all (see [Run modes](#run-modes))
- **origin**, **destination(s)** (S0–S2 need origin; S3–S7 need only destination)
- **dates / flexibility** and **today's date**
- **mode of transport** (road / rail / air / mixed / unknown)
- **trip type** (leisure, trek, wildlife, pilgrimage, business, road trip, multi-city tour)
- **traveller profile** (group size, children, elderly, mobility, budget, interests, solo/female traveller)
- **deliverable** (just info, route only, full itinerary, booking guidance)

If dates are missing but needed (S2, S4, S7), ask. If destination is missing, ask. In route and all modes, ask if origin is missing. Otherwise proceed with stated assumptions.

## Step 2 – Selection rules

First apply the **mode gate**. Then, for each skill the mode allows, evaluate its rule and select it if any trigger is true.

| Skill | Select when | Skip when |
|-------|-------------|-----------|
| **S0 route-discovery** | Origin and destination both given; user asks "how to get", "best route", "drive/train/flight from…"; any trip needing transport | Destination-only questions ("what's there to do in Hampi?"); user already fixed the route |
| **S1 historic-traffic** | Road travel (car, bus, bike) over distance, especially on holidays/weekends/peak seasons; user mentions delays, "when to leave"; route passes known choke points (ghats, city bypasses, border/toll plazas) | Air/rail-only trips; short local hops; no road leg |
| **S2 future-traffic** | Road travel on specific future dates; S1 was selected; user wants departure-time advice or alternates | No firm dates; non-road travel |
| **S3 destination-climate** | Destination known and dates (or at least a month/season) known; trip is outdoor-heavy; user is choosing *when* to go | Same-day or next-few-days trips where S4 fully covers it and no seasonal context is wanted |
| **S4 weather-forecast-alerts** | Travel start is within ~16 days of today (or the trip is under way); any mountain, coastal, monsoon, cyclone, snow, flood or heat-wave exposure; trekking/flights/ferries | Travel is >16 days away (forecasts unreliable): run S3 only and schedule a re-check; no outdoor exposure |
| **S5 local-sentiment** | Cultural/religious/tribal/protected-area destinations; overtourism-prone places; solo/female/LGBTQ+/foreign travellers; user asks about safety, etiquette, "where to stay/avoid at night"; homestays | Pure transit stops; business trips with no leisure component |
| **S6 tourist-experience** | User is choosing between places/operators/hotels/tours; asks "is it worth it", cost, crowds; booking an advanced tour | User only wants logistics (route/traffic) |
| **S7 seasonal-attractions** | Dates or season known and user wants things to do; festivals, treks, wildlife, food, exhibitions matter; itinerary requested | Pure point-to-point travel question |
| **S8 itinerary-builder** | Deliverable is a plan/schedule/itinerary/booking guidance, or ≥2 analysis skills ran | Only one informational skill ran and the user just wants that answer |

### Quick presets (starting points, then adjust)

| Request | `run_mode` | Run |
|---------|-----------|-----|
| "Best way to get from A to B" | route | S0 (+S1/S2 if road, S4 corridor if ≤16 days), S8 route brief |
| "When should I leave to avoid traffic?" | route | S0, S1, S2, S8 route brief |
| "Is it a good time to visit X?" | plan | S3, S4 (if ≤16 days), S7, S6, S8 plan output |
| "Plan a 5-day trip to X" (no origin) | plan | S3, S4, S5, S6, S7, S8 |
| "Plan a 5-day trip to X from A" | all | Full set; S8 last |
| "Is X safe / respectful to visit? Where should I stay?" | plan | S5, S6 (+S4 if near-term), S8 plan output |
| "What's on in X in March?" | plan | S7 (+S3); S8 optional |
| "Trek / wildlife trip next weekend from A" | all | S0, S4, S3, S7, S6; S1/S2 for the road leg; S8 |
| "Check conditions on my route tomorrow" | route | S4 corridor, S2 (S1 only if no live data) |

## Step 3 – Dependencies and ordering

```
Wave 1 (parallel, no dependencies):  S0, S3, S5, S6, S7, S4 (destination scope)
Wave 2 (needs S0 route candidates):  S1 and S4 (corridor scope) in parallel → then S2
Wave 3:                              S8 (needs everything selected)
```

Only the skills allowed by the run mode take part:
- **plan**: Wave 1 (S3, S4 destination, S5, S6, S7) → Wave 3. No Wave 2.
- **route**: S0 → Wave 2 (S1 ∥ S4 corridor → S2) → S8 route brief. No other Wave 1 skills.
- **all**: all three waves.

- S1 and S2 take the **route candidates from S0**. If the route is already fixed by the user, give it to them directly.
- S4 corridor scope needs **route waypoints** from S0. In **plan** mode it uses the destination only.
- S7 benefits from S3/S4 (e.g. trek viability) – pass them forward if available, but don't block on them.
- S8 runs last and only consumes outputs that exist.

Independent skills in a wave should be run in parallel (separate sub-agents where available).

## Step 4 – Dispatch

For each selected skill, give it a **task brief**:

```yaml
skill: <id>
run_mode: plan | route | all
request_scope: {origin, destination, dates, travellers, mode}   # mode = transport
weather_scope: destination | corridor | both                   # S4 only
inputs_from_other_skills: [<e.g. route candidates from S0>]
source_policy: shared/source-policy.md   # T3 not allowed unless consent_granted
consent_granted: {reddit: false, quora: false}
```

## Step 5 – Consent handling for Reddit / Quora

- Default: **no** Reddit, Quora or similar.
- Collect `consent_requests` returned by skills. De-duplicate and ask the user **once**, not once per skill.
- Re-run only the skills that asked, with `consent_granted` updated.
- Safety-critical topics (alerts, closures, legal) never use T3 even with consent.

## Step 6 – Hand off

Pass to [itinerary-builder](../itinerary-builder/SKILL.md):

```yaml
run_mode: plan | route | all
request_profile: {...}
skills_run: [S0, S3, ...]
skills_skipped: [{id: S1, reason: "air-only trip"}, {id: S0, reason: "outside plan mode"}]
outputs: [<each skill's output-contract block>]
open_consent_requests: [...]
```

The builder shapes its output by `run_mode`: plan output, route brief, or full itinerary.

If the user asked only for a single piece of information (not a plan or route brief), answer directly from the skill outputs and skip S8.

## Always tell the user

A one-line routing note naming the mode, e.g. *"Mode: all. Running route, traffic, forecast and attractions checks; skipping historic climate because you leave in 3 days."* or *"Mode: plan. Skipping route and traffic skills, as route discovery is out of scope."* This makes skipped skills transparent and correctable.

## Anti-patterns

- Running all skills "just in case".
- Running route or traffic skills in plan mode, or attractions/reviews in route mode.
- Running S4 for a trip 3 months out (use S3 and schedule a re-check).
- Asking the user many questions up front; ask only what blocks selection.
- Using Reddit/Quora without consent.
