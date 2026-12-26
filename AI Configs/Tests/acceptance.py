"""Local contract and adapter probes. These are not model trials."""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from registry import BASE, inventory, validate
from memory import ingest, recall, route, transaction


def verify_copy(parts, sms=False, requested=False):
    if sms and not requested:
        raise ValueError("unsolicited SMS")
    text = "".join(value for locked, value in parts)
    if any("\u2014" in value for locked, value in parts if not locked):
        raise ValueError("new em dash")
    if sms and (len(text) + 22 > 145 or re.search("[\U0001F300-\U0001FAFF]", text)):
        raise ValueError("Adorama SMS budget or pictograph")
    return text


def material(cases):
    """Each branch supplies decision facts and expected action, apart from prose."""
    seen = {}
    for branches in cases:
        if len(branches) != 2 or branches[0][1] == branches[1][1]:
            raise ValueError("no change in outcome")
        for facts, action in branches:
            key = json.dumps(facts, sort_keys=True)
            if key in seen:
                raise ValueError("duplicate" if seen[key] == action else "conflict")
            seen[key] = action


def downstream(payload):
    if payload["paused"] or not payload["authorized"]:
        return "STOP"
    if not payload["artifact"]:
        return "ASK"
    return json.dumps({"owner": route("artifact", payload["owner"]),
                       "title": payload["artifact"], "source": payload["source"]},
                      ensure_ascii=False, separators=(",", ":"))


class Acceptance(unittest.TestCase):
    def test_registry(self):
        expected = inventory(BASE / "AIO.md")
        names = sorted(expected)
        for bad in (names[1:], names + names[:1], names + ["unknown"]):
            with self.assertRaises(ValueError):
                validate(bad, expected)
        validate(names + ["future"], expected | {"future"})

    def test_materiality(self):
        a = ({"scope": "A", "paused": False}, "use")
        b = ({"scope": "A", "paused": True}, "stop")
        material([(a, b)])
        for cases in ([(a, b), (b, a)], [(a, (b[0], "use"))], [(a, (a[0], "stop"))]):
            with self.assertRaises(ValueError):
                material(cases)

    def test_punctuation(self):
        locked = "Café \u2014 50%"
        for newline in ("\n", "\r\n"):
            parts = [(True, locked), (False, newline + "Book today.")]
            self.assertEqual(verify_copy(parts), locked + newline + "Book today.")
        self.assertEqual(len(verify_copy([(False, "x"*123)], True, True)), 123)
        for value, requested in [("Buy \u2014 now", True), ("x"*124, True),
                                 ("Shop", False), ("Shop \U0001F381", True)]:
            with self.assertRaises(ValueError):
                verify_copy([(False, value)], True, requested)

    def test_method(self):
        # Compare the Amdahl formula against explicit elapsed time for fixed work.
        for serial, parallel, factor, expected in [(30, 70, 2, 1.53846), (100, 0, 8, 1), (0, 100, 4, 4)]:
            share = parallel / (serial + parallel)
            speedup = 1 / (1 - share + share / factor)
            elapsed = serial + parallel / factor
            self.assertAlmostEqual(speedup, (serial + parallel) / elapsed)
            self.assertAlmostEqual(speedup, expected, places=5)

    def test_lock(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "test"
            with transaction(path):
                with self.assertRaises(FileExistsError):
                    with transaction(path):
                        self.fail("concurrent writer")
            self.assertFalse(path.with_suffix(".lock").exists())

    def test_handoff(self):
        db = {}
        for scope, title in [("A", "Café #07"), ("B", "Private")]:
            self.assertTrue(ingest(db, scope, "title", title, 2, "brief", authorized=True))
        for scope, paused, auth, expected in [
            ("A", False, True, '{"owner":"presentation-expert","title":"Café #07","source":"brief"}'),
            ("A", True, True, "STOP"), ("A", False, False, "STOP"),
            ("C", False, True, "ASK")]:
            db["paused"] = paused
            artifact = recall(db, scope, "title", 3) if auth else None
            if paused:
                self.assertIsNone(artifact)
            request = dict(artifact=artifact, source="brief", owner="presentation-expert",
                           paused=paused, authorized=auth)
            output = subprocess.check_output([sys.executable, "-B", __file__, "--worker"],
                                             input=json.dumps(request).encode())
            self.assertEqual(output.decode(), expected)


if __name__ == "__main__":
    if sys.argv[1:] == ["--worker"]:
        sys.stdout.buffer.write(downstream(json.load(sys.stdin)).encode())
    else:
        unittest.main()
