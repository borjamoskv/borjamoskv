# Profile design

Research reviewed on 13 December 2026. These are design references, not an objective ranking of GitHub profiles.

## References and decisions

| Reference | Observed pattern | Application here |
| --- | --- | --- |
| [Anthony Fu](https://github.com/antfu/antfu) | Compact navigation puts destinations first. | Three direct entry points: music tools, the museum and agent infrastructure. |
| [Simon Willison](https://github.com/simonw/simonw) | Specific projects, releases and writing make the work inspectable. | Link to the actual tool catalog, museum and verification mirror. Keep this profile hand-edited; its existing checks have read-only permissions. |
| [Sindre Sorhus](https://github.com/sindresorhus/sindresorhus) | A distinctive personal identity can carry the profile. | Lead with Bakala de Troya and an original record-sleeve composition. |
| [DIA / Nuits Sonores](https://the-brandidentity.com/project/dia-studio-builds-a-generative-tool-that-makes-nuits-sonores-pulse-2) | A generative visual system connects electronic music with disciplined typography. | Original repeated-ellipse geometry, a restrained palette and large typography. No artwork or templates copied. |
| [GitHub: responsive imagery](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github) | Native `picture` sources support light and dark preferences. | Two local SVG palettes with identical geometry and a light fallback. |
| [GitHub: collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) | `details` keeps secondary material available on demand. | Four additional projects remain reachable by keyboard. |
| [W3C: images of text](https://www.w3.org/WAI/WCAG22/Understanding/images-of-text.html) | Important information should remain available as text. | Name, aliases, descriptions, project headings and navigation are native text outside the decorative artwork. |

## Visual system

The two `assets/profile-banner*.svg` files use the same 960 × 360 viewBox. The signal study consists of 24 ellipses, rotated in 7.5-degree steps around a shared center. It is decorative geometry, not an audio waveform, contribution graph or benchmark.

The light palette uses paper `#f0eee7`, ink `#141517` and oxide `#b33b1e`. The dark palette swaps paper and ink, with `#ff7047` as the accent. Small metadata uses dedicated muted colors; those labels are decorative and repeat information available in native text.

The images are static, under 8 KiB each, and use local SVG references only. No font downloads, third-party image services, animation, JavaScript or generated activity claims are required. The selected-work section is a single column so descriptions and calls to action can wrap on narrow screens.

## Maintenance

Run the existing checks from the repository root:

```sh
python3 -I -m unittest discover -s tests -p test_profile.py -v
python3 -B tests/check_public_links.py
git diff --check
```

The offline suite checks project membership, read-only validation, both image sources, fallback text, asset dimensions and self-contained SVG primitives. The online check verifies anonymous GitHub repository access. Banner changes also trigger the existing profile workflow.

Before changing the layout, inspect the actual GitHub rendering at 320, 390, 768 and 1440 CSS pixels in light and dark modes. Check for horizontal overflow, confirm the selected image, and open and close Further work with the keyboard. Repeat once with images blocked: identity and every project destination must still be readable. These checks cover this profile; they are not a claim of full WCAG conformance for GitHub.
