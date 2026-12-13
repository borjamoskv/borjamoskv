# The rhythm on the sleeve

The [profile cover](../README.md) links to [Bakala de Troya on Bandcamp](https://borjamoskv.bandcamp.com/track/bakala-de-troya). The sixteen pads under the title illustrate a separate FL Studio MCP example. They are independent of the recording.

## Play it in your browser

[Open Five in Sixteen in Strudel](https://strudel.cc/#Ly8gRklWRSBJTiBTSVhURUVOIC8gQk9SSkEgTU9TS1YKc2V0Y3BtKDEwNC80KQoKLy8gMDEgLyBUdW5lIHRoZSBraWNrCiQ6IHMoImJkIikKICAuc3RydWN0KCJ4IH4gfiB4ICB%2BIH4geCB%2BICB%2BIHggfiB%2BICB4IH4gfiB%2BIikKICAuZ2FpbigiMSAwLjczQDE1IikKICAuc3BlZWQoc2xpZGVyKDEsIDAuNiwgMS41LCAwLjAxKSkKICAuY29sb3IoIiNmZjYyMzgiKQogIC5fcGlhbm9yb2xsKHtjeWNsZXM6IDF9KQoKLy8gMDIgLyBCcmluZyBpbiB0aGUgaGF0cwokOiBzKCJbfiBoaF0qNCIpCiAgLmdhaW4oc2xpZGVyKDAsIDAsIDAuNiwgMC4wMSkp) and press **play**. The first slider changes the pitch of the kick. The second fades in offbeat hi-hats, which start silent and are separate from the MIDI part. If the welcome panel covers the controls on a phone, close it with **×**.

To change the groove, replace the last `~` with `x` in the `struct` line and press **update**. Listen for the extra hit just before the loop starts again.

The [long URL format](https://strudel.cc/technical-manual/project-start/) stores the program in the link itself. You can also paste this code into a blank editor at [strudel.cc](https://strudel.cc/).

```js
// FIVE IN SIXTEEN / BORJA MOSKV
setcpm(104/4)

// 01 / Tune the kick
$: s("bd")
  .struct("x ~ ~ x  ~ ~ x ~  ~ x ~ ~  x ~ ~ ~")
  .gain("1 0.73@15")
  .speed(slider(1, 0.6, 1.5, 0.01))
  .color("#ff6238")
  ._pianoroll({cycles: 1})

// 02 / Bring in the hats
$: s("[~ hh]*4")
  .gain(slider(0, 0, 0.6, 0.01))
```

## Read the pattern

Read from left to right. The tall orange pads are hits. The shorter bars are rests. The four groups below each span one beat of a 4/4 bar.

```text
1... 2... 3... 4...
x..x ..x. .x.. x...
```

The [published rhythm generator](https://github.com/borjamoskv/flstudio-mcp/blob/2d4a9678448d2ceded400c653d8f9b021d551a04/scripts/euclidean_rhythm_generator.py#L13-L34) returns hits on steps 1, 4, 7, 10 and 13 for `bjorklund(5, 16)`. The gaps between hits, including the wrap to the next bar, are 3, 3, 3, 3 and 4 steps.

[Download the MIDI loop](https://raw.githubusercontent.com/borjamoskv/borjamoskv/ddf552e5ddf89e44355c80329fcfc919a818b521/assets/five-in-sixteen.mid) or recreate it. To generate the notes, [set up FL Studio MCP](https://github.com/borjamoskv/flstudio-mcp) and call [`fl_generate_euclidean_rhythm`](https://github.com/borjamoskv/flstudio-mcp/blob/2d4a9678448d2ceded400c653d8f9b021d551a04/mcp_server.py#L516-L538) with these arguments. Setting swing to 50 keeps the hits on the grid.

```json
{"pulses": 5, "steps": 16, "bars": 1, "bpm": 104, "swing_percent": 50, "note_number": 36, "track_name": "Five in sixteen"}
```

The clip uses drum note 36 on channel 10. Assign a kick drum to that note if your sequencer opens a silent track. The generator ends the track at the final note release, 1,524 ticks into the bar. The downloadable version adds a 4/4 time signature and keeps the remaining 396 ticks of silence so the next bar starts at tick 1,920 (480 ticks per beat).

## Artwork and navigation

The title is drawn with vector paths so the lettering stays consistent without a font download. Rotated ellipses form the record grooves. Both SVGs share a 960 × 300 viewBox. GitHub selects the [light or dark version](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github) and uses the light version as the fallback.

The song has a text link as well as a linked cover. The three projects lead to a rhythm generator, a portrait and a recorded authorization demo. [GitHub’s disclosure element](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) keeps the other projects accessible by keyboard.

## Checks

From the repository root, run

```sh
python3 -I -m unittest discover -s tests -p test_profile.py -v
python3 -B tests/check_public_links.py
git diff --check
```

The offline tests compare the Strudel links with the code above and the kick pattern with both covers. The online check covers public repositories and compares the MIDI download with the local clip. The two download links point directly to the commit containing the MIDI file so GitHub skips its file viewer. When replacing the clip, update both links to the new commit.

Check music and project pages separately. Preview both themes on GitHub, follow the cover and text links, and expand the project list with the keyboard. With images blocked, the song, DJ set and project links should remain available.
