"""Small offline regression tests. No network or third-party packages."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


class ExperimentTests(unittest.TestCase):
    def run_case(self, distances="", interval="0.25", expected=0, alter=False):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for name in ("experiment.py", "galileo.csv"):
                shutil.copy(HERE / name, root / name)
            if alter:
                (root / "galileo.csv").write_text("tick,distance_punti\n1,1\n")
            env = dict(os.environ, HOME_DISTANCES=distances, HOME_INTERVAL=interval)
            env.pop("GITHUB_STEP_SUMMARY", None)
            run = subprocess.run([sys.executable, str(root / "experiment.py")],
                                 cwd=root, env=env, capture_output=True, text=True, timeout=10)
            self.assertEqual(run.returncode, expected, run.stderr)
            out = root / "run/evidence"
            summary = (out / "summary.md").read_text()
            receipt = json.loads((out / "receipt.json").read_text())
            for line in (out / "SHA256SUMS").read_text().splitlines():
                digest, name = line.split("  ")
                self.assertEqual(hashlib.sha256((out / name).read_bytes()).hexdigest(), digest)
            if expected:
                self.assertFalse((out / "results.json").exists())
                self.assertIn("No science result", summary)
                self.assertEqual(receipt["stages"]["input"], "fail")
                self.assertEqual(receipt["stages"]["analysis"], "not reached")
                return None, summary
            self.assertEqual(set(receipt["stages"].values()), {"pass"})
            return json.loads((out / "results.json").read_text()), summary

    def test_historical(self):
        result, summary = self.run_case()
        self.assertIn("**Time 1:** recorded 33; steady", summary)
        self.assertIn("Root-mean-square error (RMSE)", summary)
        self.assertNotIn("| Recorded distance |", summary)
        self.assertEqual(result["distance"], [33, 130, 298, 526, 824, 1192, 1620, 2104])
        self.assertAlmostEqual(result["linear"]["rmse"], 269.76169, places=4)
        self.assertAlmostEqual(result["quadratic"]["rmse"], 3.35881, places=4)
        self.assertEqual(result["smaller_in_sample_error"], "time squared")

    def test_steady_speed(self):
        result, summary = self.run_case("1,2,3,4")
        self.assertIn("Participant-supplied data; may be measured or synthetic", result["source"])
        self.assertIn("made-up practice data", summary)
        self.assertEqual(result["smaller_in_sample_error"], "time")
        self.assertAlmostEqual(result["linear"]["rmse"], 0)

    def test_acceleration(self):
        result, _ = self.run_case("1,4,9,16")
        self.assertEqual(result["smaller_in_sample_error"], "time squared")
        self.assertAlmostEqual(result["quadratic"]["rmse"], 0)

    def test_tie(self):
        result, summary = self.run_case("0,0,0,0")
        self.assertEqual(result["smaller_in_sample_error"], "tie")
        self.assertIn("Both ideas fit equally well", summary)
        self.assertNotIn("fits these numbers better", summary)

    def test_invalid_inputs(self):
        for distances, interval in [("oops,2,3,4", ".25"), ("1,2,3", ".25"),
                                    ("1,2,3,nan", ".25"), ("1,2,3,-1", ".25"),
                                    ("1,2,3,4", "0"), ("1,2,3,4", "1e-200"),
                                    ("1,2,3,4", "inf"), ("1,2,3,10001", ".25")]:
            with self.subTest(distances=distances, interval=interval):
                self.run_case(distances, interval, expected=1)

    def test_changed_historical_input(self):
        self.run_case(expected=1, alter=True)


if __name__ == "__main__":
    unittest.main()
