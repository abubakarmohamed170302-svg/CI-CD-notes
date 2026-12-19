# CI/CD Notes

This repository documents my learning of Continuous Integration and Continuous Delivery/Deployment as part of the CoderCo DevOps Academy.

The notes explain the fundamentals of GitHub Actions, YAML, workflows, reusable automation, security, testing, and debugging. A small static-site project provides two real pipeline configurations for practising CI and CD.

---

## Repository Contents

| Chapter | Topics |
|---|---|
| [01. CI/CD Fundamentals](./01-cicd-fundamentals.md) | CI, continuous delivery, deployment, DevOps and tools |
| [02. GitHub Actions and YAML](./02-github-actions-yaml.md) | Events, runners, jobs, steps, workflows and syntax |
| [03. Advanced GitHub Actions](./03-advanced-github-actions.md) | Conditions, matrices, secrets, expressions and environments |
| [04. Reusable Workflows and Custom Actions](./04-reusable-workflows-actions.md) | Composite actions, reusable workflows and versioning |
| [05. Real-World Pipelines and Troubleshooting](./05-real-world-pipelines.md) | Testing, linting, artifacts, deployment, security and debugging |
| [06. Revision and Interview Questions](./06-revision-interview.md) | Essential commands and scenario questions |

---

## Practical Assignments

### Task 1 — Continuous Integration

[Task 1 guide](./task-1/README.md) documents a GitHub Actions pipeline that runs Python tests and syntax checks on pushes and pull requests across multiple Python versions.

### Task 2 — Continuous Deployment

[Task 2 guide](./task-2/README.md) documents a tested static-site build and deployment pipeline for GitHub Pages. The public deployment step is disabled until the repo is explicitly configured for Pages and the ENABLE_PAGES repository variable is set to true.

## Pipeline Architecture

```text
Git push or pull request
        |
        v
Checkout -> Python setup -> Syntax checks -> Unit tests
                                               |
                              Main branch push / manual event
                                               |
                                     Generate static site
                                               |
                                 Upload and deploy artifact
                                      (Pages enabled only)
```

## Verification Status

- Local unit tests and site-build commands were executed successfully.
- The workflows are authored to run in GitHub Actions. Actual hosted runner results and public Pages deployment are separate verification steps, not claimed as completed.
- The assignment code is original and covers the official assignment hub's two task categories. Full individual lesson transcript review and exact demo matching are pending.

## Author

**Abubakar Mohamed**

Aspiring DevOps Engineer currently completing the CoderCo DevOps Academy.

[Connect with me on LinkedIn](https://www.linkedin.com/in/abubakar-mohamed-3047a5211/)
