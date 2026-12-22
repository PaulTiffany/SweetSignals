[Sweet Signals](README.md)  /  Earlier experiments

# Could a butterfly keep time?

**SS-01, SS-02 and SS-02b · 21 December 2026**

These were the first calculations. A [later test with an older call](results/SS-03/README.md) changed how we read the whale result. The two solid models below led to a [separate set of press tools](workshop/README.md#choose-a-tool).

[Open the pocket laboratory](bench.html) · [Whale plan](experiments/design.md) · [Candy follow-up](experiments/extension.md) · [Results and review](results/README.md)

The butterfly in *The Keeper of Sweet Street* has five lights on each wing. Their spacing comes from a documented exchange between sperm whales. Could a piece of sugar carry that timing into a cup of water? Would we recognize the sequence if one side of the sweet dissolved faster than the other?

Open **bench.html** in a browser after downloading it. The page includes a visual playback of fifteen measured clicks, a virtual dissolution experiment and a tool for entering breakthrough times measured in video. The data and calculations stay on the device. No sign-in, recording, transmitter or network service is needed. The two plan links in the page require the adjacent prototype folder.

## What we found

1. **Whale communication.** We tested whether the most recent partner's coda helps predict a returning caller's next five clicks. The held-out improvement in internal rhythm was small and uncertain. Total duration prediction got slightly worse. A local timing comparison suggests a useful follow-up, with important sources of bias.
2. **Confectionery engineering.** We designed a butterfly-shaped coupon with thin webs meant to open in a specific rhythm. A mirrored pair has a useful mathematical property. In a linear rate gradient, the harmonic mean of its two times cancels the gradient exactly in the ideal model. Simulations with thickness errors and rate noise still showed an advantage over two same-side replicates. Four extra reference wells helped correct curvature but cost precision in straight flow.
3. **Evidence status.** This is exploratory data analysis, a derivation and a simulated design. No message has been translated and no animal has been contacted. The two solids have been checked computationally. No edible product has been fabricated, tested for consumption, or shown to release flavors on cue.

| Windows | Plan | Solid |
|---|---|---|
| 10 windows | [Plan](prototype/Plan.svg) | [STL](prototype/Butterfly-window-mm.stl) |
| 14 windows | [Plan](prototype/References.svg) | [STL](prototype/Butterfly-references-mm.stl) |

These are positive shapes measured in millimeters. STL itself does not specify units. Check the 78 mm span on import. The solids are research models for studying openings with transmitted light. They are not food-contact tooling. The two-dimensional plans have a 20 mm scale bar.

## How to try a physical measurement later

Start with the [bench protocol](experiments/bench.md). Use the controls to rehearse measurement from the middle of the butterfly outward. Enter both rows of times, keeping the original positions even if some wells open out of order. The four reference times are optional. Model simulations and observations must remain separate.

## Replay

**Use a scratch copy.** This sequence rebuilds tracked files, including the original results and receipts. For the later whale comparison, follow the [SS-03 replay](REPLAY.md) instead.

Tested with Python 3.13.4 and NumPy 2.1.3 on Windows. No proprietary scientific packages. Node is optional for the interface test. The listing below runs inside this repository. The first command needs internet access only if the pinned input is missing. The compact input cache on the production machine is excluded from Git and the source archive.

~~~sh
python run.py
python coupon.py
python calibrate.py
python bench.py
python audit.py
node check.cjs
~~~

For an offline replay after a recursive clone, copy `sources/dominica/data/sperm-whale-dialogues.csv` to `inputs/sperm-whale-dialogues.csv` in that scratch copy. Create the `inputs` folder if needed. Its bytes, including line endings, must match the checksum in the plan. The acquisition step stops on a mismatch. The code never downloads or executes external programs. Timing, revision and platform fields in receipts change across runs. Compare numerical results within floating-point precision. The rendered STL and web files are included so viewing needs no Python setup. The diagrams, ledger and inputs must travel with their source attributions.

## Sources

- The research format follows [Phone Science v0.4](https://github.com/PaulTiffany/PhoneScience/blob/main/docs/PHONE_SCIENCE.md). We used the experiments and results structure locally, with before-run Git commits, verified inputs and reproducible receipts. The original calculations ran locally. The project later added a separate manual workflow for SS-03.
- Sharma and colleagues, [Contextual and combinatorial structure in sperm whale vocalisations](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076547/) and their [pinned public dialogue table](https://github.com/pratyushasharma/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv), from work with the Dominica Sperm Whale Project and Project CETI. Our analysis concerns temporal prediction. The original paper addresses related but different questions about modulation and matching. Upstream authors retain their rights. The source CSV is fetched separately.
- [The phonology of sperm whale coda vowels](https://pubmed.ncbi.nlm.nih.gov/41980735/) motivates considering acoustic features beyond timing in future work. This study uses only inter-click timings and labels. Spectral properties cannot be inferred from these columns.
- Windisch and colleagues, [Sticky physics of joy](https://doi.org/10.1088/0031-9120/48/2/221), for the idealized surface-loss model. Huang, Moore and Ristroph, [Shape dynamics and scaling laws for a body dissolving in fluid flow](https://math.nyu.edu/~jinzi/documents/jfm2015.pdf), for evidence that real dissolution depends on transport and changing geometry. Our simulated rates and tolerances are hypothetical engineering scenarios, not fitted values from these papers.

Prepared locally for the Sugar Singularity team. AI-assisted design, implementation and numerical checks by Astra, 21 December 2026. The calculations preceded publication here. They have had no independent review.

[Read the numerical review](results/README.md) · [See the next experiment](experiments/SS-03.md) · [Credit the sources](NOTICE.md)
