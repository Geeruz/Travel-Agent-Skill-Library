# Source Policy

All skills in this library follow this policy. The goal is **verified claims from reputable sources**.

## Source tiers

| Tier | Description | Examples | Default use |
|------|-------------|----------|-------------|
| **T1 – Official / primary** | Government, regulators, national/regional agencies, operators of the thing being described | National met services (IMD, NWS, Met Office, JMA), disaster agencies (NDMA, FEMA, GDACS), transport/highway authorities, police/traffic departments, tourism boards, park/forest departments, airline/rail/bus operators, official event sites, embassy / foreign-office advisories | Always allowed. Preferred. |
| **T2 – Established secondary** | Reputable publishers, data providers and platforms with editorial or methodological standards | Routing/traffic APIs (Google Maps Platform, TomTom, HERE, OSRM/OpenStreetMap), weather data (Open-Meteo, ECMWF, NOAA, Meteoblue), major news outlets and regional newspapers, guidebooks (Lonely Planet, Rough Guides), review platforms (Tripadvisor, Google Maps reviews, Booking, Airbnb), academic papers, UN/World Bank/UNWTO data | Allowed. Cross-check against T1 where possible. |
| **T3 – Community / unverified** | User-generated discussion with no editorial control | Reddit, Quora, random forums, anonymous blogs, social media posts, YouTube comments | **Never used silently. Ask the user first** (see below). |

Review platforms (Tripadvisor, Google reviews) are T2 for *aggregate* signals (rating distributions, recurring themes across many reviews) and must not be treated as proof of a single factual claim from one review.

## Rules

1. **Start at T1, fall back to T2.** Only go lower when higher tiers cannot answer the question.
2. **Every claim carries a source**: name, URL, and publication/retrieval date. No claim without a source goes into a finding; mark it `unverified` or drop it.
3. **Corroborate** important claims (safety, closures, alerts, legal/cultural rules, costs) with at least two independent sources or one T1 source.
4. **Freshness matters.** Record the date of each source. Flag anything older than:
   - 24 h for live traffic, alerts, closures
   - 12 months for reviews, prices, opening hours
   - 5 years for guidebook-style advice
5. **Distinguish fact, estimate, and opinion.** Use the evidence labels in [output-contract.md](./output-contract.md).
6. **No fabrication.** If data cannot be found, report the gap. Never fill it with plausible-sounding guesses.
7. **Don't launder T3.** A news article quoting a Reddit thread is still T3 evidence for that claim.

## Asking before using Reddit, Quora, or other T3 sources

T3 sources are used **only with explicit user consent for the current task**.

When T1/T2 sources leave a meaningful gap, stop and ask the user (use the `ask_user` tool when available). Use wording like:

> I couldn't find enough verified information on **<topic>** from official or established sources. Would you like me to also look at community sources such as Reddit or Quora? These are unverified opinions, so I'll label them clearly and won't treat them as confirmed facts.

Options to offer: **Yes, use community sources** / **No, stick to verified sources** / **Only for this topic**.

If the user agrees:
- Label every T3-derived item `community-opinion` / tier `T3`.
- Prefer patterns across several posts over a single anecdote.
- Never use T3 as the sole basis for safety-critical or legal statements; present them as "reported by travellers, unverified".
- Keep T3 findings visibly separated from verified findings in the final output.

If the user declines or does not answer: proceed without T3 and list the gap under `gaps`.

## Safety-critical topics

For weather alerts, natural disasters, road closures, conflict/security, health advisories and legal restrictions, use **T1 only** (T2 may support). T3 is never acceptable as a basis here, even with consent.
