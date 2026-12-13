"""Offline regression checks for the hand-edited profile."""

import base64
import io
import json
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest.mock import patch
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
REPO = re.compile(r"https://github[.]com/borjamoskv/([a-z0-9._-]+)", re.I)


def project_names(markdown: str) -> set[str]:
    return {match.casefold().removesuffix(".git") for match in REPO.findall(markdown)}


class PublicProfileTests(unittest.TestCase):
    def test_both_color_schemes_have_a_local_image_and_accessible_fallback(self) -> None:
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        picture_match = re.search(r"<picture>.*?</picture>", profile, re.S)
        self.assertIsNotNone(picture_match, "Profile picture markup is missing")
        assert picture_match is not None
        picture = ET.fromstring(picture_match.group())
        sources = {node.attrib["media"]: node.attrib["srcset"]
                   for node in picture.findall("source")}
        self.assertEqual(set(sources), {
            "(prefers-color-scheme: dark)", "(prefers-color-scheme: light)",
        })
        fallback = picture.find("img")
        self.assertIsNotNone(fallback)
        assert fallback is not None
        self.assertTrue(fallback.attrib.get("alt", "").strip())
        self.assertEqual(fallback.attrib["src"], sources["(prefers-color-scheme: light)"])
        dimensions = set()
        for source in sources.values():
            with self.subTest(source=source):
                path = (ROOT / source).resolve()
                self.assertTrue(path.is_relative_to(ROOT.resolve()))
                self.assertTrue(path.is_file(), f"Missing profile image: {source}")
                self.assertLess(path.stat().st_size, 8192)
                svg = ET.parse(path).getroot()
                dimensions.add(svg.attrib["viewBox"])
        self.assertEqual(len(dimensions), 1, "Theme variants must preserve the layout")

    def test_profile_vectors_render_without_scripts_fonts_or_external_requests(self) -> None:
        namespace = {"svg": "http://www.w3.org/2000/svg"}
        allowed = {"svg", "title", "desc", "defs", "ellipse", "clipPath",
                   "rect", "g", "path", "text", "use", "circle"}
        images = list((ROOT / "assets").glob("profile-banner*.svg"))
        self.assertTrue(images)
        for path in images:
            with self.subTest(path=path.name):
                svg = ET.parse(path).getroot()
                self.assertTrue(svg.findtext("svg:title", namespaces=namespace))
                self.assertTrue(svg.findtext("svg:desc", namespaces=namespace))
                ids = {node.attrib["id"] for node in svg.iter() if "id" in node.attrib}
                for node in svg.iter():
                    self.assertIn(node.tag.removeprefix("{http://www.w3.org/2000/svg}"), allowed)
                    for name, value in node.attrib.items():
                        self.assertFalse(name.lower().startswith("on"))
                        self.assertNotEqual(name, "style")
                        self.assertNotRegex(value, r"(?:https?:|data:|//)")
                        if name.endswith("href"):
                            self.assertTrue(value.startswith("#"))
                            self.assertIn(value[1:], ids)
                        for reference in re.findall(r"url\(#([^)]+)\)", value):
                            self.assertIn(reference, ids)

    def test_links_reference_active_public_projects(self) -> None:
        ledger = (ROOT / "FLEET_LEDGER.md").read_text(encoding="utf-8")
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        active = project_names("\n".join(row for row in ledger.splitlines() if "`ACTIVE`" in row))
        selected = project_names(profile)
        self.assertTrue(active, "Public inventory missing or format changed")
        self.assertTrue(selected, "No project links found")
        self.assertFalse(selected - active, "A project link is missing from the active public index")
        self.assertNotIn("CORTEX-PROFILE-AGENT:START", profile)

    def test_remix_links_load_the_documented_pattern_on_both_covers(self) -> None:
        guide = (ROOT / "docs/profile-design.md").read_text(encoding="utf-8")
        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        link = re.compile(r"\]\(https://strudel\.cc/#([^)]+)\)")
        fragments = link.findall(profile)
        self.assertEqual(len(fragments), 1)
        self.assertEqual(link.findall(guide), fragments)
        program = base64.b64decode(unquote(fragments[0]), validate=True).decode("utf-8")
        self.assertIn("```js\n" + program + "\n```", guide)
        self.assertIn("setcpm(104/4)", program)
        pattern = re.findall(r'\.struct\("([x~ ]+)"\)', program)
        self.assertEqual(len(pattern), 1)
        steps = pattern[0].split()
        self.assertEqual(len(steps), 16)
        self.assertEqual([i for i, step in enumerate(steps, 1) if step == "x"], [1, 4, 7, 10, 13])
        for path in (ROOT / "assets").glob("profile-banner*.svg"):
            with self.subTest(cover=path.name):
                pads = ET.parse(path).findall(".//{*}use[@href='#step']")
                self.assertEqual(["x" if "fill" in pad.attrib else "~" for pad in pads], steps)

    def test_midi_download_matches_the_clip_on_both_pages(self) -> None:
        from check_public_links import check_midi

        profile = (ROOT / "README.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/profile-design.md").read_text(encoding="utf-8")
        clip = (ROOT / "assets/five-in-sixteen.mid").read_bytes()
        self.assertTrue(clip.startswith(b"MThd"))
        with patch("check_public_links.urlopen") as mock_get:
            with self.assertRaises(ValueError):
                check_midi(profile, guide.replace("raw.githubusercontent.com", "github.com"), clip)
            mock_get.assert_not_called()
            mock_get.return_value = io.BytesIO(clip)
            check_midi(profile, guide, clip)
            for wrong in (clip[:-1], clip + b"x", b"<html>file viewer</html>"):
                mock_get.return_value = io.BytesIO(wrong)
                with self.assertRaises(ValueError):
                    check_midi(profile, guide, clip)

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
