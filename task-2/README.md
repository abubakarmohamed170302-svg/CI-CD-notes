# Task 2 — Create a Continuous Deployment Workflow

## Objective

Build and deploy a simple application automatically after successful tests. The target selected for this self-contained practice is GitHub Pages, avoiding AWS costs and long-lived access tokens.

```text
main push -> checks -> generate dist/index.html -> Pages artifact -> Pages -> HTTP smoke check
```

## Test the application on Ubuntu

```bash
python3 -m unittest discover -s tests -v
python3 -m app.build_site --output dist
python3 -m http.server 8080 --directory dist
```

In another terminal, run `curl --fail http://localhost:8080` or open the URL in a browser. Stop the local server afterwards using Ctrl+C.

## Enable the optional public deployment

The [CD workflow](../.github/workflows/cd.yml) builds and tests on main pushes. Its public deployment is intentionally gated:

1. Go to this public repository's Settings -> Pages.
2. Under Build and deployment, choose GitHub Actions as the publishing source.
3. In Settings -> Secrets and variables -> Actions -> Variables, create ENABLE_PAGES with value true.
4. Review the github-pages environment protection: allow the intended main branch only, if applicable.
5. Open Actions -> CD - build and deploy static site -> Run workflow; select main.
6. Verify the real build and deploy jobs completed and visit the URL shown by the deployment step. Confirm it displays the expected title.

After enablement, subsequent pushes to main automatically run the pipeline. Choose intentionally: enabling Pages makes the generated site publicly accessible. It contains no credentials or personal information.

If the build passes but deployment is skipped, check ENABLE_PAGES and Pages configuration. If it fails, inspect token permissions, Pages setup and environment restrictions. The pipeline uses GitHub's short-lived credentials and only the deployment job has Pages and id-token write permissions.

## Real evidence checklist

- [x] CI workflow is green.
- [x] Build and upload step is successful.
- [x] Deploy job is green.
- [x] Public URL returns the expected site.
- [ ] Record actual screenshots and a short troubleshooting note.

Local code, hosted build and public deployment are verified. Screenshots remain optional additional evidence; the linked workflow run is the primary record. The course may accept another CD target; this self-contained implementation follows the official hub's static-site update example.

## Verified result

[GitHub Actions CD execution](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50471027784) passed the automated test and static-site build. The initial Pages deployment job was skipped because `ENABLE_PAGES` was not yet set to `true`.

On 19 December 2026, Pages was enabled and a [manual deployment run](https://github.com/abubakarmohamed170302-svg/CI-CD-notes/actions/runs/50487969875) completed successfully: tests, static-site build, artifact upload, Pages deployment and HTTP verification. The HTTP smoke check confirmed the live HTML contained `DevOps Delivery Lab`.

**Live site:** [DevOps Delivery Lab](https://abubakarmohamed170302-svg.github.io/CI-CD-notes/).
