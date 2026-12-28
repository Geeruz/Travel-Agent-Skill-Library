# Output Contract

Every analysis skill (everything except the router and itinerary builder) returns the same structure, so the Itinerary Builder can combine results without guessing. Return it as a fenced `yaml` block followed by a short human-readable summary.

```yaml
skill: <skill name>
request_scope:
  origin: <optional>
  destination: <place>
  dates: <start..end or "unspecified">
  travellers: <optional: size, ages, mobility, interests>
  mode: <optional: car | train | bus | flight | bike | walk | mixed>
generated_at: <ISO-8601 date-time>
summary: <3-5 sentence plain-language takeaway>
findings:
  - claim: <one specific, checkable statement>
    evidence: <fact | forecast | estimate | opinion | community-opinion>
    confidence: <high | medium | low>
    tier: <T1 | T2 | T3>
    sources:
      - name: <publisher / dataset>
        url: <link>
        published_or_retrieved: <date>
    applies_to: <date range / place / segment>
    planning_impact: <how this should change the plan>
risks:                       # things the itinerary must respect
  - level: <info | caution | warning | critical>
    description: <text>
    source_refs: [<finding index>]
gaps:                        # what could not be verified
  - <topic and why>
consent_requests:            # T3 sources the skill wants user approval for
  - topic: <text>
    sources_proposed: [reddit, quora]
assumptions:
  - <anything assumed because input was missing>
```

## Evidence labels

- `fact` – stated by an authoritative source about something already true (e.g. official park closure dates).
- `forecast` – a model/agency prediction for a future date. Include the issuing agency and issue time.
- `estimate` – the skill's own inference from data (e.g. typical traffic delay). State the method and inputs.
- `opinion` – published opinion from a T1/T2 source (e.g. guidebook recommendation, aggregate review theme).
- `community-opinion` – T3 content, only with user consent.

## Confidence guide

- **high** – T1 source, or ≥2 independent T2 sources agreeing, and fresh.
- **medium** – single T2 source, or sources partly agree, or slightly stale.
- **low** – inference, stale, conflicting, or T3.

## Rules

- Keep `claim` to one idea per entry.
- `planning_impact` is mandatory; it is what the Itinerary Builder consumes.
- Unknowns go in `gaps`, never into `findings`.
- Do not invent URLs. If a source has no stable URL, give the name and the date accessed.
- Unit and time conventions: metric units (also give local units when relevant), 24-hour local time with time zone, ISO dates.
