"""Recheck curated GitHub repositories with anonymous read access."""

import json
from pathlib import Path
from urllib.request import Request, urlopen

from test_profile import project_names


def check_repository(name: str) -> None:
    full_name = f"borjamoskv/{name}"
    request = Request(f"https://api.github.com/repos/{full_name}", headers={
        "User-Agent": "borjamoskv-public-profile",
        "Accept": "application/vnd.github+json",
    })
    with urlopen(request, timeout=15) as response:
        metadata = json.load(response)
    if (metadata["full_name"].casefold() != full_name.casefold()
            or metadata["private"] is not False
            or metadata["archived"] is not False
            or metadata["disabled"] is not False):
        raise ValueError(f"{name} must be public, enabled and maintained at its canonical URL")


if __name__ == "__main__":
    projects = project_names(Path("README.md").read_text(encoding="utf-8"))
    if not projects:
        raise ValueError("No project links found in README.md")
    for project in sorted(projects):
        check_repository(project)
    print(f"Checked anonymous access to {len(projects)} public repositories.")
