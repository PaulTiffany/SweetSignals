# Replay the whale study

## From a phone

Open [the manual timing workflow](https://github.com/PaulTiffany/SweetSignals/actions/workflows/whale.yml). A maintainer can choose **Run workflow**, select main, then run it. If you have read access only, use a fork with Actions enabled or inspect [the saved result](results/SS-03/README.md). The manual job uses one public Ubuntu runner for up to five minutes. It writes no repository changes. Follow your account's Actions limits. It does not start on push.

Open the run and read the summary. A positive gain favors including the adjacent call. Look at the interval and at the matched older call before drawing a conclusion. Download **whale-timing-evidence** within 14 days to see the fitted numbers, version record and checks. A job failure is not evidence against a hypothesis. If checkout or installation fails, see that step's log. If analysis fails, keep the diagnostic and start a fresh checkout after resolving the cause.

## Local check

Use Git and 64-bit CPython 3.12 or 3.13 on Windows x64 or glibc Linux x64. These instructions call the interpreter python. Use python3 where needed. Start from an empty destination. The first command retrieves the public data submodule. GitHub's automatic source ZIP omits that checkout.

~~~sh
git -c core.autocrlf=false clone --recurse-submodules https://github.com/PaulTiffany/SweetSignals.git
cd SweetSignals
python -m venv .venv
~~~

Activate with **.venv\Scripts\Activate.ps1** on Windows or **. .venv/bin/activate** on Linux. Then run

~~~sh
python -m pip install --only-binary=:all: --require-hashes --no-deps -r requirements.txt
python whale.py
python production/record.py
~~~

Keep run/evidence for review. The script refuses to overwrite it. For another run use another checkout or move the entire evidence folder first. After checkout and dependency installation the analysis needs no network. It checks the gitlink, checkout origin and HEAD, file identity and schema. It compares every result to the saved calculation with 1e-7 absolute tolerance, and requires identical counts. Times, platform, code revision and receipt digests may differ. Results and the original receipt are in [SS-03](results/SS-03/). To fetch a missing submodule use **git -c core.autocrlf=false submodule update --init sources/dominica**. If bytes differ, preserve the failed run and check out a clean copy without line-ending conversion. Never change the expected digest just to pass.

For the earlier SS-01 and SS-02 experiments use the [original instructions](EARLY-STUDY.md) in a separate working copy. To work offline after cloning, copy only the pinned data/sperm-whale-dialogues.csv to inputs/sperm-whale-dialogues.csv inside that copy. The older script verifies the same SHA-256. It rewrites result files so use a scratch checkout. The Phone Science rolling-ball example is a separate lesson.
