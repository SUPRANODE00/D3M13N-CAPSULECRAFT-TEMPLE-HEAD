# Essential Signal & Format Converter — Adaptive Type Models Auto-Generator

Attribution: Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT.

Erik consented 2026-12-18 to exhaust resources and dialect conversion of
metaphorical/symbolic concepts as relevant to accomplishing objectives, using
the essential signal and format converter adaptive type models auto-generator.
This module is that converter. Standing boundaries are unchanged: SIMULATED
labelled, `external_actions_enabled=false`, consent-first, no real
tracing/telecom/satellite/PHI/credentials, blank values never guessed,
private repositories untouched, STOP revokes autonomy.

Implementation: [`converter/signal_format_converter.py`](../converter/signal_format_converter.py)
(Python standard library only) plus a JavaScript subset panel in `index.html`.

## Adaptive types

The converter detects the type of an input before converting it:

| Adaptive type | Example input | Notes |
|---|---|---|
| `symbolic_phrase` | `Temple Head`, `Radius Sweep` | Capsulecraft dialect term/phrase |
| `signed_digit` | `-9`, `0`, `+9` | Backbone row digit, −9…+9 only |
| `letter` / `word` | `Z`, `CONTINUITY` | A=1…Z=26, digital-root backbone digit |
| `bcode` | `B-9·0·m3·T1`, `B·Z8·1·m2` | Validated: bit and tunnel parity must match |
| `json` | `{"a": 1}` | Parsed; malformed JSON fails closed |
| `binary` | `0b1010`, `10101010` | Value decoded |
| `hex` | `0xdead` | Value + UTF-8 attempt |
| `unicode_codepoints` | `U+0041 U+00C9` | Decoded to text |
| `cartesian` | `(0, 0, 1.778)`, `x=1 y=2 z=3` | Z = zenith-axis |
| `spherical` | `r=2 theta=90 phi=45` | Degrees; round-trips with Cartesian |
| `latlon` | `lat=0 lon=0` | Typed coordinates only; range-checked |
| `sephirah` | `Kether` … `Malkuth` | Tree of Life index + backbone digit |
| `github_service` | `GitHub Actions`, `Pages` | Developer-dialect service meaning |

Blank, malformed, out-of-range, or unknown input raises `ConverterError`
(CLI exit `2`). Nothing is guessed to fill a gap.

## Dialect conversion

Capsulecraft ⇄ architectural developer dialect, both directions, covering
Temple Head, Principal/Representative states, bind point, projecting plane,
radius sweep, origin lock, zenith-axis, union of opposites, compartment
injunction, consent gate, witness, medium, original universe bubble,
backbone/tower/tunnel/stack `m`, Kabala sephiroth, Trade-Craft, Alife,
State-Craft, and more. Unknown terms return `matched=false` with the
developer value left `null` — unresolved, never invented.

```bash
python3 converter/signal_format_converter.py "Temple Head" --format dialect
# developer: "twin root node / projection host"
```

## Auto-generated formats

`generate_model(concept)` returns one dict with every binding:

- `json_schema` — JSON Schema (draft 2020-12) sketch with `data_state` and
  `external_actions_enabled` pinned as constants.
- `typescript` — generated `export interface …` source.
- `python_dataclass` — generated `@dataclass` source (compiles as-is).
- `dtdl` — DTDL interface sketch (`dtmi:capsulecraft:<slug>;1`).
- `bcodes` — backbone B-code sequence for the concept.
- `encodings` — UTF-8 hex, binary bytes, base64, Unicode codepoints.
- `signal_frame` — simulated frame: magic header + length + payload +
  CRC-16/CCITT-FALSE. `carrier="SIMULATED"`, `connection_verified=false`.
  `verify_frame(frame_hex)` recomputes the CRC; any tamper fails.

## Examples

```bash
python3 converter/signal_format_converter.py "Temple Head"
python3 converter/signal_format_converter.py "CONTINUITY" --format bcode
python3 converter/signal_format_converter.py --format json -- -9
python3 converter/signal_format_converter.py "r=1.778 theta=0 phi=0" --format all
python3 converter/signal_format_converter.py "GitHub Actions" --format dialect
```

## In-page panel

`index.html` carries a Converter panel (JavaScript subset): dialect lookup,
word→B-code, signed digit→bit/B-code, text→binary/hex/Unicode, and JSON
pretty-print, with copy/select fallback and status feedback. The Python module
is the full reference implementation.

## Tests

```bash
python3 -m unittest tests.test_converter -v   # converter suite
node --test tests/backbone.test.mjs           # backbone suite
```

Coverage: detection of every adaptive type, dialect both ways, required
terms, B-code/bit/parity validation, coordinate round-trip, lat/lon range,
frame CRC verify + tamper-fail, generated TS/Python/DTDL containing the
concept, generated Python compiling, CLI formats, blank/unknown fail-closed.
