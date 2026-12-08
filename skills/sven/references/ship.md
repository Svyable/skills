# Ship — CI/CD checklist

Use this only when approaching merge, releasing, or investigating delivery. The canonical workflow is in [SKILL.md](../SKILL.md).

## Pre-merge

- Confirm the user authorized shipping and the repository grants the needed permissions. A contribution to another owner's project is not implicit merge authority.
- Read branch protection/rulesets, repository merge settings, required reviewers/code owners, merge queue, status checks, and current PR metadata. If rules cannot be read, do not assume they are absent; use the repository's normal enforcement and maintainer instructions.
- Match the latest reviewed head SHA to check evidence. Some checks run on a generated merge commit or merge group; verify its relation to the current PR and base. Refresh checks after head changes or required base updates.
- Check each required context, not merely the top-level green badge. Missing, queued, cancelled, stale, and unexpectedly skipped checks are not proof of success. A legitimately optional check may be skipped if documented by policy.
- Inspect unresolved reviews, dependencies, conflicts, diff scope, required artifacts, warnings and security-sensitive changes. Keep drafts until the applicable readiness criteria pass.
- Preserve tests and protections. Retries are for transient failures, not repeated gambling against deterministic failures. Record the cause and fix; use minimal permissions, trusted runners, pinned dependencies/actions where appropriate, and avoid executing untrusted PR code with privileged secrets.

## Merge

Use the platform's supported merge mechanism. For GitHub, suitable read-only checks include:

```sh
gh pr view <pr> --json headRefOid,baseRefName,mergeStateStatus,reviewDecision,isDraft,statusCheckRollup
gh pr checks <pr>
```

Only after authorization and policy verification, an example guarded squash merge is:

```sh
gh pr merge <pr> --squash --match-head-commit <reviewed-sha>
```

Use the repository's actual merge method. If a merge queue is required, follow the queue's rules rather than forcing a merge method. If authorized auto-merge is available, prefer it for remaining expected gates after review readiness. Do not use administrative bypasses. Verify the response and re-read the PR: a queued merge is not a completed merge.

## Post-merge and deployment

1. Record the merged commit, target branch, and PR URL. Verify the expected change is on the target branch.
2. Locate the target-branch workflow run for that revision; distinguish PR checks from post-merge checks. Record actual conclusions and relevant logs.
3. If delivery is configured, verify the release version/artifact identity, environment, deployment run, and smoke tests. Avoid exposing credentials or changing live configuration beyond scope.
4. If a required run is pending, missing, or inaccessible, report precisely that. For repository-only changes with no deployment, record deployment as not applicable.
5. If delivery fails, follow the authorized rollback/fix-forward plan; for data migrations check reversibility, backups, and impact before action. Do not automatically revert an unrelated contributor's commit or bypass an environment approval.

## Evidence template

```text
Repository / PR:
Reviewed head / base:
Required checks and review decisions:
Merge authority / method:
Merge status / commit:
Target-branch run(s) and conclusions:
Release / environment / artifact (or N/A):
Smoke / health evidence (or N/A):
Blockers / decisions / next action:
```

Useful states: **pushed**, **review-ready**, **merge-queued**, **merged**, **post-merge checks pending**, **shipped**, **blocked**. "Shipped" requires actual applicable post-merge verification; it never means only that a commit was pushed.
