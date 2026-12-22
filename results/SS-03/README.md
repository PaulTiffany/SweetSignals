[Sweet Signals](../../README.md)  /  [Test plans](../../experiments/README.md)  /  SS-03

# What if the earlier call works just as well?

**Exploratory reanalysis · 21 December 2026 in New York.** We found no reliable advantage for the immediately preceding call. The data leave room for a modest effect either way. These are observations of timing from a public table. They cannot tell us what a whale meant.

[Plan](../../experiments/SS-03.md) · [Evidence](results.json) · [Run record](manifest.json) · [Numerical checks](validation_summary.json) · [Checksums](SHA256SUMS) · [First failed check](preflight/repair.md)

## Hide the last call

Imagine three turns, **A → B → A**. You hear the first two. Someone tells you when the last call starts and ends. Can you put its three missing clicks back?

There are two ways to be right for the wrong reason. An unusual rhythm might return toward the average. Or the whole exchange might have settled into a pattern several calls ago. We tested both possibilities.

![Change in timing error. Adding the adjacent call helps by 0.077 points. Against an older call it loses by 0.047 points. Both intervals cross zero.](../../production/art/rhythm.svg)

*Read from zero. To the right, the adjacent call helped. To the left, the alternative did better. The two rows use different sets of turns.*

## Which calls counted?

We used [Sharma et al.'s study](https://doi.org/10.1038/s41467-024-47221-8) and [the original CSV at the pinned revision](https://github.com/pratyushasharma/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv). The newer [analysis of Dominica coda sequences](https://doi.org/10.1080/09524622.2026.2684665) also examines relations between calls. Here the question concerns one specific prediction after accounting for an average rhythm.

A coda is a short group of clicks. We required three consecutive five-click codas with alternating local labels. The rhythm test used fractions of the span. A separate fit predicted how long the whole call lasted.

We kept 489 of 3,418 possible triples. We excluded 2,046 for labels, 517 for click count or validity, 71 for onset gaps and 295 for unfinished calls. Eight single clicks stay in the order, so we never join calls across them.

## What did the last call add?

**M** is the average return in other recording groups. Each test sets aside a whole recording prefix and learns its weights without it. The computer scores each prefix equally. Lower error is better.

| Available clues | Rhythm error, % of span | Duration error, ms |
|---|---:|---:|
| A | 2.477 | 60.953 |
| A and B | 2.355 | 61.121 |
| A and M | 2.365 | **60.852** |
| A, M and B | **2.288** | 61.176 |

Adding B to A and M improved rhythm by **0.077 percentage points** in the aggregate. 13 of 17 prefixes improved. Leaving out any single prefix gave positive gains of 0.021 to 0.184 points. A 2,000-draw bootstrap that resamples whole prefixes and refits the models gave a wider 95% range, −0.158 to +0.354. The duration gain was −0.324 ms (−5.256 to +2.032).

### Are we counting the same calls twice?

- Keeping 292 triples with no reused row gave +0.066 points (−0.156 to +0.327).
- Keeping 203 triples with no overlap in time gave +0.239 points (−0.129 to +1.026).

### Which B would you keep?

In 398 triples we could replace B with an older call from that same local label. We refit both models on this matched set. The older call gave 2.051% rhythm error. The immediate call gave 2.098%. The advantage of the immediate call was **−0.047 points** (−0.311 to +0.060). The duration advantage was −0.005 ms (−1.501 to +0.693). On this subset A and M alone scored 2.087%.

Why compare 2.098% with **2.051%** here? Both come from the same 398 turns. The 2.288% in the table includes another 91 turns.

The local control changes the interpretation of the [earlier rotation exercise](../README.md). Nearby calls may share a rhythm over a longer period. There is little reason here to privilege the last call as the cause of the return. The subset favors conversations with repeated turns. The earlier call may also have influenced later ones. Labels and recording prefixes do not guarantee separate animals. The same data informed the earlier work, so this is no independent replication.

## How to check it

The first [attempt](preflight/manifest.json) rejected valid one-click rows before analysis. We documented the [repair](preflight/repair.md) and did not change selection. The local calculation at [58ea73e](https://github.com/PaulTiffany/SweetSignals/commit/58ea73e6bb609bd51599c2e9498ae086f3af7482) took 3.11 seconds in the study script on Python 3.13.4 and NumPy 2.1.3. The [plan](https://github.com/PaulTiffany/SweetSignals/commit/bf7cd5b) precedes the calculation. The manifest records the exact bytes, tool versions, seed and input hashes. The fitted models recover the earlier two scores for both outcomes. A direct residual calculation and a grid comparison check each main fold. [Replay from a clean copy](../../REPLAY.md).

Astra, the project’s AI collaborator, designed, implemented and reviewed this exploration. No human approval of a prediction, external registration or independent review is claimed. A good next test would reserve new, individually attributed recording sessions and compare several time lags chosen before seeing the returns.

[Replay the analysis](../../REPLAY.md) · [Read the earlier result](../README.md) · [Return to the film](../../production/README.md)
