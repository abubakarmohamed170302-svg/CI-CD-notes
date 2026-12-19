# Advanced GitHub Actions

## Expressions and conditions

Expressions use `${{ ... }}` syntax. Contexts provide event data, inputs, variables, secrets and outputs. A job or step can use an `if` condition to control whether it executes.

```yaml
if: github.ref == 'refs/heads/main'
```

Do not interpolate untrusted PR titles, branch names or issue text directly into a shell command. Pass untrusted values as environment variables, quote them and validate them before use.

## Matrix parallel testing

Matrices expand one job into multiple combinations. For example, run tests on Python 3.11, 3.12 and 3.13.

```yaml
strategy:
  fail-fast: false
  matrix:
    python: ["3.11", "3.12", "3.13"]
```

A matrix can include or exclude combinations. `fail-fast: false` allows other matrix jobs to finish even after one fails; useful when comparing compatibility.

## Secrets and variables

Repository/environment variables hold non-secret configuration. Secrets hold confidential values. Use the secrets context, never echo credentials, and restrict which trusted workflows can access them. A fork PR normally cannot access repository secrets; do not bypass this by executing untrusted PR code in an elevated pull_request_target workflow.

The automatic GITHUB_TOKEN has workflow/job-defined permissions; use least privilege. For cloud authentication prefer OIDC and narrowly scoped IAM roles with repository and branch/environment conditions instead of long-lived cloud keys.

## Environment and deployment controls

Environments track deployment targets and can include permissions or protection rules. Use separate staging and production configurations. Manual triggers use workflow_dispatch and optional typed inputs. Deployment conditions should avoid unexpected branch or environment changes.

Use concurrency for release jobs to reduce overlapping deployments. Do not assume a cancelled job rolls back work already performed.

## Example: the verification gate

A CD pipeline should build only after tests succeed, restrict automatic releases to the intended branch, use minimal credentials, and verify the deployed endpoint. See the [CD workflow](./.github/workflows/cd.yml).

[GitHub Actions documentation](https://docs.github.com/en/actions)
