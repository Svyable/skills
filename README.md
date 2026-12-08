# Svyable Skills

Reusable agent skills by **Sven Hardy Benson**. The canonical engineering workflow is:

**Scan → Plan → Push → Review → Ship**

The objective is not to generate activity. It is to land useful, verifiable changes with an auditable trail from problem to production.

## Website

The [GitHub Pages landing site](https://svyable.github.io/skills/) lives in [`docs/`](docs/). See [publishing instructions](docs/README.md); the URL becomes live once Pages is enabled and deployed.

## Skill catalog

| Skill | Purpose |
| --- | --- |
| [sven](skills/sven/SKILL.md) | Own a bounded engineering change from evidence gathering through implementation, self-referee, merge, and CI/CD verification. |

## Use

Point your coding agent at [skills/sven/SKILL.md](skills/sven/SKILL.md), or copy the entire `skills/sven/` directory into the skill location supported by your agent. The Markdown frontmatter and reference files are intended to be portable; the exact installation mechanism depends on the agent. To pin behavior, use a specific repository commit rather than an unreviewed moving branch.

Example prompts:

- "Use sven to scan issue #370; stop before editing."
- "Use sven to take this PR through plan, push, review, and ship when authorized."
- "Use sven to investigate failing CI and produce a merge-ready repair."

## Repository conventions

Each skill lives under `skills/<name>/SKILL.md`. Keep the entrypoint concise, put optional depth in its `references/` directory, and validate changes with the standard-library checks:

```sh
python3 scripts/validate_skills.py
python3 -m unittest discover -s tests -v
```

The [repository instructions](AGENTS.md) apply the canonical skill to its own development. Repository-specific policies, maintainer decisions, and user authorization always take precedence. The skill does not grant new permissions or bypass required review.
