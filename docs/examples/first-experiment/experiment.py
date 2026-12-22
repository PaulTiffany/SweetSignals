"""Compare two simple motion laws using historical or participant-supplied data."""
import csv
import hashlib
import json
import math
import os
import platform
import sys
from pathlib import Path

out = Path("run/evidence")
source = Path(__file__).with_name("galileo.csv")
KNOWN_INPUT_SHA256 = "1d539bcd8162db4432528d3b842e0544a38961efdecd00b1732b2682f5472f32"


def write_json(name, value):
    (out / name).write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def load_input():
    raw = os.environ.get("HOME_DISTANCES", "").strip()
    if raw:
        if len(raw) > 1024:
            raise ValueError("Enter at most 20 distances in cm.")
        try:
            distances = [float(v.strip()) for v in raw.split(",")]
            interval = float(os.environ.get("HOME_INTERVAL", "0.25"))
        except (ValueError, OverflowError):
            raise ValueError("Enter numbers with commas between distances.") from None
        if not 4 <= len(distances) <= 20 or not 0.001 <= interval <= 10:
            raise ValueError("Use 4–20 distances and an interval from 0.001 to 10 seconds.")
        if any(not math.isfinite(v) or not 0 <= v <= 10000 for v in distances):
            raise ValueError("Distances must be numbers from 0 to 10000 cm.")
        return [i * interval for i in range(1, len(distances) + 1)], distances, "Participant-supplied data; may be measured or synthetic; not independently authenticated", "seconds", "centimetres", None
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest != KNOWN_INPUT_SHA256:
        raise ValueError("The historical data file changed. Check its source before running.")
    with source.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    return [int(r["tick"]) for r in rows], [int(r["distance_punti"]) for r in rows], "Historical transcription attributed to Galileo, Ms. Gal. 72, folio 107v", "equal time ticks", "punti", digest


def main():
    out.mkdir(parents=True, exist_ok=True)
    for name in ("results.json", "summary.md", "receipt.json", "SHA256SUMS"):
        (out / name).unlink(missing_ok=True)
    receipt = {
        "experiment": "galileo-inclined-plane",
        "commit": os.environ.get("GITHUB_SHA", "local revision not recorded"),
        "run": os.environ.get("GITHUB_RUN_ID"),
        "python": platform.python_version(),
        "platform": platform.platform(),
        "command": "python3 docs/examples/first-experiment/experiment.py",
        "stages": {"input": "not reached", "analysis": "not reached", "validation": "not reached"},
        "disposition": "invalid/not executed",
    }
    stage = "input"
    status = 1
    try:
        times, distances, origin, time_unit, distance_unit, source_hash = load_input()
        receipt["input"] = {"source": origin, "time_unit": time_unit, "distance_unit": distance_unit,
                            "time": times, "distance": distances, "historical_input_sha256": source_hash}
        receipt["stages"][stage] = "pass"
        stage = "analysis"
        def fit(power):
            x = [t ** power for t in times]
            k = sum(a * b for a, b in zip(x, distances)) / sum(a*a for a in x)
            predictions = [k * a for a in x]
            rmse = math.sqrt(sum((p-d)**2 for p,d in zip(predictions,distances))/len(x))
            return k, predictions, rmse

        linear_k, linear, linear_err = fit(1)
        square_k, square, square_err = fit(2)
        winner = ("tie" if math.isclose(linear_err, square_err, rel_tol=1e-12, abs_tol=1e-12)
                  else "time squared" if square_err < linear_err else "time")
        result = {
            "experiment": "galileo-inclined-plane",
            **receipt["input"],
            "linear": {"coefficient": linear_k, "predictions": linear, "rmse": linear_err},
            "quadratic": {"coefficient": square_k, "predictions": square, "rmse": square_err},
            "smaller_in_sample_error": winner,
            "tie_tolerance": {"relative": 1e-12, "absolute": 1e-12},
            "commit": receipt["commit"],
            "scope": "Descriptive comparison of two zero-intercept models; not a formal confirmation or fresh historical measurement.",
        }
        receipt["stages"][stage] = "pass"
        stage = "validation"
        for values in ([linear_k, square_k, linear_err, square_err], linear, square):
            if not all(math.isfinite(v) for v in values):
                raise ValueError("The computer produced a number it cannot report.")
        if len(times) != len(distances) or len(linear) != len(distances) or len(square) != len(distances):
            raise ValueError("The number of results does not match the number of readings.")
        write_json("results.json", result)
        readings = "\n".join(
            f"- **Time {t:g}:** recorded {d:g}; steady {l:.2f}; accelerating {q:.2f}."
            for t, d, l, q in zip(times, distances, linear, square)
        )
        verdict = ("Both ideas fit equally well within the computer's rounding limit."
                   if winner == "tie" else f"Smaller error: {winner}. This idea fits these numbers better.")
        summary = f"""# Galileo's rolling-ball experiment

Question: Does the ball move at a steady speed, or does it pick up speed as it rolls downhill?

Input: {origin}. Time: {time_unit}. Distance: {distance_unit}.

## Readings

Each line gives the recorded distance and both models' guesses.

{readings}

How far off were the two guesses? Root-mean-square error (RMSE) measures the size of the differences, giving larger misses more weight. Units: {distance_unit}. Smaller is better.

- Steady-speed model: {linear_err:.6g}
- Time-squared model: {square_err:.6g}

**{verdict}** The computer used these same numbers to fit both ideas. It did not test them on new data. The test can finish even if the results go against your guess.

If you used Galileo's numbers, you studied old data. You did not do a new physical test. If you entered your own numbers, say whether they are measurements or made-up practice data. The computer cannot verify their origin.

Method note: RMSE is calculated on the fitted data, not on new observations. The tie limit only handles numerical rounding; it is not a scientific cutoff.

Code revision: {result["commit"]}
"""
        receipt["stages"][stage] = "pass"
        receipt["disposition"] = "exploratory finding"
        status = 0
    except (ValueError, OSError, ArithmeticError, KeyError) as error:
        receipt["stages"][stage] = "fail"
        # Do not echo arbitrary input strings or paths into public evidence.
        reason = str(error) if type(error) is ValueError and str(error).startswith(("Enter ", "Use ", "Distances ", "The ")) else type(error).__name__
        receipt["diagnostic"] = reason
        (out / "results.json").unlink(missing_ok=True)
        summary = f"# The test did not finish\n\nFailed step: {stage}.\n\n{reason}\n\nNo science result was produced. A failed computer run does not mean your idea was wrong.\n"
    (out / "summary.md").write_text(summary, encoding="utf-8")
    write_json("receipt.json", receipt)
    files = ["summary.md", "receipt.json"] + (["results.json"] if status == 0 else [])
    (out / "SHA256SUMS").write_text(
        "".join(f"{hashlib.sha256((out / name).read_bytes()).hexdigest()}  {name}\n" for name in files),
        encoding="utf-8",
    )
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(summary)
    print(summary)
    return status


if __name__ == "__main__":
    sys.exit(main())
