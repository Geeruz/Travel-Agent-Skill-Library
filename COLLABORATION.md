# Collaboration Guide

Thanks for helping improve the Travel Skill Library. This guide explains how to propose changes, what a good change looks like, and the rules that keep the skills trustworthy.

By contributing, you agree that your contributions are licensed under the repository's [MIT License](./LICENSE).

## Ways to contribute

- **Report a problem**: a skill gave a wrong, unsourced or unsafe answer; a link is broken; instructions are unclear.
- **Improve a skill**: sharper selection rules, better source lists, clearer output, region-specific guidance.
- **Add a skill**: a new capability (for example visa and entry rules, accommodation search, budget estimator).
- **Add regional source lists**: official agencies, tourism boards and traffic authorities for a country or state.
- **Improve docs**: README, examples, install steps for other agent platforms.

## Getting started

1. Fork the repository and clone your fork.
2. Create a branch from `main`: `feature/<short-name>` for new work, `fix/<short-name>` for corrections, `docs/<short-name>` for documentation.
3. Make your change (see below).
4. Run the validator:
   ```
   python scripts/validate.py
   ```
5. Open a pull request against `main` and fill in the checklist below.

## Repository layout

```
README.md               overview, run modes, install
COLLABORATION.md        this file
LICENSE                 MIT
shared/
  source-policy.md      source tiers and consent rules
  output-contract.md    common output format for analysis skills
skills/<skill-name>/
  SKILL.md              one skill per folder
scripts/validate.py     checks frontmatter, folder names and links
```

## Rules every change must follow

These are the library's core principles. Changes that weaken them will not be merged.

1. **Verified sources first.** Skills prefer official (T1) and established (T2) sources. See [shared/source-policy.md](./shared/source-policy.md).
2. **No silent Reddit, Quora or similar (T3).** Skills must ask the user before using community sources, and must label anything taken from them. Never add instructions that use T3 by default.
3. **Safety-critical topics stay official-only.** Weather alerts, disasters, closures, legal and security advisories use T1 sources, never T3.
4. **Every claim is sourced and dated.** Skills must report gaps instead of guessing.
5. **Skills return the shared output format** in [shared/output-contract.md](./shared/output-contract.md), so the itinerary builder can combine them.
6. **Router stays selective.** Skills run only when needed, and the three run modes (plan, route, all) stay consistent. If a change affects which skills run in a mode, update the mode table in [skill-router](./skills/skill-router/SKILL.md) and in the [README](./README.md).

## Adding or changing a skill

1. Create `skills/<name>/SKILL.md`. The folder name must equal the `name` in the frontmatter (lowercase, hyphens).
2. Frontmatter requires `name` and `description`. The description must say **what** the skill does and **when** to use it, because agents choose skills from it.
3. Structure the body as: purpose, inputs, procedure, output, quality checks.
4. Link to the shared policy and output contract with relative paths (`../../shared/...`).
5. Register the skill in the router: catalogue table, mode gate, selection rule, and dependency order.
6. If the skill feeds the itinerary builder, update the builder's handling of its output.
7. Update the README skill table.
8. Run `python scripts/validate.py` and fix any errors.

Keep skills focused: one capability per skill, and avoid duplicating text that belongs in `shared/`.

## Contributing sources and regional guidance

- Prefer official publishers: government agencies, regulators, transport operators, tourism boards, park and heritage authorities.
- Link the source's stable page, not a search result or a social post.
- Don't paste copyrighted text. Summarise and link.
- Don't add personal data, API keys or private URLs. Examples must use public information.

## Pull request checklist

- [ ] Branch is up to date with `main`
- [ ] `python scripts/validate.py` passes
- [ ] Frontmatter `name` matches the folder name
- [ ] Relative links work
- [ ] No T3 (Reddit, Quora, forums) used by default; consent rules are intact
- [ ] Safety-critical content relies on official sources only
- [ ] Router catalogue, mode table, README and builder updated if the change needs them
- [ ] The PR description explains what changed and why, with an example request where useful

## Review process

- At least one maintainer reviews each PR.
- Reviewers check accuracy, source quality, safety, consistency with the output contract, and router impact.
- Keep PRs small and focused. Large rewrites should start as an issue for discussion.
- Maintainers may ask for changes. Please respond within a reasonable time, or the PR may be closed and can be reopened later.

## Reporting issues

Open an issue and include:

- Which skill and mode (plan, route, all) were involved
- The request you gave and what the agent did
- What you expected, with a reliable source if the problem is factual
- The agent platform you used (for example Copilot CLI, VS Code)

For a security or privacy concern, don't post details publicly. Contact the maintainer directly through their GitHub profile.

## Conduct

Be respectful and constructive. Assume good intent, critique ideas rather than people, and keep discussions focused on making the library more accurate and safe for travellers. Harassment or discriminatory behaviour is not tolerated, and maintainers may remove content or contributors who engage in it.

## Maintainers

Maintained by Aaron Mathew. Use GitHub issues and pull requests for all project discussion.
