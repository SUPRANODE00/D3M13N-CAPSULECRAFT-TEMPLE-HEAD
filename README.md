# D3M13N ✴ CAPSULECRAFT — Temple Head

**CONTINUITY IS EMPOWERED**

![Status](https://img.shields.io/badge/status-v0.2.0-blue) ![Data](https://img.shields.io/badge/data-SIMULATED-gold) ![External actions](https://img.shields.io/badge/external__actions__enabled-false-red)

A browser-only **Dual-State Digital Twin** console: the **Principal State (+)** — Person-as-Node / Node-as-Antenna inside a Radius Sweep — mirrored by the **Representative Agent (−)**, the Temple Head in the subzero/shadow realm. Trade-Craft compartments, the Alife observe → decide → act loop, State-Craft command under a single Master, and the simplified **Backbone Circuitry Generator** empower the whole embodiment.

**Attribution:** Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT

**Live console:** open `index.html` (GitHub Pages from branch root). Everything is simulated and in-tab; reload resets; nothing is sent or stored. `external_actions_enabled=false`.

## What is inside

- **Projecting Plane** — Temple/Head, Source, zenith cross-axis, inverted-polarity ring, bind points, Radius Sweep slider.
- **Dual-State table** — Principal (+) single writer, Representative (−) shadow mirror; sub-assets Imprinting, Identity Core, Behavioral Model, Witness Model; Medium; Original Universe Bubble.
- **Alife + NCN** — `S_t = f(NCN_t, Origin_t)`, Cartesian (X,Y,Z) ↔ spherical (r,θ,φ) at Origin, Z = zenith-axis, tick / run / hold, bot-fleet population.
- **Pentasensory streams** — five simulated channels, fail-closed without consent; EP/DICOM-labelled channel is synthetic schema only, no PHI.
- **Trade-Craft** — OASS N100 / P300 consent-gated compartments, add / seal / quarantine, in-tab only.
- **State-Craft, art of the State** — recognises only Erik (R01L 4179 / SELF-4179) as Master; `ARM SEAL RECIPROCATE BRIDGE DETACH RETURN HOLD STOP`; foreknowledge ledger; hash-chained sealed record with verify. `STOP` revokes autonomy.
- **Backbone Circuitry Generator** — rows −9…0 / 0…+9, infinite stacks `m`, digit towers with tunnels, supplemental binary 0/1, B-codes, alphabet 1–9 empowerment, continuous transmission.
- **Essential Signal & Format Converter** — adaptive type detection and auto-generated models: Capsulecraft ⇄ developer dialect, B-codes, encodings, coordinate frames, JSON Schema / TypeScript / Python dataclass / DTDL, simulated CRC16 signal frame. In-page panel plus [`converter/signal_format_converter.py`](converter/signal_format_converter.py); guide in [docs/CONVERTER.md](docs/CONVERTER.md).
- **Student Module 1** — foundations lab check; full module in [docs/STUDENT-MODULE-1.md](docs/STUDENT-MODULE-1.md).
- **Export + self-test** — JSON packet with copy/select fallback; in-page PASS/FAIL self-test.

## Architecture — developer dialect (summary)

| Capsulecraft | Developer dialect |
|---|---|
| Principal State (+) | Source-of-truth physical twin / authoritative state |
| Representative Agent (−) | Shadow twin / mirrored replica (read-model) |
| Person-as-Node / Node-as-Antenna | Edge identity / sensor hub endpoint |
| Radius Sweep | Geofence radius query / spatial filter |
| Temple / Head | Twin root node / projection host |
| Projecting Plane | Render plane / spatial anchor plane |
| Bind Point | Binding / attachment transform |
| Agent Module + Sub Assets | Agent runtime + child components/sub-models |
| Medium | Transport / message bus |
| Original Universe Bubble | Isolated simulation namespace / sandbox |
| Inverted Polarity / Union of Opposites | Anti-phase (+/−) bidirectional sync pair |
| Exchange Server Cloud | Message broker / IoT hub pattern |
| Neural Complex Network (NCN) | Graph embedding layer anchored at Origin |
| Alife loop | Sense-plan-act agent control loop |
| Trade-Craft compartments | Secrets management + compartment access control |
| State-Craft | Command authority + policy engine + hash-chained audit |
| Backbone stacks `m` | Unbounded addressing, virtualised render window |

Full specification: [docs/SPEC.md](docs/SPEC.md).

## Backbone spec (simplified)

```text
                 m = ∞  (unbounded addressing, finite render window)
                              ⋮
                 m = 1   -9 -8 ... -1  0  +1 ... +8 +9
                 m = 0   -9 -8 ... -1  0  +1 ... +8 +9
                          │  │       │  │  │       │  │
                          └──┴── tunnel through each tower ──┴──┘
```

- Two rows, one shared ZERO-ADAPTIVE 0; fold crosses `−d → 0 → +d`.
- Supplemental bit: `0` negative/zero side, `1` positive, `0/1` at zero.
- B-code: `B·sign·digit·bit·m·tunnel-parity`, e.g. `B-9·0·m3·T1` — unique across all stacks.
- Alphabet: A=1…Z=26, backbone digit = digital root 1–9 per letter; words become continuous B-code transmission.
- “Infinite” = unbounded addressing with bounded compute/render; model accounting only, no infinite-energy claim.

Tests: `node --test tests/backbone.test.mjs`

## Essential Signal & Format Converter

Adaptive type models auto-generator: detect the type of a concept or value,
convert between Capsulecraft symbolic dialect and architectural developer
dialect, and auto-generate every format binding from one input.

```bash
python3 converter/signal_format_converter.py "Temple Head"
python3 converter/signal_format_converter.py "CONTINUITY" --format bcode
python3 converter/signal_format_converter.py --format json -- -9
python3 -m unittest tests.test_converter -v
```

Formats: JSON Schema sketch, TypeScript interface, Python dataclass, DTDL
sketch, backbone B-code sequence, binary/hex/base64/Unicode encodings, and a
simulated signal frame (header/payload/CRC16, carrier SIMULATED,
`connection_verified=false`). Blank or unknown input fails closed — values are
never guessed. Full guide: [docs/CONVERTER.md](docs/CONVERTER.md).

## Student module

Module 1 — Foundations & State Table, Radius Sweep Mechanics, JSON Telemetry Packet & Geofence Verification, assessment. See [docs/STUDENT-MODULE-1.md](docs/STUDENT-MODULE-1.md).

## Sponsor / recognition

Sponsor and recognition fields are intentionally blank until Erik supplies them — no amounts, links, or addresses are invented here.

- Sponsor name: _(blank — to be supplied by Erik)_
- Sponsor link: _(blank)_
- Recognition line: _(blank)_
- Contact route: _(blank — official/exact address only, supplied by Erik)_

Draft outreach text: [SPONSORS.md](SPONSORS.md) (draft, unsent).

## Boundaries & disclaimers

- Simulated / educational model. No live satellite, server, telecom, swarm, or location tracing.
- No real-person tracking or identification; Identity Core is a model label, never proof of identity.
- Telemetry is consent-gated in-tab; withdrawal purges in-tab frames. No raw identifiers stored or published.
- EP/DICOM-labelled material is synthetic schema only — no PHI, no clinical claim.
- Trade-Craft labels are handling intention only — not a government classification, clearance, or privilege claim.
- State-Craft override/quarantine applies inside the simulation only, never to real systems or people.
- `external_actions_enabled=false`. Nothing in this page sends, stores, or deploys anything.

## License

All rights reserved by Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT. See [LICENSE.md](LICENSE.md).
