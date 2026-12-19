# Essential Signal & Format Converter — Adaptive Type Models Auto-Generator

Attribution: Erik Ivan Rivera, DBA D3M13N 𖤐 CAPSULECRAFT.

Adaptive conversion between Capsulecraft symbolic dialect, architectural
developer dialect, backbone B-codes, common encodings, coordinate frames,
generated type models, and a simulated signal frame. Python standard library
only; no network, no carrier, no external actions.

`data_state=SIMULATED` · `external_actions_enabled=false`

## CLI

```bash
python3 converter/signal_format_converter.py "Temple Head"
python3 converter/signal_format_converter.py "Temple Head" --format ts
python3 converter/signal_format_converter.py "Radius Sweep" --format dtdl
python3 converter/signal_format_converter.py "CONTINUITY" --format bcode
python3 converter/signal_format_converter.py --format json -- -9
python3 converter/signal_format_converter.py "Kether" --format frame
```

Formats: `all` (default, full model JSON), `json`, `ts`, `python`, `dtdl`,
`bcode`, `frame`, `dialect`. Blank, malformed, or unknown input exits `2`
with a clear error — fail closed, never guessed.

## Library

```python
from signal_format_converter import generate_model, translate_dialect, verify_frame

model = generate_model("Temple Head")
model["adaptive_type"]        # "symbolic_phrase"
model["dialect"]["developer"] # "twin root node / projection host"
model["bcodes"]               # letter B-code sequence
model["typescript"]           # generated interface source
verify_frame(model["signal_frame"]["frame_hex"])  # True
```

## Boundaries

Simulated / educational only. The signal frame's carrier is `SIMULATED` and
`connection_verified=false`; nothing is transmitted. Typed coordinates only —
no live location. No PHI, credentials, or personal identifiers. Unknown
dialect terms return `matched=false` with the value left unresolved.

Full guide: [../docs/CONVERTER.md](../docs/CONVERTER.md).
Tests: `python3 -m unittest tests.test_converter -v`
