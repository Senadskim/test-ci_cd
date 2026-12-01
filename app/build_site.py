"""Build step: turns the app into a static website in ./public.

The workflow passes info about the running pipeline as environment variables
(mapped to the CI_* names in ci.yml). We print them on the page so you
can see which pipeline produced the deployed version.
"""

import os
from datetime import datetime, timezone
from pathlib import Path

from app.calculator import add, divide, multiply, subtract

OUT_DIR = Path("public")


def env(name: str, default: str = "local") -> str:
    return os.environ.get(name, default)


def render() -> str:
    examples = [
        ("add(2, 3)", add(2, 3)),
        ("subtract(10, 4)", subtract(10, 4)),
        ("multiply(6, 7)", multiply(6, 7)),
        ("divide(9, 3)", divide(9, 3)),
    ]
    rows = "\n".join(f"<tr><td><code>{e}</code></td><td>{r}</td></tr>" for e, r in examples)
    built_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    pipeline_url = env("CI_PIPELINE_URL", "#")

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>GitHub Actions Demo</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 720px; margin: 40px auto; padding: 0 16px; color: #222; }}
  h1 {{ color: #8250df; }}
  .stages {{ display: flex; gap: 8px; align-items: center; margin: 24px 0; flex-wrap: wrap; }}
  .stage {{ background: #108548; color: #fff; padding: 8px 16px; border-radius: 20px; font-weight: 600; }}
  .arrow {{ color: #888; }}
  table {{ border-collapse: collapse; width: 100%; }}
  td, th {{ border-bottom: 1px solid #eee; padding: 8px; text-align: left; }}
  .meta {{ background: #f6f6f6; padding: 12px 16px; border-radius: 8px; font-size: 14px; }}
</style>
</head>
<body>
  <h1>GitHub Actions Demo</h1>
  <p>This page was built, tested and deployed automatically by a GitHub Actions workflow.</p>

  <div class="stages">
    <span class="stage">1. build</span><span class="arrow">&rarr;</span>
    <span class="stage">2. test</span><span class="arrow">&rarr;</span>
    <span class="stage">3. deploy</span>
  </div>

  <h2>App output</h2>
  <table>
    <tr><th>Call</th><th>Result</th></tr>
    {rows}
  </table>

  <h2>Build info</h2>
  <div class="meta">
    <div>Commit: <code>{env("CI_COMMIT_SHORT_SHA")}</code> on branch <code>{env("CI_COMMIT_REF_NAME")}</code></div>
    <div>Pipeline: <a href="{pipeline_url}">#{env("CI_PIPELINE_ID")}</a></div>
    <div>Built at: {built_at}</div>
  </div>
</body>
</html>
"""


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "index.html").write_text(render(), encoding="utf-8")
    print(f"Site written to {OUT_DIR / 'index.html'}")


if __name__ == "__main__":
    main()
