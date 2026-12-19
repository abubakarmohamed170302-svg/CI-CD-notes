# Real-World CI/CD Pipelines

## Testing and linting

Unit tests check small functions; integration tests check components together; end-to-end tests check important user journeys. A linter checks style and common issues without running the app. A Docker build check validates the image can be built, not that the running app behaves correctly.

Build once and promote the same trusted artifact between environments rather than rebuilding unrelated images for each environment.

## Artifact versus cache

An artifact is generated output (e.g. a package, test report or deployable site) that can be retained or consumed by another job. A cache speeds subsequent jobs (e.g. dependency downloads); it is not a release artifact. Never use caches or artifacts as secret storage.

## Task 2 — continuous deployment

The local app in this repo builds a small HTML page showing the delivery stages. The [CD workflow](./.github/workflows/cd.yml) tests the code, generates static files, and—after Pages setup is explicitly enabled—uploads and deploys them to GitHub Pages on main branch changes. See [Task 2](./task-2/README.md).

An alternative production flow is CI -> immutable OCI image SHA -> ECR -> ECS/EKS rollout. Use OIDC and least privilege where AWS integration is required, and check service health before declaring success.

## Security checklist

- Require reviews and passing checks before merging important branches.
- Restrict GITHUB_TOKEN permissions; set job-level write access only for tasks that need it.
- Do not pass secrets to untrusted builds or log them.
- Verify action versions and dependencies.
- Avoid shell injection through event inputs.
- Restrict deployment environments to trusted references.
- Scan dependencies, images and IaC where appropriate.

## Debugging a failed workflow

1. Find the run and failed job in Actions.
2. Expand the first relevant failed step and read the exact error.
3. Confirm working directory, runner OS, dependency versions and environment variables (without printing secrets).
4. Reproduce the problem locally where possible.
5. Fix the cause, commit and re-run.
6. Verify pass/fail status and actual deployment health.

Common problems: YAML indentation, incorrect path, missing dependency, wrong branch trigger, insufficient token permission, stale artifact or environment configuration.

## Manual triggers

A workflow_dispatch event allows a workflow to be run from the GitHub Actions UI after the definition exists on the default branch. Use a controlled manual trigger for testing or an intentional deployment. Verify the selected branch before running it.

[Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax) · [Pages deployments](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)
