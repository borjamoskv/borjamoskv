"""Check public repositories and the MIDI download with anonymous read access."""

import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

from test_profile import project_names

MIDI_LINK = re.compile(
    r"\]\((https://raw\.githubusercontent\.com/borjamoskv/borjamoskv/"
    r"[0-9a-f]{40}/assets/five-in-sixteen\.mid)\)"
)


def check_midi(profile: str, guide: str, clip: bytes) -> None:
    links = MIDI_LINK.findall(profile)
    if len(links) != 1 or MIDI_LINK.findall(guide) != links:
        raise ValueError("Both pages must link directly to the same pinned MIDI clip")
    with urlopen(links[0], timeout=15) as response:
        if response.read(len(clip) + 1) != clip:
            raise ValueError("The MIDI download differs from assets/five-in-sixteen.mid")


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
    profile = Path("README.md").read_text(encoding="utf-8")
    projects = project_names(profile)
    if not projects:
        raise ValueError("No project links found in README.md")
    for project in sorted(projects):
        check_repository(project)
    print(f"Checked anonymous access to {len(projects)} public repositories.")
    check_midi(profile, Path("docs/profile-design.md").read_text(encoding="utf-8"),
               Path("assets/five-in-sixteen.mid").read_bytes())
    print("The public MIDI download matches the local clip.")
