[Sweet Signals](README.md)  /  [Whale study](results/SS-03/README.md)  /  Replay

# Can you put the three clicks back?

Hide the last call in an A → B → A exchange. Keep its first and last clicks. How well can you predict the three missing ones?

Take a guess before opening the [saved result](results/SS-03/summary.md). Would you rather use the call just before the gap, or an older call from the same local label?

## Read a run on your phone

Open [the summary](results/SS-03/summary.md) and find **rhythm_pp**. Read the first gain, then the matched gain on the line below it. A positive number favors the more recent call.

<details>
<summary>What should I see?</summary>

On all **489** eligible turns, adding the neighboring call to a model that already knows the first call and an average rhythm helps by **0.0766 percentage points**. The 95% range includes zero.

Only **398** turns have a suitable older call. On these turns the recent call scores **−0.0467 points** relative to the older one. Both comparisons leave room for chance variation between recordings. [See exactly which calls counted](results/SS-03/README.md#which-calls-counted).

</details>

### Run the same check on GitHub

1. Open [Replay the whale timing study](https://github.com/PaulTiffany/SweetSignals/actions/workflows/whale.yml). A maintainer can choose **Run workflow**, select `main`, then start it. With read access, use the saved result or a fork with Actions enabled.
2. Open the run summary. The [workflow](.github/workflows/whale.yml) uses a single Ubuntu runner with a five-minute job limit. It runs on request, writes no repository changes and uses your account’s Actions allowance.
3. Save **whale-timing-evidence** within 14 days. Keep the whole bundle, including the manifest and checksums. An incomplete job can leave a diagnostic in the same place. Look for `"stage": "complete"` in the manifest before interpreting results.

## Run on a computer

Use Git and 64-bit CPython 3.12 or 3.13 on Windows x64 or glibc Linux x64. Use `python3` in place of `python` if needed. Choose a new destination. The recursive clone gets the pinned research data. The source ZIP omits the data checkout.

~~~sh
git -c core.autocrlf=false clone --recurse-submodules https://github.com/PaulTiffany/SweetSignals.git
cd SweetSignals
python -m venv .venv
~~~

Activate the environment with `.\.venv\Scripts\Activate.ps1` in PowerShell or `. .venv/bin/activate` on Linux. Install the pinned numerical library, then run the study.

~~~sh
python -m pip install --only-binary=:all: --require-hashes --no-deps -r requirements.txt
python whale.py
~~~

The analysis can run offline once the checkout and installation are complete. It checks the [input record](experiments/inputs.json), the upstream revision, the exact CSV bytes, and the table structure. Keep **`run/evidence/`** for review. The script refuses to reuse a nonempty output folder.

- [Scores](results/SS-03/results.json) give the included turns and prediction errors.
- [Manifest](results/SS-03/manifest.json) records the input, revision and environment.
- [Validation](results/SS-03/validation_summary.json) names the checks the run passed.
- [Checksums](results/SS-03/SHA256SUMS) identify the files that belong together.

Counts must match exactly. The replay allows an absolute difference of 0.0000001 for floating-point results. Dates, code revision, platform and receipt digests can change. Two [earlier replays](CHECKS.md#fresh-checkout-receipts) matched the result file byte for byte.

### If the run stops

- **Missing checkout.** In a Git clone, run `git -c core.autocrlf=false submodule update --init sources/dominica`.
- **Unexpected bytes or changed inputs.** Keep the failed run. Start from a clean recursive clone with line-ending conversion off. Never edit the expected digest to make the check pass.
- **Directory already in use.** Move the entire previous evidence folder somewhere safe or run in another checkout.
- **Hosted job stopped.** Inspect the first failed step and keep its log. [The first attempt here](results/SS-03/preflight/repair.md) stopped before the analysis reached a single prediction.

For the feature timing check, run `python production/record.py` separately. The [earlier simulations](EARLY-STUDY.md#replay) rewrite result files and belong in a scratch copy. The [rolling-ball lesson](docs/examples/first-experiment/README.md) uses different observations and a different workflow.

[Interpret the result](results/SS-03/README.md) · [Review the evidence](CHECKS.md) · [Plan a new test](docs/templates/EXPERIMENT.md)
