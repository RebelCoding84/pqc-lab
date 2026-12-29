"""CLI and counter checks using test doubles only."""

from __future__ import annotations

import io
import json
import os
import tempfile
import unittest
from contextlib import chdir, redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from capacity import verify_runner
from src.capacity import harness

ROOT = Path(__file__).resolve().parents[1]
VERIFY = ROOT / "profiles/verify_capacity/mldsa_verify_c8.yaml"


def harness_args(output):
    return ["--profile", str(ROOT / "profiles/real_mlkem.yaml"), "--duration", "1",
            "--concurrency", "1", "--warmup", "0", "--out", str(output)]


class ReportSafety(unittest.TestCase):
    def setUp(self):
        directory = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(chdir(directory))
        self.enterContext(redirect_stdout(io.StringIO()))
        self.enterContext(redirect_stderr(io.StringIO()))

    def test_existing_reports_survive_all_writers(self):
        output = Path("original.json")
        output.write_text("original", encoding="utf-8")
        with patch.object(harness, "_run_harness") as run:
            self.assertNotEqual(harness.main(harness_args(output)), 0)
            run.assert_not_called()
        self.assertEqual(output.read_text(encoding="utf-8"), "original")
        target = verify_runner._build_output_path(verify_runner.load_verify_profile(VERIFY))
        target.parent.mkdir(parents=True)
        target.write_text("original", encoding="utf-8")
        with patch.object(verify_runner, "run_verify_benchmark") as run:
            rc = verify_runner.main(["--profile", str(VERIFY), "--output-dir", str(target.parent)])
            self.assertNotEqual(rc, 0)
            run.assert_not_called()
        self.assertEqual(target.read_text(encoding="utf-8"), "original")

    def test_default_verify_profiles_use_new_local_directories(self):
        profiles = list((ROOT / "profiles/verify_capacity").glob("mldsa_verify_c*.yaml"))
        self.assertEqual(len(profiles), 9)
        stub = {"summary": {"worker_errors_sum": 0}}
        with patch.object(verify_runner, "run_verify_benchmark", return_value=stub):
            for profile in profiles + [VERIFY]:
                self.assertEqual(verify_runner.main(["--profile", str(profile)]), 0)
        files = list(Path("reports/local/mldsa_verify").glob("run-*/*.json"))
        self.assertEqual(len({f.parent for f in files}), 10)
        self.assertFalse(Path("reports/capacity").exists())

    def test_internal_error_is_reported_and_exits_nonzero(self):
        with patch.object(harness, "_run_harness", side_effect=RuntimeError("test-only")):
            path = Path("failed.json")
            self.assertNotEqual(harness.main(harness_args(path)), 0)
        report = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(report["errors"][0]["type"], "RuntimeError")

    def test_worker_still_forces_one_iteration_per_call(self):
        template, _ = harness._load_profile_once(ROOT / "profiles/real_mlkem.yaml")
        metrics = harness.Metrics()
        # One loop body and the next deadline check. Advance a fake clock only.
        with patch.object(harness.time, "perf_counter", side_effect=[0, 0, 0.1, 2]), \
             patch.object(harness, "run_profile", return_value={"success_count": 1, "failure_count": 0}) as run:
            harness._worker_loop(1, template, metrics)
        run.assert_called_once()
        self.assertEqual(run.call_args.args[0].key_exchange.iterations, 1)
        self.assertEqual(template["key_exchange"]["iterations"], 50)
        self.assertEqual((metrics.success_count, metrics.failure_count), (1, 0))

    def test_environment_is_never_assumed_to_be_bare_metal(self):
        with patch.dict(os.environ, {"PQC_ENVIRONMENT": "", "PQC_IMAGE": ""}):
            env = harness._build_environment()
            self.assertEqual((env["type"], env["image"]), ("unknown", "unknown"))
