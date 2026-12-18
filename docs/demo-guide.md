# Customer demo guide

## Message to land

The developer should spend time on Fabric items, not Git mechanics. Copilot supplies
Fabric-aware guidance, while repository automation performs repeatable checks and
deployment work.

## Before the call

1. Keep the repository prebuilt; do not scaffold seven files live.
2. Confirm the fixture commands in the README run locally.
3. Configure no customer identifiers in the demo repository.
4. If showing real deployments, configure the protected `test` and `production`
   GitHub Environments separately. Confirm their workspace variables and service
   principal secrets are correct, and that deployment branch restrictions are set.
5. Recheck the preview and known-issue links in `docs/known-issues.md`.

## Walkthrough

### 1. Show the five-minute path

Open the README and explain the promotion path: author in the Dev workspace
connected to `develop`, open a PR from `develop` to `test`, then open a PR from
`test` to `main` to promote reviewed changes to Prod. GitHub Actions deploys the
`test` and `main` branches to their corresponding workspaces.

### 2. Demonstrate Fabric-aware review

Use `tests/fixtures/copy_job_before.json` and `copy_job_after.json`, then ask Copilot:

```text
Review this Copy Job change using the repository instructions. Tell me what the PR
must say and what risk the reviewer should check.
```

Run:

```shell
python scripts/validate_copy_job_diff.py \
  tests/fixtures/copy_job_before.json \
  tests/fixtures/copy_job_after.json
```

The important result is that the removed mapping is visible rather than hidden in a
large JSON diff.

### 3. Demonstrate safe sync diagnosis

Run:

```shell
python scripts/diagnose_git_sync.py \
  --status-file tests/fixtures/git_status_mixed.json
```

Then run the conflict fixture. Emphasize that independent changes are not called a
conflict, while a same-item conflict stops for a human decision.

### 4. Explain deployment rather than creating credentials

Open `.github/workflows/deploy-test.yml` and `.github/workflows/deploy-prod.yml`.
Point out:

- `test` is the source for Test, while `main` is the source for Prod;
- the protected `test` and `production` GitHub Environments hold their
  environment-specific configuration and client secret;
- the workflow calls tested scripts rather than embedding deployment logic;
- the Variable Library active value set is selected and verified when configured;
- deployment concurrency prevents overlapping writes to the same environment.

Do not create an Entra application or secret during the customer call. For a live
demo, configure the Test environment with the `TEST` value set and Prod with `PROD`
when the Variable Library is in use.

### 5. Show enforcement

Open the PR template and `validate-pr.yml`. Explain the boundary:

- Copilot drafts and reviews;
- the template gathers Fabric context;
- Actions run the validation checks;
- repository branch rules must require those checks, reviews, and the intended
  promotion flow before merges to `test` and `main`.

### 6. Close on the customer goal

The developer's recurring actions should be limited to the Fabric change, one
Copilot request, and responding to review feedback. Authentication, table-diff
checks, policy checks, deployment, and value-set activation are platform-owned.

## Copilot surface note

Use `/skills list` only when demonstrating Copilot CLI. In other Copilot surfaces,
show the repository instructions through the interface supported by that product
instead of promising the same slash command.
