#!/usr/bin/env python3
"""Essential Signal & Format Converter — Adaptive Type Models Auto-Generator.

D3M13N CAPSULECRAFT / Temple Head. Attribution: Erik Ivan Rivera,
DBA D3M13N 𖤐 CAPSULECRAFT.

Adaptive conversion between Capsulecraft symbolic dialect, architectural
developer dialect, backbone B-codes, common encodings, coordinate frames,
generated type models (JSON schema-ish, TypeScript, Python dataclass, DTDL
sketch) and a simulated signal frame.

Boundaries: SIMULATED / educational only. ``external_actions_enabled`` is
always False. No live carrier, telecom, satellite, server, location tracing,
PHI, or credentials. Blank or unknown values fail closed — never guessed.
Standard library only.
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import re
import sys
from typing import Any

__all__ = [
    "ConverterError",
    "DIALECT",
    "SEPHIROTH",
    "GITHUB_SERVICES",
    "detect_type",
    "translate_dialect",
    "digital_root",
    "bit_for",
    "digit_bcode",
    "word_bcodes",
    "parse_bcode",
    "cartesian_to_spherical",
    "spherical_to_cartesian",
    "latlon_frame",
    "crc16_ccitt",
    "signal_frame",
    "verify_frame",
    "generate_model",
    "main",
]

EXTERNAL_ACTIONS_ENABLED = False
DATA_STATE = "SIMULATED"


class ConverterError(ValueError):
    """Raised when input is blank, malformed, or unknown (fail closed)."""


# ---------------------------------------------------------------------------
# Dialect dictionary: Capsulecraft -> architectural developer dialect.
# Reverse translation is derived; first capsule term wins on collisions.
# ---------------------------------------------------------------------------
DIALECT: dict[str, str] = {
    "temple head": "twin root node / projection host",
    "temple / head": "twin root node / projection host",
    "principal state": "source-of-truth physical twin / authoritative state",
    "principal state (+)": "source-of-truth physical twin / authoritative state",
    "representative agent": "shadow twin / mirrored replica (read-model)",
    "representative agent (-)": "shadow twin / mirrored replica (read-model)",
    "person-as-node": "edge identity / actor node",
    "node-as-antenna": "edge gateway / sensor hub endpoint",
    "bind point": "binding / attachment transform",
    "bind bind": "secondary binding / chained constraint (label verbatim, unconfirmed)",
    "projecting plane": "render plane / spatial anchor plane",
    "radius sweep": "geofence radius query / spatial filter",
    "origin lock": "coordinate-frame registration / anchor lock",
    "origin": "anchor point for embedding / local frame origin",
    "zenith-axis": "up axis (+Z) / zenith reference axis",
    "zenith axis": "up axis (+Z) / zenith reference axis",
    "cross axis": "perpendicular reference axis / gimbal cross-axis",
    "union of opposites": "anti-phase (+/-) bidirectional sync pair",
    "inverted polarity": "anti-phase replica polarity",
    "compartment injunction": "compartment isolation policy / deny-by-default boundary",
    "consent gate": "consent check at ingest / fail-closed permission gate",
    "witness": "observer / event-sourced audit replica",
    "witness model": "observer / event-sourced audit replica",
    "medium": "transport / message bus / exchange medium",
    "original universe bubble": "isolated simulation namespace / sandbox world",
    "encapsulated-contained universe": "spherical containment volume / isolated namespace",
    "source": "event source / telemetry producer",
    "agent module": "agent runtime / twin behaviour model",
    "agent model": "agent runtime / twin behaviour model",
    "sub assets": "child components / sub-models / nested twins",
    "sub agent modules": "child components / sub-models / nested twins",
    "imprinting": "provisioning profile / enrolment template",
    "identity core": "identity record / twin id + claims (model label only)",
    "behavioral model": "behaviour policy / state machine + rules",
    "behavioural model": "behaviour policy / state machine + rules",
    "backbone": "signed-digit addressing backbone / continuity bus",
    "backbone circuitry generator": "signed-digit tower generator / continuity module",
    "tower": "vertical digit column across stack levels",
    "tunnel": "vertical continuity channel through a digit tower",
    "stack m": "unbounded stack-level addressing (finite render window)",
    "infinite stacks": "unbounded addressing with virtualised render window",
    "b-code": "backbone cell address (sign/digit/bit/stack/tunnel-parity)",
    "bcode": "backbone cell address (sign/digit/bit/stack/tunnel-parity)",
    "continuous transmission": "stream generator walking row bus, tunnel, and fold",
    "supplemental binary": "supplemental bit: 0 negative/zero side, 1 positive, 0/1 at zero",
    "zero-adaptive": "shared zero node carrying bit 0/1 (fold crossing)",
    "fold": "sign-crossing reconciliation through zero (-d -> 0 -> +d)",
    "trade-craft": "secrets management + compartmentalised access control + audit",
    "trade craft": "secrets management + compartmentalised access control + audit",
    "alife": "agent-based model / sense-plan-act control loop",
    "state-craft": "command authority + policy engine + hash-chained audit ledger",
    "state craft": "command authority + policy engine + hash-chained audit ledger",
    "art of the state": "command continuity under a single recognised master (in-tab)",
    "exchange server cloud": "message broker / IoT hub / event hub pattern",
    "exchange server": "message broker / ingest gateway",
    "neural complex network": "graph embedding layer anchored at origin",
    "ncn": "graph embedding layer anchored at origin",
    "pentasensory": "five-channel sensor fusion input",
    "evoked potential": "stimulus-response derived feature (synthetic only)",
    "subzero": "shadow deployment / dark replica environment",
    "shadow realm": "shadow deployment / dark replica environment",
    "continuity is empowered": "state continuity / session persistence guarantee",
    "master": "single recognised command authority (in-tab only)",
    "foreknowledge ledger": "in-tab threat/impact/encroachment register",
    "sealed record": "hash-chained append-only audit record",
    "kabala": "Tree of Life model mapped to backbone digit towers",
    "kabbalah": "Tree of Life model mapped to backbone digit towers",
    "sacred geometry": "parametric geometry figures bound to digit towers",
    "global grid": "typed latitude/longitude re-anchoring to a local tangent-plane frame",
    "signal frame": "simulated packet frame (header/payload/CRC16, no live carrier)",
    "format converter": "adaptive type converter / schema translator",
    "adaptive type model": "runtime-detected type with generated schema bindings",
    "auto-generator": "model generator emitting all format bindings from one concept",
    "dialect conversion": "symbolic-to-developer terminology translation",
}

SEPHIROTH: list[dict[str, Any]] = [
    {"index": 1, "name": "Kether", "meaning": "ingress root / crown"},
    {"index": 2, "name": "Chokmah", "meaning": "dynamic flow / wisdom"},
    {"index": 3, "name": "Binah", "meaning": "compartment / understanding"},
    {"index": 4, "name": "Chesed", "meaning": "amplification / mercy"},
    {"index": 5, "name": "Geburah", "meaning": "threat isolation / severity"},
    {"index": 6, "name": "Tiphereth", "meaning": "equilibrium core / beauty"},
    {"index": 7, "name": "Netzach", "meaning": "autonomous loop / victory"},
    {"index": 8, "name": "Hod", "meaning": "encoding / splendour"},
    {"index": 9, "name": "Yesod", "meaning": "foundation"},
    {"index": 10, "name": "Malkuth", "meaning": "manifestation / kingdom"},
]
_SEPHIRAH_BY_NAME = {s["name"].lower(): s for s in SEPHIROTH}
_SEPHIRAH_BY_NAME["malkut"] = _SEPHIRAH_BY_NAME["malkuth"]

GITHUB_SERVICES: dict[str, str] = {
    "actions": "CI/CD workflow automation (simulated RF tailor runs read-only)",
    "github actions": "CI/CD workflow automation (simulated RF tailor runs read-only)",
    "pages": "static site hosting from branch or Actions",
    "github pages": "static site hosting from branch or Actions",
    "discussions": "community Q&A / sponsor and collaboration threads",
    "issues": "issue tracker with templates and labels",
    "pull requests": "code review and merge workflow",
    "releases": "tagged release packages with assets",
    "packages": "package registry (GHCR); publishing is per-repo opt-in",
    "projects": "project boards / planning tables",
    "wiki": "repository documentation wiki",
    "sponsors": "sponsor funding profile and tiers (owner-supplied values)",
    "funding": ".github/FUNDING.yml sponsor handle declaration",
    "codespaces": "cloud dev environments via devcontainer",
    "dependabot": "dependency update automation",
    "codeql": "code scanning / static analysis queries",
    "secret scanning": "credential leak detection (owner setting)",
    "branch protection": "merge rules for protected branches (opt-in)",
    "webhooks": "event delivery to an external URL (opt-in, owner-supplied)",
    "copilot": "AI pair-programming / review assistance (plan-dependent)",
    "marketplace": "third-party GitHub Apps (owner-approved only)",
}

_BCODE_RE = re.compile(
    r"^B(?P<sign>[-+0])(?P<digit>[0-9])·(?P<bit>01|0|1)·m(?P<m>\d+)·T(?P<t>[01])$"
)
_LETTER_BCODE_RE = re.compile(r"^B·(?P<letter>[A-Z])(?P<digit>[1-9])·(?P<bit>[01])·m(?P<m>\d+)$")


def _norm(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def digital_root(n: int) -> int:
    if n <= 0:
        raise ConverterError("digital root requires a positive integer")
    return ((n - 1) % 9) + 1


def bit_for(d: int) -> str:
    if not -9 <= d <= 9:
        raise ConverterError(f"signed digit out of range -9..+9: {d}")
    return "0" if d < 0 else "1" if d > 0 else "01"


def digit_bcode(d: int, m: int = 0) -> str:
    if m < 0:
        raise ConverterError("stack level m must be >= 0")
    sign = "-" if d < 0 else "+" if d > 0 else "0"
    return f"B{sign}{abs(d)}·{bit_for(d)}·m{m}·T{m % 2}"


def letter_bcode(letter: str, m: int = 0) -> str:
    ch = letter.upper()
    if len(ch) != 1 or not ("A" <= ch <= "Z"):
        raise ConverterError(f"not a letter A-Z: {letter!r}")
    return f"B·{ch}{digital_root(ord(ch) - 64)}·1·m{m}"


def word_bcodes(word: str, m0: int = 0) -> list[str]:
    letters = [c for c in word.upper() if "A" <= c <= "Z"]
    if not letters:
        raise ConverterError("word contains no letters A-Z")
    return [letter_bcode(c, m0 + i) for i, c in enumerate(letters)]


def parse_bcode(code: str) -> dict[str, Any]:
    text = code.strip()
    match = _BCODE_RE.match(text)
    if match:
        sign, digit = match.group("sign"), int(match.group("digit"))
        value = -digit if sign == "-" else digit
        if sign == "0" and digit != 0:
            raise ConverterError(f"invalid B-code zero sign with digit {digit}")
        if match.group("bit") != bit_for(value):
            raise ConverterError(f"B-code bit does not match digit: {code}")
        m = int(match.group("m"))
        if int(match.group("t")) != m % 2:
            raise ConverterError(f"B-code tunnel parity does not match m: {code}")
        return {"kind": "digit", "value": value, "bit": match.group("bit"),
                "stack_m": m, "tunnel_parity": int(match.group("t"))}
    match = _LETTER_BCODE_RE.match(text)
    if match:
        letter = match.group("letter")
        if int(match.group("digit")) != digital_root(ord(letter) - 64):
            raise ConverterError(f"letter B-code digit is not the digital root: {code}")
        return {"kind": "letter", "letter": letter,
                "value": ord(letter) - 64, "digit": int(match.group("digit")),
                "bit": match.group("bit"), "stack_m": int(match.group("m"))}
    raise ConverterError(f"malformed B-code: {code!r}")


# ---------------------------------------------------------------------------
# Coordinate frames. Z is the zenith-axis. Angles in degrees.
# ---------------------------------------------------------------------------
def cartesian_to_spherical(x: float, y: float, z: float) -> dict[str, float]:
    r = math.hypot(x, y, z)
    theta = math.degrees(math.acos(z / r)) if r else 0.0
    phi = math.degrees(math.atan2(y, x))
    return {"r": r, "theta_deg": theta, "phi_deg": phi}


def spherical_to_cartesian(r: float, theta_deg: float, phi_deg: float) -> dict[str, float]:
    if r < 0:
        raise ConverterError("spherical radius r must be >= 0")
    theta, phi = math.radians(theta_deg), math.radians(phi_deg)
    return {
        "x": r * math.sin(theta) * math.cos(phi),
        "y": r * math.sin(theta) * math.sin(phi),
        "z": r * math.cos(theta),
    }


def latlon_frame(lat_deg: float, lon_deg: float, zenith_m: float = 0.0) -> dict[str, Any]:
    """Typed-coordinate re-anchoring only; no live location is read."""
    if not -90.0 <= lat_deg <= 90.0:
        raise ConverterError(f"latitude out of range -90..90: {lat_deg}")
    if not -180.0 <= lon_deg <= 180.0:
        raise ConverterError(f"longitude out of range -180..180: {lon_deg}")
    lat, lon = math.radians(lat_deg), math.radians(lon_deg)
    # Unit-sphere position and local ENU axes; zenith is +Z in the local frame.
    unit = {
        "x": math.cos(lat) * math.cos(lon),
        "y": math.cos(lat) * math.sin(lon),
        "z": math.sin(lat),
    }
    return {
        "lat_deg": lat_deg,
        "lon_deg": lon_deg,
        "unit_sphere": unit,
        "local_frame": {"east": "+X", "north": "+Y", "zenith": "+Z"},
        "zenith_m": zenith_m,
        "source": "typed coordinates only; no live location",
    }


# ---------------------------------------------------------------------------
# Simulated signal frame: header + payload + CRC-16/CCITT-FALSE.
# ---------------------------------------------------------------------------
def crc16_ccitt(data: bytes, init: int = 0xFFFF) -> int:
    crc = init
    for byte in data:
        crc ^= byte << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc


_FRAME_MAGIC = b"D3M1"


def signal_frame(payload: str | bytes) -> dict[str, Any]:
    body = payload.encode("utf-8") if isinstance(payload, str) else bytes(payload)
    if len(body) > 0xFFFF:
        raise ConverterError("payload too large for simulated frame")
    header = _FRAME_MAGIC + bytes([1]) + len(body).to_bytes(2, "big")
    crc = crc16_ccitt(header + body)
    frame = header + body + crc.to_bytes(2, "big")
    return {
        "data_state": DATA_STATE,
        "carrier": "SIMULATED",
        "connection_verified": False,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
        "header_hex": header.hex(),
        "payload_utf8": body.decode("utf-8", errors="replace"),
        "payload_hex": body.hex(),
        "crc16": f"{crc:04x}",
        "frame_hex": frame.hex(),
    }


def verify_frame(frame_hex: str) -> bool:
    try:
        frame = bytes.fromhex(frame_hex.strip())
    except ValueError:
        return False
    if len(frame) < 9 or frame[:4] != _FRAME_MAGIC:
        return False
    length = int.from_bytes(frame[5:7], "big")
    if len(frame) != 7 + length + 2:
        return False
    expected = int.from_bytes(frame[-2:], "big")
    return crc16_ccitt(frame[:-2]) == expected


# ---------------------------------------------------------------------------
# Dialect translation (both ways).
# ---------------------------------------------------------------------------
def translate_dialect(text: str, direction: str = "to_developer") -> dict[str, Any]:
    if text is None or not str(text).strip():
        raise ConverterError("blank input: nothing to translate (fail closed)")
    key = _norm(str(text))
    if direction == "to_developer":
        if key in DIALECT:
            return {"input": text, "capsulecraft": key, "developer": DIALECT[key],
                    "matched": True}
        if key in GITHUB_SERVICES:
            return {"input": text, "capsulecraft": key,
                    "developer": GITHUB_SERVICES[key], "matched": True,
                    "domain": "github_service"}
        if key in _SEPHIRAH_BY_NAME:
            s = _SEPHIRAH_BY_NAME[key]
            return {"input": text, "capsulecraft": key,
                    "developer": f"sephirah {s['index']} ({s['meaning']}) on digit tower "
                                 f"{digital_root(s['index'])}",
                    "matched": True, "domain": "kabala"}
        # Phrase containing a known term: translate the longest contained term.
        contained = [k for k in DIALECT if k in key]
        if contained:
            term = max(contained, key=len)
            return {"input": text, "capsulecraft": term, "developer": DIALECT[term],
                    "matched": True, "partial_phrase_match": True}
        return {"input": text, "capsulecraft": key, "developer": None,
                "matched": False,
                "note": "no dialect mapping; value left unresolved, never guessed"}
    if direction == "to_capsulecraft":
        for capsule, developer in DIALECT.items():
            if _norm(developer) == key or key in _norm(developer):
                return {"input": text, "developer": developer,
                        "capsulecraft": capsule, "matched": True}
        return {"input": text, "developer": key, "capsulecraft": None,
                "matched": False,
                "note": "no dialect mapping; value left unresolved, never guessed"}
    raise ConverterError(f"unknown direction: {direction!r}")


# ---------------------------------------------------------------------------
# Adaptive type detection.
# ---------------------------------------------------------------------------
def _parse_numbers(text: str) -> list[float] | None:
    cleaned = text.strip().strip("()[]")
    parts = [p.strip() for p in re.split(r"[,\s]+", cleaned) if p.strip()]
    try:
        return [float(p) for p in parts]
    except ValueError:
        return None


def detect_type(value: Any) -> str:
    """Return the adaptive type name, or raise ConverterError (fail closed)."""
    if value is None:
        raise ConverterError("blank input: None (fail closed)")
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (dict, list)):
        return "json"
    if isinstance(value, int):
        return "signed_digit" if -9 <= value <= 9 else "integer"
    if isinstance(value, float):
        return "number"
    text = str(value).strip()
    if not text:
        raise ConverterError("blank input: empty string (fail closed)")
    low = _norm(text)
    if low in _SEPHIRAH_BY_NAME:
        return "sephirah"
    if low in GITHUB_SERVICES:
        return "github_service"
    if _BCODE_RE.match(text) or _LETTER_BCODE_RE.match(text):
        parse_bcode(text)  # validates; raises on inconsistent codes
        return "bcode"
    if text.startswith("B") and "·" in text:
        raise ConverterError(f"malformed B-code: {text!r}")
    if text[0] in "{[":
        try:
            json.loads(text)
        except json.JSONDecodeError as exc:
            raise ConverterError(f"malformed JSON: {exc.msg}") from exc
        return "json"
    if re.fullmatch(r"[+-]?[0-9]", text):
        return "signed_digit"
    if re.fullmatch(r"0[bB][01]+", text) or re.fullmatch(r"[01]{4,}", text):
        return "binary"
    if re.fullmatch(r"0[xX][0-9a-fA-F]+", text) or (
        re.fullmatch(r"[0-9a-fA-F]{4,}", text)
        and re.search(r"[a-fA-F]", text)
        and len(text) % 2 == 0
    ):
        return "hex"
    if re.fullmatch(r"(U\+[0-9a-fA-F]{4,6}[\s,]*)+", text):
        return "unicode_codepoints"
    labelled = dict(re.findall(r"([a-z]+)\s*=\s*(-?\d+(?:\.\d+)?)", low))
    if {"r", "theta", "phi"} <= set(labelled):
        return "spherical"
    if {"lat", "lon"} <= set(labelled) or {"latitude", "longitude"} <= set(labelled):
        return "latlon"
    if {"x", "y", "z"} <= set(labelled):
        return "cartesian"
    numbers = _parse_numbers(text)
    if numbers is not None and len(numbers) == 3 and ("," in text or text.startswith("(")):
        return "cartesian"
    if numbers is not None and len(numbers) == 2 and "," in text:
        lat, lon = numbers
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            return "latlon"
        raise ConverterError(f"coordinate pair out of lat/lon range: {text!r}")
    if re.fullmatch(r"[A-Za-z]", text):
        return "letter"
    if re.fullmatch(r"[A-Za-z][A-Za-z' /()+-]*", text):
        if low in DIALECT or any(term in low for term in DIALECT):
            return "symbolic_phrase"
        return "word" if " " not in text else "symbolic_phrase"
    raise ConverterError(f"unknown input type, failing closed: {text!r}")


def _encodings(text: str) -> dict[str, Any]:
    raw = text.encode("utf-8")
    return {
        "utf8_hex": raw.hex(),
        "binary": " ".join(f"{b:08b}" for b in raw),
        "base64": base64.b64encode(raw).decode("ascii"),
        "unicode_codepoints": [f"U+{ord(c):04X}" for c in text],
    }


def _class_name(concept: str) -> str:
    parts = re.findall(r"[A-Za-z0-9]+", concept)
    name = "".join(p[:1].upper() + p[1:] for p in parts) or "Concept"
    return name if name[0].isalpha() else "Model" + name


def generate_model(concept: Any) -> dict[str, Any]:
    """Auto-generate every format binding for one concept/input."""
    kind = detect_type(concept)
    text = concept if isinstance(concept, str) else json.dumps(concept, ensure_ascii=False)
    text = text.strip()
    if kind in {"symbolic_phrase", "word", "letter", "sephirah", "github_service"}:
        dialect = translate_dialect(text, "to_developer")
        if not dialect["matched"]:
            reverse = translate_dialect(text, "to_capsulecraft")
            if reverse["matched"]:
                dialect = {**reverse, "direction": "developer_to_capsulecraft"}
    else:
        dialect = {"input": text, "matched": False,
                   "note": "non-symbolic input; dialect translation not applicable"}

    detail: dict[str, Any] = {}
    bcodes: list[str] = []
    if kind == "signed_digit":
        value = int(text)
        detail = {"value": value, "bit": bit_for(value),
                  "fold_pair": -value, "row": "-9..0" if value <= 0 else "0..+9"}
        bcodes = [digit_bcode(value)]
    elif kind in ("letter", "word", "symbolic_phrase"):
        bcodes = word_bcodes(text)
        detail = {"letters": [c for c in text.upper() if "A" <= c <= "Z"],
                  "digital_roots": [digital_root(ord(c) - 64)
                                     for c in text.upper() if "A" <= c <= "Z"]}
    elif kind == "bcode":
        detail = parse_bcode(text)
        bcodes = [text]
    elif kind == "sephirah":
        s = _SEPHIRAH_BY_NAME[_norm(text)]
        detail = {**s, "backbone_digit": digital_root(s["index"])}
        bcodes = [digit_bcode(digital_root(s["index"]))]
    elif kind == "github_service":
        detail = {"service": _norm(text), "developer": GITHUB_SERVICES[_norm(text)]}
        bcodes = word_bcodes(text)
    elif kind == "cartesian":
        labelled = dict(re.findall(r"([a-z]+)\s*=\s*(-?\d+(?:\.\d+)?)", _norm(text)))
        nums = ([float(labelled[k]) for k in ("x", "y", "z")]
                if {"x", "y", "z"} <= set(labelled) else _parse_numbers(text))
        detail = {"cartesian": {"x": nums[0], "y": nums[1], "z": nums[2]},
                  "spherical": cartesian_to_spherical(*nums),
                  "zenith_axis": "+Z"}
    elif kind == "spherical":
        labelled = dict(re.findall(r"([a-z]+)\s*=\s*(-?\d+(?:\.\d+)?)", _norm(text)))
        r, theta, phi = (float(labelled[k]) for k in ("r", "theta", "phi"))
        detail = {"spherical": {"r": r, "theta_deg": theta, "phi_deg": phi},
                  "cartesian": spherical_to_cartesian(r, theta, phi),
                  "zenith_axis": "+Z"}
    elif kind == "latlon":
        labelled = dict(re.findall(r"([a-z]+)\s*=\s*(-?\d+(?:\.\d+)?)", _norm(text)))
        if labelled:
            lat = float(labelled.get("lat", labelled.get("latitude")))
            lon = float(labelled.get("lon", labelled.get("longitude")))
        else:
            lat, lon = _parse_numbers(text)
        detail = latlon_frame(lat, lon)
    elif kind == "binary":
        bits = text[2:] if text.lower().startswith("0b") else text
        detail = {"bits": bits, "value": int(bits, 2)}
    elif kind == "hex":
        cleaned = text[2:] if text.lower().startswith("0x") else text
        detail = {"hex": cleaned.lower(), "value": int(cleaned, 16)}
        try:
            detail["utf8"] = bytes.fromhex(cleaned).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            detail["utf8"] = None
    elif kind == "unicode_codepoints":
        points = re.findall(r"U\+([0-9a-fA-F]{4,6})", text)
        detail = {"codepoints": [f"U+{p.upper()}" for p in points],
                  "text": "".join(chr(int(p, 16)) for p in points)}
    elif kind == "json":
        detail = {"parsed": concept if isinstance(concept, (dict, list))
                  else json.loads(text)}
    else:
        detail = {"value": concept}

    name = _class_name(text if kind not in ("json",) else "concept")
    slug = re.sub(r"[^a-z0-9]+", "-", _norm(text)).strip("-") or "concept"
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": name,
        "type": "object",
        "properties": {
            "concept": {"type": "string", "const": text},
            "adaptive_type": {"type": "string", "const": kind},
            "data_state": {"type": "string", "const": DATA_STATE},
            "external_actions_enabled": {"type": "boolean", "const": False},
            "developer_dialect": {"type": ["string", "null"]},
            "bcodes": {"type": "array", "items": {"type": "string"}},
            "detail": {"type": "object"},
        },
        "required": ["concept", "adaptive_type", "data_state",
                     "external_actions_enabled"],
        "additionalProperties": True,
    }
    typescript = (
        f"export interface {name} {{\n"
        f"  concept: {json.dumps(text)};\n"
        f"  adaptiveType: {json.dumps(kind)};\n"
        f"  dataState: \"SIMULATED\";\n"
        f"  externalActionsEnabled: false;\n"
        f"  developerDialect: string | null;\n"
        f"  bcodes: string[];\n"
        f"  detail: Record<string, unknown>;\n"
        f"}}\n"
    )
    python_src = (
        "from dataclasses import dataclass, field\n\n\n"
        "@dataclass\n"
        f"class {name}:\n"
        f"    concept: str = {text!r}\n"
        f"    adaptive_type: str = {kind!r}\n"
        "    data_state: str = \"SIMULATED\"\n"
        "    external_actions_enabled: bool = False\n"
        "    developer_dialect: str | None = None\n"
        "    bcodes: list[str] = field(default_factory=list)\n"
        "    detail: dict = field(default_factory=dict)\n"
    )
    dtdl = {
        "@id": f"dtmi:capsulecraft:{slug};1",
        "@type": "Interface",
        "displayName": name,
        "contents": [
            {"@type": "Property", "name": "concept", "schema": "string"},
            {"@type": "Property", "name": "adaptiveType", "schema": "string"},
            {"@type": "Property", "name": "dataState", "schema": "string"},
            {"@type": "Property", "name": "externalActionsEnabled",
             "schema": "boolean"},
            {"@type": "Telemetry", "name": "signalFrame", "schema": "string"},
        ],
    }
    return {
        "concept": text,
        "adaptive_type": kind,
        "data_state": DATA_STATE,
        "external_actions_enabled": EXTERNAL_ACTIONS_ENABLED,
        "dialect": dialect,
        "detail": detail,
        "bcodes": bcodes,
        "encodings": _encodings(text),
        "json_schema": schema,
        "typescript": typescript,
        "python_dataclass": python_src,
        "dtdl": dtdl,
        "signal_frame": signal_frame(text),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Essential Signal & Format Converter (SIMULATED, "
                    "external_actions_enabled=false)")
    parser.add_argument("concept", nargs="+", help="concept or value to convert")
    parser.add_argument("--format", default="all",
                        choices=["all", "json", "ts", "python", "dtdl",
                                 "bcode", "frame", "dialect"])
    args = parser.parse_args(argv)
    try:
        model = generate_model(" ".join(args.concept))
    except ConverterError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.format == "all":
        print(json.dumps(model, indent=2, ensure_ascii=False))
    elif args.format == "json":
        print(json.dumps(model["json_schema"], indent=2, ensure_ascii=False))
    elif args.format == "ts":
        print(model["typescript"], end="")
    elif args.format == "python":
        print(model["python_dataclass"], end="")
    elif args.format == "dtdl":
        print(json.dumps(model["dtdl"], indent=2, ensure_ascii=False))
    elif args.format == "bcode":
        print("\n".join(model["bcodes"]) or "no B-code for this type")
    elif args.format == "frame":
        print(json.dumps(model["signal_frame"], indent=2, ensure_ascii=False))
    elif args.format == "dialect":
        print(json.dumps(model["dialect"], indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
