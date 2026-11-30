import argparse
import json
import os
from pathlib import Path

import requests
from utils import list_folders_in_path, validate_version

CURRENT_DIR: Path = Path(__file__).resolve().parent
_REPO: str = "ITISFoundation/osparc-simcore"

_DRAFT: str = """Click on the link for a list of all the PRs released since `{previous_tag}`
https://github.com/{repo}/compare/{previous_tag}...master

**Draft release notes go below the line**
---
# Release Notes
### Highlights


<details>
<summary>Show detailed release notes</summary>

{collapsable_content}
</details>
"""


def _previous_tag(version: str) -> str:
    major, minor, _ = version.split(".")
    return f"{major}.{int(minor) - 1}.0"


def _headers() -> dict[str, str]:
    # A token lifts the unauthenticated rate limit; the release itself is public.
    token = os.environ.get("GITHUB_API_TOKEN") or os.environ.get("GITHUB_TOKEN")
    return {"Authorization": f"Bearer {token}"} if token else {}


def _release_body(version: str) -> str:
    url = f"https://api.github.com/repos/{_REPO}/releases/tags/v{version}"
    response = requests.get(url, headers=_headers(), timeout=30)
    response.raise_for_status()
    return json.loads(response.text)["body"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Write one release draft per product")
    parser.add_argument(
        "version", type=validate_version, help="The version number in the format X.X.X"
    )
    parser.add_argument(
        "--previous",
        help="Tag the draft compares against, defaults to the previous minor release",
    )
    args = parser.parse_args()

    collapsable_content = _release_body(args.version)
    previous_tag = args.previous or _previous_tag(args.version)
    draft = _DRAFT.format(
        repo=_REPO, previous_tag=previous_tag, collapsable_content=collapsable_content
    )

    for product_folder in list_folders_in_path(CURRENT_DIR.parent / "release-notes"):
        draft_file = product_folder / f"v{args.version}.md"
        if draft_file.exists():
            print(f"{draft_file} already exists, keeping it")
            continue
        draft_file.write_text(draft)
        print(f"wrote {draft_file}")


if __name__ == "__main__":
    main()
