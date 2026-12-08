# Svyable Skills — repository instructions

Use [the canonical sven skill](skills/sven/SKILL.md) for engineering changes in this repository. It defines Scan, Plan, Push, Review, and Ship. Load only the references needed for the task.

- Keep one source of truth for the canonical workflow. Add specialized skills only when they solve a distinct recurring problem.
- Prefer a small, reversible pull request and objective CI gates. Do not invent required human review where none exists, and never bypass review where it is required.
- Preserve user changes, authorship, and attribution. Do not edit unrelated repos or publish secrets.
- Run `python3 scripts/validate_skills.py` and `python3 -m unittest discover -s tests -v`. Report the actual results and the exact commit.
- For changes to the canonical skill, examine whether the proposed instructions could cause an unsafe merge, misleading verification claim, or unbounded scope expansion.
- Respect explicit requests for a single stage; no later-stage mutation without authorization. Do not claim a PR is shipped until the applicable merge and post-merge gates are verified.
