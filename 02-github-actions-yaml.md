# GitHub Actions and YAML

## Workflow language

GitHub Actions workflow definitions live in `.github/workflows/` at the repository root, with .yml or .yaml extensions. YAML uses indentation to represent structure; spaces are important and tabs should not be used for indentation.

```yaml
name: Example CI
"on":
  push:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - run: echo "Running tests"
```

| Term | Explanation |
|---|---|
| Workflow | Entire automation definition |
| Event | Trigger: push, PR, schedule or manual |
| Job | Group of steps executed on a runner |
| Step | Shell command or reusable action |
| Runner | Machine executing the job |
| Action | Reusable unit of automation |

Jobs run separately and can run in parallel unless `needs` defines a dependency. Steps within one job normally run in order and share that job's workspace. Files do not automatically transfer between separate jobs; use an artifact or appropriate storage.

## Create a repository and first workflow

```bash
git init
mkdir -p .github/workflows
git add .
git commit -m "Add CI workflow"
git remote add origin <repository-url>
git push -u origin main
```

When creating a repo from scratch, set your branch deliberately (e.g. `git branch -M main` before push). If it already exists, clone it instead of reinitialising or force pushing.

Open the Actions tab and inspect the event, branch, workflow, job and step logs. A green run is evidence that the configured steps passed, not proof that every possible bug is absent.

## Build a simple CI pipeline

Use the [Task 1](./task-1/README.md) code. The pipeline runs tests in a clean runner every time a push or PR triggers it. A local test before committing makes debugging easier.

[Workflow syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
