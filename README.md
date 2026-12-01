# GitHub Actions demo

The same app as the GitLab demo (`../test`), with the same 3 steps, run by **GitHub Actions**:
**build → test → deploy**. Pushes to `main` also publish the result to GitHub Pages.

```
push ──► [ build ] ──► [ test ] ──► [ deploy ] ──► live site (GitHub Pages)
          lint +        pytest        only on
          build site                  main
```

## Project layout

| Path | What it is |
|---|---|
| `.github/workflows/ci.yml` | **The workflow definition**. GitHub picks it up automatically. |
| `app/calculator.py` | The "business logic" (tiny calculator) |
| `app/build_site.py` | Build step: renders the app into a static page in `public/` |
| `tests/` | Unit tests run in the test job |

## Setup

1. Create an empty repository on GitHub and push this folder to `main`.
2. **Settings > Pages > Build and deployment > Source**: choose **GitHub Actions**.
3. Open the **Actions** tab to watch the run. The site URL appears on the `deploy` job.

## Run locally

```bash
pip install -r requirements.txt
ruff check .                 # build: lint
python -m app.build_site     # build: -> public/index.html
pytest -v                    # test
```

## GitLab vs GitHub

| GitLab CI/CD | GitHub Actions |
|---|---|
| `.gitlab-ci.yml` | `.github/workflows/*.yml` |
| `stages:` run in order | jobs run in parallel; `needs:` sets the order |
| `image: python:3.12-slim` (container per job) | `runs-on: ubuntu-latest` + `actions/setup-python` |
| `tags: [local]` → self-managed runner | `runs-on: [self-hosted, local]` → self-hosted runner |
| `artifacts:` / `cache:` | `actions/upload-artifact` / `actions/cache` (or `setup-python` cache) |
| `rules:` | `if:` |
| `interruptible: true` | `concurrency: cancel-in-progress` |
| GitLab Pages (job named `pages`) | GitHub Pages (`deploy-pages` action) |

## Self-hosted runner

1. **Settings > Actions > Runners > New self-hosted runner**: follow the commands shown (download, `config.cmd --url ... --token ... --labels local`, `run.cmd`).
2. In `ci.yml` replace `runs-on: ubuntu-latest` with `runs-on: [self-hosted, local]`.

Note: unlike the GitLab Docker runner, the GitHub runner runs commands **directly on the machine** (no fresh container per job), so Python must be installed there and jobs share the same environment.
