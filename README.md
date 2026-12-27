# CI/CD Notes

This repository documents my learning of Continuous Integration and Continuous Delivery/Deployment as part of the CoderCo DevOps Academy.

The notes explain the fundamentals of GitHub Actions, YAML, workflows, reusable automation, security, testing, and debugging. A small static-site project provides two real pipeline configurations for practising CI and CD.

---

## New to CI/CD?

Start with the [beginner learning guide](./START-HERE.md): plain-English explanations, worked examples, a guided walkthrough of the existing projects, troubleshooting, chapter order and self-check questions. Then use the detailed chapters below at your own pace.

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

[Task 2 guide](./task-2/README.md) documents a tested static-site pipeline that builds, uploads and deploys the application to GitHub Pages. The deployment has been enabled and verified.

**[Live DevOps Delivery Lab](https://abubakarmohamed170302-svg.github.io/CI-CD-notes/)**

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
- [Hosted CI execution](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50471027748): all three Python matrix jobs passed (3.11, 3.12 and 3.13).
- [Hosted CD execution](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50487969875): build, artifact upload, GitHub Pages deployment and HTTP smoke check all passed on 19 December 2026. The live page returned the expected title, `DevOps Delivery Lab`.
- The assignment code is original and covers the official assignment hub's two task categories. Full individual lesson transcript review and exact demo matching are pending.

## Author

**Abubakar Mohamed**

Aspiring DevOps Engineer currently completing the CoderCo DevOps Academy.

[Connect with me on LinkedIn](https://www.linkedin.com/in/abubakar-mohamed-3047a5211/)
