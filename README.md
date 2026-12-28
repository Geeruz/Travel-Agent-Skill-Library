# Travel Skill Library

An agent skill library for travel planning and advanced tour booking. Each capability is its own skill; a router picks only the skills a request needs, and an itinerary builder combines the results.

```
User request → skill-router → selected skills (parallel where possible) → itinerary-builder
```

## Skills

| # | Skill | Purpose |
|---|-------|---------|
| – | [skill-router](./skills/skill-router/SKILL.md) | Entry point. Chooses which skills to run, in what order, and handles consent for community sources |
| 0 | [route-discovery](./skills/route-discovery/SKILL.md) | Finds and compares routes from origin to destination |
| 1 | [historic-traffic-analysis](./skills/historic-traffic-analysis/SKILL.md) | Traffic on comparable past dates plus current conditions |
| 2 | [future-traffic-prediction](./skills/future-traffic-prediction/SKILL.md) | Expected traffic for the travel date, departure windows, alternate routes |
| 3 | [destination-climate](./skills/destination-climate/SKILL.md) | Usual seasonal weather and extreme-event frequency |
| 4 | [weather-forecast-alerts](./skills/weather-forecast-alerts/SKILL.md) | Actual forecasts, red alerts, disasters (official sources only) |
| 5 | [local-sentiment](./skills/local-sentiment/SKILL.md) | Local views on tourism, cultural sensitivities, area guidance by day/night |
| 6 | [tourist-experience](./skills/tourist-experience/SKILL.md) | What visitors really experienced: reviews, complaints, value for money |
| 7 | [seasonal-attractions](./skills/seasonal-attractions/SKILL.md) | Festivals, treks, wildlife, food and events in the travel window |
| 8 | [itinerary-builder](./skills/itinerary-builder/SKILL.md) | Combines everything into a practical, bookable plan |

## Run modes

Tell the router which mode you want (or let it infer one):

| Mode | Say | Result | Skills used |
|------|-----|--------|-------------|
| **plan** | "plan mode: 4 days in Coorg, 10–13 Jan" | Trip plan for the destination. No route discovery or traffic analysis | climate, forecast/alerts (destination), local sentiment, tourist experience, seasonal attractions, itinerary builder |
| **route** | "route mode: Bengaluru → Coorg by car, 10 Jan" | Route brief: best route, traffic outlook, departure window, en-route alerts. No attractions or day plan | route discovery, historic and future traffic, forecast/alerts (route corridor), itinerary builder (route brief) |
| **all** | "all mode: plan a trip from Bengaluru to Coorg, 10–13 Jan" | Route and plan together, with travel legs scheduled around traffic and weather | everything |

If you don't name a mode, the router infers one from your request and states it, defaulting to **all** when both origin and destination are given.

## Shared rules

- [shared/source-policy.md](./shared/source-policy.md): source tiers. Official (T1) and established (T2) sources first; **Reddit, Quora and similar (T3) are used only after asking the user**, and never for safety-critical claims.
- [shared/output-contract.md](./shared/output-contract.md): the common finding format every analysis skill returns, so the itinerary builder can merge results.

## Layout

```
travel-skill-library/
├── README.md
├── LICENSE
├── COLLABORATION.md
│   ├── source-policy.md
│   └── output-contract.md
├── skills/
│   └── <skill-name>/SKILL.md
└── scripts/
    └── validate.py
```

## Using the library

Each `skills/<name>/SKILL.md` has YAML frontmatter (`name`, `description`) and can be installed as an agent skill. Copy or link the `skills/` folder into your agent's skills location (for example `.github/skills/` in a repository, or `~/.copilot/skills/`), and keep the `shared/` folder alongside it at the same relative position (`../../shared/` from each skill) so links resolve. Start requests with the router; it will call the others.

## Contributing and licence

Contributions are welcome; see [COLLABORATION.md](./COLLABORATION.md). The library is released under the [MIT License](./LICENSE).

## Adding or changing a skill

1. Create `skills/<name>/SKILL.md` with `name` matching the folder.
2. Follow the output contract and source policy.
3. Register it in the router's catalogue and selection rules.
4. Run `python scripts/validate.py`.
