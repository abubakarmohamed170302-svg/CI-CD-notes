# Reusable Workflows and Custom Actions

## Why reuse automation?

Without reusable components, the same build steps spread across repositories and are hard to maintain. Reuse an existing trusted action where appropriate, or build a small composite action for a repeatable set of steps.

A custom action can be a composite, JavaScript or Docker container action. A composite action combines steps within a caller job. This repository includes [a composite action](./.github/actions/check-python/action.yml) that checks Python syntax and runs unit tests.

```yaml
steps:
  - uses: actions/checkout@v6
  - uses: ./.github/actions/check-python
```

Checkout is necessary before referring to a local action. Composite actions define each run step's shell.

## Reusable workflows

Reusable workflows use workflow_call and are called as jobs, not steps.

```yaml
# .github/workflows/reusable.yml
name: Tests
"on":
  workflow_call:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - run: python -m unittest discover -s tests -v
```

```yaml
# Caller
jobs:
  call-tests:
    uses: ./.github/workflows/reusable.yml
```

Provide explicit inputs, required secrets only as needed, and declared outputs. Use version references for external reusable workflows. Limit access to credentials; a called workflow cannot automatically elevate the permissions granted by the caller.

## Sharing actions across projects

When using an external action, review the source and permissions. Pin third-party actions to verified full commit SHAs for production supply-chain security. Keep references updated systematically rather than blindly trusting a mutable tag.

[Reusable workflows](https://docs.github.com/en/actions/how-tos/reuse-automations/reuse-workflows)
