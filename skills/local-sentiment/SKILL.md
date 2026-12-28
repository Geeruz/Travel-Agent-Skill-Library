---
name: local-sentiment
description: Assesses how local residents perceive tourism in a destination, including attitudes to visitors, cultural, religious and behavioural sensitivities, overtourism friction, and which areas are recommended or best avoided by day and night. Uses official, journalistic and academic sources first; asks before using Reddit or Quora. Use for culturally sensitive, overtouristed or safety-conscious trips.
---

# Local Sentiment and Community Analysis

Help the traveller be a welcome, safe, and respectful guest by understanding the local view of tourism.

Follow [source-policy](../../shared/source-policy.md); return results in the [output-contract](../../shared/output-contract.md) format.

## Inputs

- Destination and the specific neighbourhoods/sites likely to be visited
- Travel dates (festivals, religious observances and elections change the picture)
- Traveller profile (solo, women, families, LGBTQ+, foreign nationals, photographers, drone users) and activities

## Procedure

1. **Gauge local attitudes toward tourism** (verified sources first):
   - T1: municipal/tourism-board resident surveys and policies, visitor-management plans, local government notices (tourist caps, bans, fees), UNESCO/heritage-site management plans.
   - T2: regional and local newspapers and broadcasters, reputable travel/news outlets reporting on resident views, academic papers on residents' attitudes, NGO/community-tourism organisations, destination management studies.
   - Look for: support vs. resentment, overtourism complaints (crowding, rents, noise, waste), economic dependence on tourism, recent protests or restrictions, community-run tourism initiatives.
2. **Cultural and behavioural sensitivities** (T1/T2 only):
   - dress codes, religious-site rules, photography restrictions (people, temples, military/border areas, tribal communities)
   - alcohol, drugs, public conduct, local laws and recent legal changes
   - gestures, greetings, tipping and bargaining norms, language basics
   - sacred days, festivals and closures in the travel window
   - protected-area and indigenous-community rules (permits, guides, no-go zones)
   - Source from government advisories, embassy/foreign-office pages, tourism boards, heritage authorities, and reputable guidebooks.
3. **Area guidance by time of day**:
   - areas recommended during the day vs. at night, neighbourhoods to avoid or take extra care in, and why
   - base this on official police/tourism-police advisories, government travel advisories, crime statistics, and established-press reporting; avoid stereotypes and avoid sweeping statements about communities
   - note differences for traveller profile (e.g. solo women, late-night transport)
   - include local scams and tourist-targeted crime with official or press sources
4. **Respectful-impact tips**: ways to spend money locally, community-based operators, responsible-tourism codes published by authorities or reputable NGOs.
5. **Detect gaps.** If verified sources are thin (common for local sentiment), do **not** reach for Reddit/Quora on your own. Add a `consent_requests` entry and ask the user per the source policy, e.g. *"Official sources say little about how locals feel about tourists in X. Want me to look at community discussions (Reddit/Quora)? They're unverified opinions and I'll label them as such."*
6. **If the user consents**: use T3 only for sentiment colour and anecdotal patterns across multiple posts; label as `community-opinion`, keep separate, and never use it for safety, legal or law-enforcement claims.

## Output

Use the output contract plus:

- `local_attitude_summary` (with evidence strength)
- `do_and_dont` list (each item sourced)
- Area table:

| Area | Day | Night | Notes | Source |
|------|-----|-------|-------|--------|

- `consent_requests` where applicable

## Quality checks

- Present local sentiment as plural and varied; avoid generalising "the locals think…" from one source.
- Safety/legal items need T1 or two independent T2 sources.
- Be neutral and non-stereotyping; describe behaviours and places, not groups of people.
- State what is unknown instead of reassuring.
