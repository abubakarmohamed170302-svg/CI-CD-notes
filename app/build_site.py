"""Generate a small static DevOps delivery demo without external dependencies."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path

STAGES = ("Commit", "Test", "Build", "Deploy", "Verify")


def render_site(stages=STAGES):
    """Render an escaped, accessible list of delivery stages."""
    steps = "\n".join(f"<li>{escape(stage)}</li>" for stage in stages)
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DevOps Delivery Lab</title>
<style>
body {{font-family: system-ui, sans-serif; margin: 2rem auto; padding: 0 1rem; max-width: 750px; color: #172033; background: #f5f7fb;}}
main {{background: white; border: 1px solid #d3dae6; padding: 2rem; border-radius: 14px;}}
li {{padding: .6rem; border-bottom: 1px solid #e3e8f2;}}
</style>
</head>
<body><main>
<h1>DevOps Delivery Lab</h1>
<p>A small static site generated from Python for CI/CD practice.</p>
<h2>Delivery stages</h2><ol>{steps}</ol>
<p>Verify the site's actual deployment in GitHub Actions.</p>
</main></body></html>
"""


def build_site(output_dir):
    """Write the generated file to a caller-supplied directory."""
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    path = output / "index.html"
    path.write_text(render_site(), encoding="utf-8")
    return path


def main():
    parser = ArgumentParser()
    parser.add_argument("--output", default="dist")
    args = parser.parse_args()
    print(build_site(args.output))


if __name__ == "__main__":
    main()
