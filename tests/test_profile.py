"""Offline regression checks for the hand-edited profile."""

import io
import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
REPO = re.compile(r"https://github[.]com/borjamoskv/([a-z0-9._-]+)", re.I)


def project_names(markdown: str) -> set[str]:
    return {match.casefold().removesuffix(".git") for match in REPO.findall(markdown)}


class PublicProfileTests(unittest.TestCase):
    def test_links_reference_active_public_projects(self) -> None:
        ledger = (ROOT / "FLEET_LEDGER.md").read_text(encoding="utf-8")
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        active = project_names("\n".join(row for row in ledger.splitlines() if "`ACTIVE`" in row))
        selected = project_names(profile)
        self.assertTrue(active, "Public inventory missing or format changed")
        self.assertTrue(selected, "No project links found")
        self.assertFalse(selected - active, "A project link is missing from the active public index")
        self.assertNotIn("CORTEX-PROFILE-AGENT:START", profile)

    def test_links_normalize_case_and_release_paths(self) -> None:
        sample = "[Demo](https://github.com/borjamoskv/Demo/releases)"
        self.assertEqual(project_names(sample), {"demo"})

    def test_validation_cannot_push_a_new_profile(self) -> None:
        workflow = (ROOT / ".github/workflows/profile-agent.yml").read_text(encoding="utf-8")
        self.assertIn("contents: read", workflow)
        self.assertIn("persist-credentials: false", workflow)
        for marker in ("contents: write", "git push", "profile_agent_bridge.py", "self-hosted"):
            self.assertNotIn(marker, workflow)

    def test_public_lookup_rejects_archival_redirects_and_private_results(self) -> None:
        from check_public_links import check_repository

        original = {"full_name": "borjamoskv/AXIOM-0", "private": False,
                    "archived": False, "disabled": False}
        with patch("check_public_links.urlopen") as mock_get:
            mock_get.return_value = io.StringIO(json.dumps(original))
            check_repository("axiom-0")
            self.assertFalse(mock_get.call_args.args[0].has_header("Authorization"))
            for key, value in (("archived", True), ("private", True),
                               ("disabled", True), ("full_name", "different/axiom-0")):
                with self.subTest(key=key):
                    mock_get.return_value = io.StringIO(json.dumps({**original, key: value}))
                    with self.assertRaises(ValueError):
                        check_repository("axiom-0")
