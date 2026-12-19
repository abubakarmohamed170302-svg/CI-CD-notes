# CI/CD Revision and Interview Questions

## Essential Git and local commands

```bash
git status
git diff
git switch -c feature/improve-site
python3 -m unittest discover -s tests -v
python3 -m compileall -q app tests
python3 -m app.build_site --output dist
git add .
git commit -m "Improve site"
git push -u origin feature/improve-site
```

## Questions and answers

1. **What is CI?** Frequently integrate and automatically verify code changes.
2. **What is the difference between delivery and deployment?** Delivery keeps changes release-ready but can require approval; deployment automatically releases eligible verified changes.
3. **What are runners?** Execution environments for workflow jobs, either hosted or self-hosted.
4. **Job vs step?** A job runs on a runner and groups steps. A step is one command or action.
5. **What is a matrix?** A way to run multiple job configurations without repeating workflow code.
6. **What is an artifact?** Build/test output stored for consumption or later diagnosis.
7. **How do you secure deployment keys?** Avoid static cloud keys where possible, use OIDC, scope permissions and restrict deployment environments.
8. **How do you debug a failed deployment?** Identify the first failing job, inspect logs and actual target health, reproduce safely, fix and verify.
9. **Composite action vs reusable workflow?** A composite action bundles steps; a reusable workflow can define complete jobs and runners.
10. **What does rollback mean?** Return to a previously known good version or state using a planned mechanism; database changes may need special compatibility/restore handling.

## Self-test

Explain the journey from a developer's Git commit to a production web application. Identify where testing happens, where a build is stored, how credentials are controlled, and how failures prevent unsafe changes.

Complete both [Task 1](./task-1/README.md) and [Task 2](./task-2/README.md) using actual runner evidence.
