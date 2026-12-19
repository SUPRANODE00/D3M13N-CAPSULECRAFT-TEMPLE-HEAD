#!/usr/bin/env python3
"""Tests for converter/signal_format_converter.py (stdlib unittest)."""
import json
import math
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "converter"))

import signal_format_converter as conv  # noqa: E402


class DetectionTests(unittest.TestCase):
    def test_detects_each_adaptive_type(self):
        cases = {
            "Temple Head": "symbolic_phrase",
            "-9": "signed_digit",
            "0": "signed_digit",
            "Z": "letter",
            "CONTINUITY": "word",
            "B-9·0·m3·T1": "bcode",
            "B·Z8·1·m2": "bcode",
            '{"a": 1}': "json",
            "0b1010": "binary",
            "10101010": "binary",
            "0xdead": "hex",
            "U+0041 U+00C9": "unicode_codepoints",
            "(0, 0, 1.778)": "cartesian",
            "x=1 y=2 z=3": "cartesian",
            "r=2 theta=90 phi=45": "spherical",
            "lat=0 lon=0": "latlon",
            "Kether": "sephirah",
            "Malkuth": "sephirah",
            "GitHub Actions": "github_service",
            "Pages": "github_service",
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(conv.detect_type(value), expected)

    def test_blank_and_unknown_fail_closed(self):
        for bad in ("", "   ", None, "!!!", "B-9·1·m3·T1", "B+9·1·m3·T0",
                    "{not json", "lat=999 lon=0"):
            with self.subTest(bad=bad):
                with self.assertRaises(conv.ConverterError):
                    conv.generate_model(bad)


class DialectTests(unittest.TestCase):
    def test_capsulecraft_to_developer(self):
        out = conv.translate_dialect("Temple Head")
        self.assertTrue(out["matched"])
        self.assertIn("twin root node", out["developer"])

    def test_developer_to_capsulecraft(self):
        out = conv.translate_dialect(
            "twin root node / projection host", "to_capsulecraft")
        self.assertTrue(out["matched"])
        self.assertIn(out["capsulecraft"], ("temple head", "temple / head"))

    def test_required_terms_present(self):
        for term in ("principal state", "representative agent", "bind point",
                     "projecting plane", "radius sweep", "origin lock",
                     "zenith-axis", "union of opposites",
                     "compartment injunction", "consent gate", "witness",
                     "medium", "original universe bubble", "backbone",
                     "tower", "tunnel", "stack m", "trade-craft", "alife",
                     "state-craft"):
            with self.subTest(term=term):
                self.assertIn(term, conv.DIALECT)

    def test_unknown_term_unresolved_not_guessed(self):
        out = conv.translate_dialect("qqzzx")
        self.assertFalse(out["matched"])
        self.assertIsNone(out["developer"])


class BackboneTests(unittest.TestCase):
    def test_digit_bcodes_and_bits(self):
        self.assertEqual(conv.digit_bcode(-9, 3), "B-9·0·m3·T1")
        self.assertEqual(conv.digit_bcode(0), "B00·01·m0·T0")
        self.assertEqual(conv.digit_bcode(9, 2), "B+9·1·m2·T0")
        with self.assertRaises(conv.ConverterError):
            conv.digit_bcode(10)

    def test_word_bcodes_digital_roots(self):
        self.assertEqual(conv.word_bcodes("AZ"), ["B·A1·1·m0", "B·Z8·1·m1"])

    def test_parse_bcode_roundtrip(self):
        parsed = conv.parse_bcode("B-9·0·m3·T1")
        self.assertEqual(parsed["value"], -9)
        self.assertEqual(parsed["stack_m"], 3)


class CoordinateTests(unittest.TestCase):
    def test_cartesian_spherical_roundtrip(self):
        sph = conv.cartesian_to_spherical(1.0, 2.0, 3.0)
        back = conv.spherical_to_cartesian(
            sph["r"], sph["theta_deg"], sph["phi_deg"])
        for key, expected in (("x", 1.0), ("y", 2.0), ("z", 3.0)):
            self.assertTrue(math.isclose(back[key], expected, abs_tol=1e-9))

    def test_zenith_theta_zero(self):
        self.assertAlmostEqual(
            conv.cartesian_to_spherical(0, 0, 1.778)["theta_deg"], 0.0)

    def test_latlon_frame_and_range(self):
        frame = conv.latlon_frame(0, 0, zenith_m=1.778)
        self.assertEqual(frame["local_frame"]["zenith"], "+Z")
        with self.assertRaises(conv.ConverterError):
            conv.latlon_frame(999, 0)


class FrameTests(unittest.TestCase):
    def test_frame_crc_verifies(self):
        frame = conv.signal_frame("Temple Head")
        self.assertEqual(frame["carrier"], "SIMULATED")
        self.assertFalse(frame["connection_verified"])
        self.assertFalse(frame["external_actions_enabled"])
        self.assertTrue(conv.verify_frame(frame["frame_hex"]))

    def test_frame_tamper_fails(self):
        frame = conv.signal_frame("Temple Head")
        raw = bytearray(bytes.fromhex(frame["frame_hex"]))
        raw[8] ^= 0xFF
        self.assertFalse(conv.verify_frame(raw.hex()))


class GenerateModelTests(unittest.TestCase):
    def test_all_formats_contain_concept(self):
        model = conv.generate_model("Temple Head")
        self.assertEqual(model["adaptive_type"], "symbolic_phrase")
        self.assertFalse(model["external_actions_enabled"])
        self.assertIn("TempleHead", model["typescript"])
        self.assertIn("class TempleHead", model["python_dataclass"])
        self.assertIn("temple-head", model["dtdl"]["@id"])
        self.assertEqual(model["json_schema"]["title"], "TempleHead")
        self.assertTrue(model["bcodes"])
        self.assertTrue(conv.verify_frame(model["signal_frame"]["frame_hex"]))
        json.dumps(model)  # fully JSON-serialisable

    def test_generated_python_compiles(self):
        model = conv.generate_model("Radius Sweep")
        compile(model["python_dataclass"], "<generated>", "exec")

    def test_sephirah_and_github_service_models(self):
        self.assertEqual(conv.generate_model("Kether")["detail"]["index"], 1)
        svc = conv.generate_model("GitHub Actions")
        self.assertEqual(svc["adaptive_type"], "github_service")
        self.assertIn("CI/CD", svc["detail"]["developer"])

    def test_encodings(self):
        enc = conv.generate_model("AZ")["encodings"]
        self.assertEqual(enc["utf8_hex"], "415a")
        self.assertEqual(enc["unicode_codepoints"], ["U+0041", "U+005A"])


class CliTests(unittest.TestCase):
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(ROOT / "converter" / "signal_format_converter.py"),
             *args], capture_output=True, text=True)

    def test_cli_formats(self):
        for fmt in ("json", "ts", "python", "dtdl", "bcode", "frame", "dialect"):
            with self.subTest(fmt=fmt):
                proc = self.run_cli("Temple Head", "--format", fmt)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertTrue(proc.stdout.strip())

    def test_cli_invalid_fails_closed(self):
        proc = self.run_cli("!!!")
        self.assertEqual(proc.returncode, 2)
        self.assertIn("error:", proc.stderr)


if __name__ == "__main__":
    unittest.main()
