# CI/CD Fundamentals

## What is CI/CD?

CI/CD is a way to automate the steps between committing software changes and delivering software to an environment. Version control is the starting point. CI provides fast feedback; CD uses trusted builds and checks to deliver change safely.

**Continuous Integration:** frequently integrate small changes, with automatic checks such as tests, linting and build validation.

**Continuous Delivery:** every passing change can be released to a target environment, while production release may require approval.

**Continuous Deployment:** every eligible change that passes the defined safety gates is automatically released to production.

```text
Developer -> Git push/PR -> CI checks -> Build -> Deployment gate -> Environment
```

A pipeline fails early when something is wrong, rather than discovering the issue after a manual deployment. CI/CD does not guarantee quality: poorly designed tests or unsafe deployment steps still cause problems.

| Tool | Typical use |
|---|---|
| GitHub Actions | Workflows integrated with GitHub |
| GitLab CI/CD | Pipelines integrated with GitLab |
| Jenkins | Highly configurable automation server |
| Azure Pipelines | CI/CD on Azure DevOps |
| Argo CD | GitOps reconciliation to Kubernetes (CD-oriented) |

## Why CI/CD matters in DevOps

- Repeatable builds and deployments.
- Faster feedback to developers.
- Smaller, reviewable changes.
- Consistent policies and tests.
- Observable release history and rollback opportunities.

For an AWS application, CI can test and package a Docker image, store it in ECR, and CD can release a specific image digest to ECS or Kubernetes. For Terraform, CI validates and plans changes; a protected apply stage makes approved infrastructure changes.

## Revision Question

What is the difference between CI, continuous delivery and continuous deployment? Explain them using the code -> commit -> build -> target environment flow above.
