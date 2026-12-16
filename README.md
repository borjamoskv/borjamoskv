# Borja Moskv

<a href="https://borjamoskv.bandcamp.com/track/bakala-de-troya">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-banner.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/profile-banner-light.svg" />
    <img src="./assets/profile-banner-light.svg" width="960" alt="Listen to Bakala de Troya by Borja Moskv on Bandcamp" />
  </picture>
</a>

DJ, electronic producer and systems builder in Bilbao, Basque Country. I release music as **Bakala de Troya** and build music tools, interactive web projects and systems for AI-agent permissions.

## Music

**[Listen on Bandcamp](https://borjamoskv.bandcamp.com/track/bakala-de-troya)** · [DJ set on YouTube](https://www.youtube.com/watch?v=YvGpocK-Iqg)

## Selected projects

### 01 / FL Studio MCP — Music tools

A local [MCP server and MIDI bridge for FL Studio](https://github.com/borjamoskv/flstudio-mcp) lets you control transport, the mixer and patterns. The five orange pads on the cover mark a 5/16 Euclidean kick loop ([pattern notes](./docs/profile-design.md)).

**[Play and remix in Strudel](https://strudel.cc/#Ly8gRklWRSBJTiBTSVhURUVOIC8gQk9SSkEgTU9TS1YKc2V0Y3BtKDEwNC80KQoKLy8gMDEgLyBUdW5lIHRoZSBraWNrCiQ6IHMoImJkIikKICAuc3RydWN0KCJ4IH4gfiB4ICB%2BIH4geCB%2BICB%2BIHggfiB%2BICB4IH4gfiB%2BIikKICAuZ2FpbigiMSAwLjczQDE1IikKICAuc3BlZWQoc2xpZGVyKDEsIDAuNiwgMS41LCAwLjAxKSkKICAuY29sb3IoIiNmZjYyMzgiKQogIC5fcGlhbm9yb2xsKHtjeWNsZXM6IDF9KQoKLy8gMDIgLyBCcmluZyBpbiB0aGUgaGF0cwokOiBzKCJbfiBoaF0qNCIpCiAgLmdhaW4oc2xpZGVyKDAsIDAsIDAuNiwgMC4wMSkp)** — press **play** to tune the kick and mix in the hi-hats *(on mobile, close the **welcome** panel with × first)*.

[Download MIDI (104 BPM)](https://raw.githubusercontent.com/borjamoskv/borjamoskv/ddf552e5ddf89e44355c80329fcfc919a818b521/assets/five-in-sixteen.mid) · [Tool catalogue](https://github.com/borjamoskv/flstudio-mcp/blob/main/docs/tools.md)

### 02 / Naroa Gutiérrez Gil — Digital museum

An online museum for Bilbao portrait artist Naroa Gutiérrez Gil in Basque, Spanish and English, featuring works such as [*Marilyn Rocks*](https://naroagutierrezgil.com/en/obra/marilyn-rocks/) on natural slate. Turn on sound and your browser synthesizes the soundtrack live.

**[Enter the museum](https://naroagutierrezgil.com/en/)** · [Source code](https://github.com/borjamoskv/naroa.online)

### 03 / BABYLON-60 — AI-agent permissions

BABYLON-60 is a single-use permission system for AI agents: permission is tied to a specific target and stays used after a restart. In the recorded demo, one file write succeeds; a different target is rejected and a second write after restart is blocked. A public verification mirror checks manifest integrity and compiles the `AX0` proof in Lean.

**[Inspect the demo](https://babylon60.com/en/demo/)** · [Verify in Lean](https://github.com/borjamoskv/babylon60-verification) · [Install locally](https://github.com/borjamoskv/babylon60-installer)

<details>
<summary><strong>More projects</strong> · Languages, binary analysis and macOS</summary>

- **[AXIOM-0](https://github.com/borjamoskv/axiom-0)** — Rust type checker implementing quantitative type theory.
- **[Anvil](https://github.com/borjamoskv/anvil-lang)** — Rust contract checker backed by Z3, with separate formal models in Lean.
- **[C5-REA](https://github.com/borjamoskv/c5-rea)** — Structural inspector for native binaries and Electron archives.
- **[Mac Maestro](https://github.com/borjamoskv/mac-maestro)** — macOS accessibility-driven UI automation with structured execution traces.

</details>

---

[Public repositories](./FLEET_LEDGER.md) · [Profile checks](https://github.com/borjamoskv/borjamoskv/actions/workflows/profile-agent.yml) · [License](./LICENSE.md) · [Security](./SECURITY.md)
