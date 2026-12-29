"""Accounting tests only. No native library, keys or benchmark runs are required."""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from pathlib import Path
from unittest.mock import MagicMock, patch

from crypto_agility import backend, load_profile, run_profile
from crypto_agility.run import main

ROOT = Path(__file__).resolve().parents[1]
MLKEM = ROOT / "profiles/real_mlkem.yaml"
SUCCESS = {
    "status": "success",
    "mechanism": "ML-KEM-768",
    "shared_secret_length": 32,
    "iterations": 1,
}


class SingleKEMAccounting(unittest.TestCase):
    def setUp(self):
        self.profile = load_profile(MLKEM)

    def test_all_four_profiles_count_real_calls_to_the_stub(self):
        profiles = ("mlkem", "mceliece", "frodokem_976_shake", "hqc_256")
        for stem in profiles:
            profile = load_profile(ROOT / f"profiles/real_{stem}.yaml")
            for n in (1, 3, 50):
                with self.subTest(stem=stem, iterations=n):
                    params = replace(profile.key_exchange, iterations=n)
                    result = {**SUCCESS, "mechanism": params.algorithm}
                    with patch.object(backend, "run_kem_exchange", return_value=result) as exchange:
                        report = run_profile(replace(profile, key_exchange=params))
                    self.assertEqual(exchange.call_count, n)
                    for call in exchange.call_args_list:
                        self.assertEqual(call.args[0]["iterations"], 1)
                        self.assertEqual(call.args[0]["algorithm"], params.algorithm)
                    self.assertEqual(report["success_count"], n)
                    self.assertEqual(report["attempted_count"], n)
                    self.assertEqual(report["unattempted_count"], 0)
                    self.assertEqual(report["failure_count"], 0)
                    self.assertFalse(report["deterministic"])

    def test_one_failure_among_fifty_is_visible_and_cli_fails(self):
        # Exercise the adapter as well as the runner, with a fake provider module.
        fake = MagicMock()
        kem = fake.KeyEncapsulation.return_value.__enter__.return_value
        kem.details = {"name": "ML-KEM-768"}
        kem.generate_keypair.return_value = b"stub"
        kem.encap_secret.return_value = (b"ct", b"private-test-value")
        kem.decap_secret.side_effect = [b"private-test-value"] * 21 + [b"mismatch"] + [b"private-test-value"] * 28
        out = io.StringIO()
        with patch.dict(sys.modules, {"oqs": fake}), redirect_stdout(out):
            rc = main(["--profile", str(MLKEM)])
        self.assertNotEqual(rc, 0)
        self.assertNotIn("private-test-value", out.getvalue())
        report = json.loads(out.getvalue())
        for operation in (kem.generate_keypair, kem.encap_secret, kem.decap_secret,
                          fake.KeyEncapsulation.return_value.__exit__):
            self.assertEqual(operation.call_count, 50)
        self.assertEqual(report["attempted_count"], 50)
        self.assertEqual(report["success_count"], 49)
        self.assertEqual(report["failure_count"], 1)
        self.assertEqual(report["unattempted_count"], 0)

    def test_provider_import_failure_stops_and_records_unattempted_work(self):
        with patch.object(backend, "run_kem_exchange", side_effect=ImportError("private-test-value")) as exchange:
            report = run_profile(self.profile)
        self.assertEqual(exchange.call_count, 1)
        self.assertEqual(report["success_count"], 0)
        self.assertEqual(report["failure_count"], 1)
        self.assertEqual(report["unattempted_count"], report["iterations"] - 1)
        self.assertIsNone(report["shared_secret_length"])
        self.assertIsNone(report["mechanism"])
        self.assertNotIn("private-test-value", json.dumps(report))

    def test_invalid_provider_response_cannot_count_as_success(self):
        params = replace(self.profile.key_exchange, iterations=3)
        bad = [{**SUCCESS, "status": "failure"}, {**SUCCESS, "iterations": 50}, {}]
        with patch.object(backend, "run_kem_exchange", side_effect=bad):
            report = run_profile(replace(self.profile, key_exchange=params))
        self.assertEqual(report["success_count"], 0)
        self.assertEqual(report["failure_count"], 3)

    def test_backend_rejects_batch_before_import(self):
        with self.assertRaises(ValueError):
            backend.run_liboqs_exchange({"iterations": 50})

    def test_hybrid_still_uses_two_components_per_completed_iteration(self):
        profile = load_profile(ROOT / "profiles/real_hybrid_mlkem_frodo.yaml")
        params = replace(profile.key_exchange, iterations=3)
        result = {**SUCCESS, "shared_secret": bytes(32)}
        with patch.object(backend, "run_kem_exchange", return_value=result) as exchange:
            report = run_profile(replace(profile, key_exchange=params))
        self.assertEqual(exchange.call_count, 6)
        self.assertEqual(report["success_count"], 3)
        self.assertEqual(report["failure_count"], 0)
        self.assertFalse(report["deterministic"])

    def test_refuse_to_replace_existing_report_before_any_exchange(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "existing.json"
            out.write_text("original", encoding="utf-8")
            with patch.object(backend, "run_kem_exchange") as exchange, redirect_stderr(io.StringIO()):
                self.assertNotEqual(main(["--profile", str(MLKEM), "--out", str(out)]), 0)
            exchange.assert_not_called()
            self.assertEqual(out.read_text(encoding="utf-8"), "original")
