# Task 1 — Create a Continuous Integration Pipeline

## Objective

Use GitHub Actions to automatically verify committed code. The Python app generates a small HTML site using only the standard library.

## Local verification

From the repository root:

```bash
python3 -m compileall -q app tests
python3 -m unittest discover -s tests -v
```

Expected: four passing tests. The app checks output generation, correct content, deterministic rendering and HTML escaping.

## GitHub workflow

[CI pipeline](../.github/workflows/ci.yml) runs on pushes, PRs and manual triggers, with Python 3.11, 3.12 and 3.13. It calls a [local composite action](../.github/actions/check-python/action.yml) to avoid repeating check steps.

Review Actions -> CI - test static-site builder. Inspect the latest run and matrix jobs. To practise failure safely, introduce a failing test in a temporary feature branch, inspect the failed step, fix it, then confirm passing tests. Don't break main just for a screenshot.

## Evidence

Record local test output and genuine GitHub Actions run status. Do not include secret information. Local tests were run successfully; hosted-run verification is pending unless a successful run is recorded separately.

## Verified result

[GitHub Actions CI execution](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50471027748) passed all three Python matrix jobs (3.11, 3.12 and 3.13).
