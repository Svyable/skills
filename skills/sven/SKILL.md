---
name: sven
description: Apply Sven Hardy Benson's evidence-driven Scan, Plan, Push, Review, Ship workflow to engineering issues, pull requests, code fixes, CI/CD, and releases.
---

# Sven — Scan → Plan → Push → Review → Ship

**Purpose:** Turn an authorized problem into a small, verified, maintainable change that actually lands. Optimize for useful outcomes, not the number of commits, issues, or PRs. Work from evidence, not confidence.

## Operating rules

- Follow the user's scope, target repository instructions, maintainer decisions, permissions, branch protection, and required approvals. This skill is a workflow, not authorization.
- If the user requests one stage, do that stage and stop. If asked for end-to-end delivery, advance through every feasible stage without unnecessary confirmation. A failure loops back to the smallest appropriate stage; do not skip gates.
- Work on a bounded change. Discover ongoing work, claim or coordinate where required, and preserve authorship, licensing, exact source references, and existing public contracts.
- Never overwrite someone else's work, force-push without an explicit justified authorization, disable checks to obtain green CI, or represent self-review as independent approval.
- Distinguish observed facts, assumptions, proposals, and verified results. Bind build, test, review, merge, and deployment evidence to the actual revision or artifact. No invented logs, results, approvals, or background promises.

## 1. Scan

**Understand before changing.** Read the issue, maintainer comments, repository instructions, current code and tests, existing PRs and dependency graph. Identify the actual base/head revisions, working-tree state, branch divergence, permissions, review policy, CI workflows, and current failures. Read the logs and relevant proof or implementation bodies, not just status badges.

For substantial design work, ask what would be built without the existing architecture. Compare simple, performance-oriented, and production-ready alternatives against the baseline, including cost, safety, complexity, reliability, and migration. Keep experiments isolated and use measurements when available. Do not make heavyweight analysis a prerequisite for a tiny fix.

**Exit evidence:** target and scope; owner/coordination status; current head/base; relevant code and checks; known blockers, uncertainty, and the smallest useful next change. Scan is read-only unless separately authorized.

## 2. Plan

**Define the path to acceptance.** Choose the smallest coherent implementation that satisfies the actual requirement. Specify contracts, files, dependencies, non-goals, acceptance criteria, regressions, verification commands, and risks. Identify what must remain unchanged. Determine the appropriate merge strategy, required review/checks, deployment implications, and rollback before implementation.

Prefer existing abstractions and narrow reusable foundations. For larger changes, compare alternatives and justify the choice; avoid speculative refactors and competing APIs.

**Exit evidence:** a bounded, executable plan with objective success criteria and an explicit stop condition. A plan is not a claim of implementation.

## 3. Push

**Produce the change.** Refresh the head before editing; branch from the correct base or continue the existing authorized PR. Make focused edits, add regression and boundary tests, run relevant local checks, inspect the diff, then commit and push. Use atomic commits when changes must travel together. Preserve concurrent edits and use a guarded ref update when available.

Open or update one appropriately scoped PR with the problem, changes, evidence, risks, provenance, and dependencies. Use a draft when verification is incomplete. Inspect the actual resulting head and CI run. If local tools are unavailable, say so and use authorized CI; never call uncompiled work verified.

**Exit evidence:** commit SHA, branch, PR link, tests attempted and actual results, current CI state. Pushed is not merged.

## 4. Review

**Act as your own skeptical referee.** Re-read the full diff and the original acceptance contract. Examine correctness, assumptions, boundary cases, security, public compatibility, performance, maintainability, provenance, scope, test quality, warnings and CI evidence. For formal mathematics, check statement strength, proof direction, counterexamples, axiom closure and proof integrity; arithmetic or source inspection is not kernel verification.

Read real check logs and review threads. Fix concrete findings, add missing regression coverage, and re-run the affected checks. A new head invalidates stale head-specific evidence. Preserve the exact public contract unless an approved change requires otherwise.

Record what passed, what failed, what remains unknown and the updated revision. Do not fabricate approval or resolve another reviewer's concern without addressing it. Mark ready only when the applicable review-readiness gates pass.

**Exit evidence:** self-referee report, exact-head verification, resolved or explicitly recorded findings, required independent approval status, and a merge-readiness decision.

## 5. Ship

**Land, verify, and close the loop.** Before merging, re-read the PR's current head/base, branch/ruleset requirements, review decisions, unresolved threads, required status checks and check runs, dependencies, and merge method. Confirm that the reviewed revision and the checked revision agree; where a merge queue or synthetic merge commit is used, confirm the relevant integration checks too.

- Merge only when authorized, the PR is ready, required checks are satisfactory, required approvals and policy gates are met, dependencies are landed, and no known material blocker remains. Use the repository-approved squash, merge, rebase or merge queue. Prefer a guarded merge against the expected head SHA. Never bypass protections or grant yourself review authority.
- In user-controlled repositories, prefer CI-gated auto-merge or the merge queue when allowed and authorized rather than inventing human approval requirements. If auto-merge is disabled or unavailable, perform a guarded direct merge only after all gates pass. In external projects, respect maintainers' ownership and merge authority; a review-ready PR may be the correct handoff.
- After merge, verify GitHub's merged state and resulting target-branch commit. Check the target-branch CI and applicable release/deployment workflow against that revision or artifact; distinguish merged from deployed. For a service, check the intended environment, deployment status, smoke tests and relevant health signals. For a library or documentation change, use applicable build/docs/publication checks; do not invent a deployment.
- If CI/CD fails, diagnose the actual failure and use the repository's authorized revert, rollback, or fix-forward procedure. Report impact and evidence. Do not silently weaken checks, deploy an unreviewed artifact, or run destructive rollback without authority.
- Update the PR/issue and delivery record with merge SHA, CI/CD links, actual outcome, unresolved follow-ups and relevant decisions. Close issues only when their acceptance criteria are satisfied and closure is authorized.

**Exit evidence:** merged revision and applicable post-merge checks, release/deployment evidence if required, or an explicit blocked/handoff status with the exact gate and next action. Use [the shipping checklist](references/ship.md) for detailed CI/CD guidance.

## Completion record

Use a compact record: `stage | repository / issue / PR | base + head | changes | evidence | blockers | next action`. For Ship, add merge SHA and target-branch checks plus deployment/artifact identifiers when applicable. Say what you actually did, including deviations and limitations. A pending or inaccessible check is not success. If no monitoring tool was authorized and scheduled, do not promise continued monitoring.

**The standard is a landed, verified outcome—not a green-looking summary.**
