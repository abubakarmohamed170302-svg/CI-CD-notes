# Start here: CI/CD from zero

You do not need to know GitHub Actions yet. If you understand Git commits, branches and pushing to GitHub, you already know the starting point. If not, read [Git Notes](https://github.com/abubakarmohamed170302-svg/Git-notes) first.

## 1. Why CI/CD exists

Imagine several developers are changing the same application. One change breaks a function; another developer unknowingly builds on top of that broken change. Manually checking every change and copying files onto a server is slow and error-prone.

A **pipeline** automates a sequence of checks and delivery tasks.

```text
Change code → commit → push / pull request
                            ↓
                   automated tests (CI)
                            ↓
                   build a deployable output
                            ↓
                    deployment pipeline (CD)
                            ↓
                   verify the running application
```

- **Continuous Integration (CI):** frequently integrate changes and run automated checks. A failing test should stop that change from progressing.
- **Continuous Delivery:** keep tested changes ready to release; release may require a manual approval.
- **Continuous Deployment:** automatically release passing changes to the chosen environment.

For our repository, the pipeline tests a Python application that generates a static HTML website. On the main branch the delivery pipeline builds the HTML, uploads it as a build artifact and publishes it to GitHub Pages when deployment is enabled.

## 2. Vocabulary translated

| Term | Meaning | Example in this repository |
|---|---|---|
| Workflow | The automation definition (YAML file) | ci.yml or cd.yml |
| Event / trigger | Something that starts a workflow | Push, PR or manual dispatch |
| Job | A set of steps executed by a runner | Test, build, deploy |
| Runner | The machine executing a job | GitHub-hosted Ubuntu |
| Step | One command or reusable operation | Run Python unit tests |
| Action | Reusable automation called by a step | Checkout or setup-python |
| Matrix | Run the same job with different inputs | Python 3.11, 3.12, 3.13 |
| Artifact | File(s) produced and saved by a workflow | Generated website uploaded to Pages |
| Environment | Named deployment target with access rules | github-pages |
| Secret | Restricted credential or other sensitive value | Store in GitHub Secrets, not YAML |
| Variable | Configuration value (not a credential) | ENABLE_PAGES |
| Status check | Report of whether a job passed | Green or red indicator on a PR |

A build means producing something deployable. It might be compiled code, a container image or, in our case, a generated HTML file. A deployment means making that output available in an environment. A green build is not automatically a green deployment.

## 3. Run the project locally first

From the root of a **local clone of this repository**, with Python 3 installed, run:

```bash
python3 -m compileall -q app tests
python3 -m unittest discover -s tests -v
python3 -m app.build_site --output dist
python3 -m http.server 8080 --directory dist --bind 127.0.0.1
```

The first command checks Python syntax. The second discovers and runs the automated tests. The third runs the project's site generator to produce dist/index.html. The last starts a local web server; open http://localhost:8080 inside the same machine. In another terminal you can also run `curl --fail http://localhost:8080/`. Stop the server using Ctrl+C when finished.

Expected: four passing unit tests and a page titled **DevOps Delivery Lab**. These local verification commands were already used during development; rerunning them yourself is good practice.

Inspect [app/build_site.py](app/build_site.py) and the [test directory](tests/). You do not have to understand advanced Python: the generator produces HTML and the tests check that its output is correct and repeatable.

## 4. Read your first workflow

See the actual [CI workflow](.github/workflows/ci.yml). Here is a simplified original illustration of its structure, not a new file you need to deploy:

```yaml
name: Beginner CI
on:
  push:
  pull_request:
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v6
        with:
          python-version: "3.12"
      - run: python -m unittest discover -s tests -v
```

Read it from top to bottom:

1. Give the workflow a name.
2. Under on, choose when it runs.
3. Under jobs, create a job called test.
4. Choose a hosted runner.
5. Download the repository onto the runner using checkout.
6. Install the requested Python version.
7. Execute the tests. The job fails if the command returns a non-zero exit status.

YAML indentation expresses structure, so use spaces consistently. A step's `uses` calls an action, while `run` executes a shell command. The full project already uses a matrix and [composite action](.github/actions/check-python/action.yml) to avoid repeating the check definitions.

A GitHub runner is separate from your Ubuntu VM. You can turn your own laptop off after a workflow is triggered; a hosted runner can still execute it independently.

## 5. Follow your actual CI/CD assignments

### Task 1: CI

[Open Task 1](task-1/README.md). The checked-in workflow runs on pushes, pull requests and manual dispatch. It checks syntax and runs tests on three Python versions.

Open the [recorded successful CI run](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50471027748). Expand an individual matrix job and inspect its checkout, setup and test steps.

### Task 2: CD

[Open Task 2](task-2/README.md) and the [CD workflow](.github/workflows/cd.yml). Read its two jobs:

```text
Build job
  checkout → setup Python → tests → build HTML → upload artifact
                                                    ↓
Deploy job (needs build; gated by ENABLE_PAGES)
  publish artifact → get public URL → curl and verify expected page
```

The build and deploy jobs use separate runners. An uploaded artifact carries the build output between jobs. The deploy job depends on build so failed checks prevent deployment. The Pages environment and explicit permissions control access. If Pages is disabled or ENABLE_PAGES is not true, deployment is deliberately skipped.

The project passed tests, artifact upload, Pages deployment and an HTTP smoke check on 19 December 2026. Review the [successful hosted CD run](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50487969875) and [live site](https://abubakarmohamed170302-svg.github.io/CI-CD-notes/).

## 6. Learn to debug safely

Exercise (do not change main): create a disposable feature branch from the working repository. Inspect a simple assertion in the tests. Deliberately change one expected value to something incorrect, run the tests locally and read the error. Restore the correct value and run again. Only push a training branch if you intentionally want to see a failed and recovered CI run. Don't open a merge-ready PR with deliberate failing tests.

| Problem | What to check |
|---|---|
| Workflow never starts | Event trigger, branch restriction and workflow location |
| Tests fail | Find the first failing assertion and reproduce locally |
| YAML cannot parse | Indentation, colons, keys and quoting |
| Dependency missing | Setup and install steps; Python version |
| Build passed, deploy skipped | Check environment and ENABLE_PAGES rules |
| Deploy failed | Read the job log; check authorized Pages configuration, permissions and environment |
| HTTP smoke test fails | Correct URL and expected content; don't confuse deployment with verification |

Never print secrets in logs. Do not copy tokens into the YAML. Keep permissions minimal, review third-party actions and avoid running untrusted PR code with privileged credentials.

## 7. Learn the chapters in this order

| Chapter | What you should be able to explain |
|---|---|
| [01 — Fundamentals](01-cicd-fundamentals.md) | CI vs delivery vs deployment and why automation matters |
| [02 — Actions and YAML](02-github-actions-yaml.md) | Events, jobs, steps, runners and writing a basic workflow |
| [03 — Advanced Actions](03-advanced-github-actions.md) | Matrix builds, conditions, expressions, secrets and environments |
| [04 — Reuse](04-reusable-workflows-actions.md) | When to reuse a composite action or workflow |
| [05 — Real-world pipelines](05-real-world-pipelines.md) | Build, test, deploy and troubleshoot safely |
| [06 — Revision](06-revision-interview.md) | Explain failures, pipeline choices and interview scenarios |

**What's still different from the course demos:** the verified project uses Python syntax checks and unit tests, not a dedicated linting tool. Docker build/push and dedicated linting are additional exercises not yet implemented here. Full video-by-video matching has not been verified.

## 8. Quick recall

1. What is CI checking before CD starts?
2. Why use a matrix?
3. What is the difference between a build artifact and a deployment?
4. Why does the deploy job need the build job?
5. What should you inspect first when a workflow fails?

<details>
<summary>Answers</summary>

1. CI checks that changes meet the project's automated quality requirements, such as syntax and unit tests.
2. It tests multiple supported configurations without duplicating the job definition.
3. An artifact is a produced file or package; deployment makes the built result available in an environment.
4. It ensures a successful upstream build/check before publishing.
5. Read the first failing step and error in the job log; reproduce locally if possible.

</details>

**Next step:** explain the full path from a Git commit to the live website without looking at the notes. Then read the actual workflow files and predict what would happen on a PR versus a main-branch push.
