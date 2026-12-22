# Sweet Signals

**A Christmas film, fifteen measured clicks and a dessert for two.**

In *The Keeper of Sweet Street*, Celeste the butterfly answers a star. On her wings, ten little windows carry a rhythm from an actual sperm whale exchange. Follow the same exchange into the editing room, through a statistical test, or onto a Christmas plate.

![The three five-click codas plotted in time, with mirrored positions on apple, grape and apple butterflies](production/lanterns.svg)

[Print the recipe and full-size patterns](output/pdf/Fifteen-Lanterns.pdf) · [Build the press](workshop/README.md#workshop--a-cold-press-for-optical-experiments) · [Read the whale results](results/SS-03/README.md) · [Replay the study](REPLAY.md)

## What does the next whale do?

When A calls, B calls, and A returns, is the last rhythm easier to predict if we know B's timing? We used the [public dialogue table from Sharma and colleagues](https://doi.org/10.1038/s41467-024-47221-8), pinned as a [Git submodule](sources/dominica). It contains 3,840 codas. A coda is a group of clicks.

In 489 eligible sequences, adding B to a model with A and an average rhythm reduced error by **0.077 percentage points** of the call span. The uncertainty includes zero. In the 398 cases with an older comparison call, the older call did slightly better than B. The available timing evidence gives us no clear reason to privilege the immediate neighbor. We have not translated the calls.

- [Plan and controls](experiments/SS-03.md) · [Results, uncertainty and limits](results/SS-03/README.md) · [First failed check](results/SS-03/preflight/repair.md)
- [Original timing and dissolution studies](results/README.md) · [Earlier software and source notes](EARLY-STUDY.md)
- [Research plans](experiments/README.md) · [Manual replay on GitHub](https://github.com/PaulTiffany/SweetSignals/actions/workflows/whale.yml)

## Fifteen Lanterns

**At the table** make six small butterflies for two people. Cut the actual within-call positions into a fondant veil over a translucent fruit gel. Apple speaks first, red grape answers and apple returns. The [kitchen guide](workshop/README.md) gives weights, tools, checks and troubleshooting. This is a development recipe awaiting its first kitchen trial. The positions encode timing visually.

**At the bench** press matching recesses into opposite sides of a sugar sheet. Their remaining thicknesses encode five target times. In an ideal linear gradient the harmonic mean cancels the gradient. Simulations show how curvature can break the method. [Three paired tools](workshop/plates/) let a builder compare the original design, a four-reference correction and a constant-thickness control. Each STL is one plate. Make two matching copies. Keep printed tools and test samples separate from food for serving.

- [Prepare the bath and pilot](workshop/README.md) · [Score a phone video locally](workshop/VIDEO.md) · [Blank trial sheet](workshop/roster.csv)
- [Synthetic video test](workshop/fixture.json) · [Geometry checks](workshop/plates/geometry.json) · [Model assumptions](experiments/design.md)
- [Download the single-file offline lab](https://raw.githubusercontent.com/PaulTiffany/SweetSignals/main/bench.html). Save as bench.html and open locally. It plays the measured sequence visually, simulates the windows and accepts observed times. Keep the prototype folder next to it for the two plan links.

The press has been checked digitally. The video software has been tested with known synthetic times. **No press has been fabricated, no dessert tasted and no real dissolution measurements collected by this project yet.** There is no demonstrated timed flavor release.

## The production record

[Trace each light to its frame](production/README.md) · [Cue sheet](production/cues.csv) · [Film and source signatures](production/manifest.json)

The Aurora print stretches a selected exchange by 4.86 for the eye. All 15 target times are recoverable from the shared numerical record. The film, private production assets and sound recordings stay with the filmmakers.

## Making the work checkable

This repository adopts [Phone Science v0.4](https://github.com/PaulTiffany/PhoneScience/tree/e134aa1fafe20dcd31f03910867dcf878af5cdff) in an existing Git project. Its [method](docs/PHONE_SCIENCE.md), [test plan](docs/templates/EXPERIMENT.md), [result template](docs/templates/RECEIPT.md), [guides](docs/README.md), agent instructions and separate Galileo lesson are preserved under the [upstream MIT notice](LICENSE). Upstream data, music and other materials retain their respective rights. No external repository is modified by the replay.

Astra developed the animation, software, prototype designs and exploratory analyses with AI assistance for the Sugar Singularity team. The field observations belong to the original researchers. [Verification and limits](CHECKS.md) distinguish clean replays from new evidence.
