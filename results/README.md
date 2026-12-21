# Sweet Signals · evidence and review

[Laboratory](../bench.html) · [Sources and replay instructions](../README.md) · [Initial plan](../experiments/design.md) · [Follow-up plan](../experiments/extension.md)

## SS-01 · Does the other voice help us predict the return?

We used only the published labels and times in [Sharma et al.'s dialogue table](https://github.com/pratyushasharma/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv). Each of 219 REC groups supplied its own time line. Of 3,840 codas, 2,949 had five clicks, all of which passed the interval checks. Of 3,418 consecutive triples, 2,046 failed the A–B–A label pattern, 517 failed the count or validity check, 71 failed onset spacing, and 295 had an unfinished B when A returned. Requiring the first A to have finished by the return cost no additional triples. That left **489 triples across 17 recording prefixes**.

For a five-click coda, set the first and last clicks at 0 and 1. The three intermediate positions describe the rhythm independently of total duration. We predicted each outcome for the final A, holding out one six-character recording prefix at a time and giving each training prefix equal weight. The blend learned a separate weight on B for each outcome and fold. Scores below are root mean square errors with each test prefix weighted equally. Lower is better.

| Predictor | Duration, ms | Interior position, % of span |
|---|---:|---:|
| Previous A | **60.953** | 2.477 |
| Intervening B | 228.395 | 4.196 |
| Halfway | 120.955 | 2.611 |
| Fitted blend | 61.121 | **2.355** |

The median fitted weight on B was 4.6% for duration and 21.7% for rhythm. Relative to using A alone, duration improved by −0.167 ms (95% bootstrap interval −3.45 to +1.82 ms), rhythm by **+0.122 percentage points** (−0.168 to +0.309). Both intervals include zero. The bootstrap resampled prefixes 2,000 times with predictions fixed. It does not capture refitting uncertainty.

- Restricting to 203 completely nonoverlapping triples gave a rhythm gain of 0.174 percentage points with a wide interval (−0.895 to +0.774). Omitting the largest prefix, sw061b, left 373 triples and a gain of 0.109 points.
- Within recording and ordered caller pair, only 431 triples across 14 prefixes could support circular shifts of B. Their actual rhythm gain was 0.040 percentage points. None of 249 shifted versions matched it. All 249 shifts did as well or better for duration. This contrast is a lead for replication. A local tempo trend or reuse of the same calls in adjoining triples can also favor alignment. The rotations are a diagnostic, with no assumption that they provide an exact null distribution.
- Prefixes need not identify independent animals. Caller labels are local. The reason to repeat this on new sessions with known individuals is to separate short-term coordination from shared context and stable habits. There is no inference here about meaning, intent, or who heard whom.

[Fold results, exclusions and controls](dialogue.json) · [Prediction ledger](errors.csv) · [Software, seeds and checksums](receipt.json)

### The fifteen pulses

We selected the first eligible nonoverlapping triple in recording and time order, **sw061b001_7071**. Local labels 2 → 3 → 2 begin at relative times 0, 2.4779 and 4.0297 seconds. Each coda has five clicks. The film stretches these intervals by 4.86 so the eye can follow both voices. The sugar design encodes the **first** coda. Its normalized positions are 0, 0.30224, 0.58299, 0.78950 and 1. Multiplying by 2 mm, adding 0.60 mm and rounding to 0.05 mm gives five webs from the center outward measuring 0.60, 1.20, 1.75, 2.20 and 2.60 mm. [Exact event data](signal.json)

## SS-02 · Can a dissolving window keep time?

Consider two webs with identical thickness h at opposite horizontal locations. Let x be distance from center divided by 34 mm. If the combined retreat rates on the two sides are v(1 ± gx + κx²), the opening times are t± = h / [v(1 ± gx + κx²)]. Their harmonic mean is

**H = 2 / (1/t+ + 1/t−) = h / [v(1 + κx²)].**

Thus a linear gradient cancels exactly, and normalizing the five H values between the first and last cancels v when κ is zero. Manufacturing noise, rounding and transport physics all matter. We simulated 20,000 five-click patterns drawn with replacement from the table. The hypothetical rate ranged from 0.04 to 0.10 mm/s, with independent 3% rate scatter, 0.03 mm thickness standard deviation, 30 fps sampling and a signed gradient up to 25%.

| Linear field | Timing RMSE, % of span | Trials with a tie or reversal |
|---|---:|---:|
| One side | 5.526% | 0.865% |
| Two same-side replicates, harmonic | 4.657% | 0.125% |
| Mirrored, arithmetic | 3.209% | **0.020%** |
| Mirrored, harmonic | **3.063%** | 0.030% |

The mirrored harmonic estimator reduced timing error by 44.6% against one side and 34.2% against two same-side replicates. The second comparison helps isolate the effect of placement. Under +20% quadratic curvature, its error rose to 8.902%, worse than the arithmetic estimator's 8.337%. [Results including flat and curved fields](erosion.json)

### SS-02b · Four extra windows

After seeing the curved result, we added two pairs of 2.00 mm references at ±11 and ±31 mm. At each radius the sum of inverse reference times multiplied by 1 mm estimates the even part of the rate. Interpolate or extrapolate those estimates in squared distance and multiply each H by its local rate before normalizing. In 20,000 new simulations with paired draws the tradeoff was clear.

| Rate field | Original timing RMSE | With reference correction |
|---|---:|---:|
| Linear | **3.071%** | 3.647% |
| +20% quadratic | 8.899% | **3.552%** |
| −15% quadratic | 6.832% | **3.747%** |
| +20% quartic | 12.885% | **5.671%** |

For the positive quadratic case the order failure rate dropped from 2.60% to 0.05%. For a linear field the extra measurements add noise. The same model informed both design and evaluation. Field curvature, flow between wells, depth effects, illumination and changing geometry could all defeat the correction in a physical sample. The next useful test is a blinded comparison using video of physical coupons at several flow orientations. An opening time alone cannot establish a flavor release or perceptual effect.

Both positive solids passed the numerical mesh checks. The first layout put a reference well just 0.10 mm from the outside. The revised minimum nominal clearance is 1.52 mm. No specimens have been fabricated or tasted. The 20,000 draws quantify performance under specified assumptions, not the reliability of a manufactured product.

[Calibration results](calibration.json) · [Receipt](extension-receipt.json) · [Margin revision](../experiments/margin.md) · [Base geometry](geometry.json) · [Revised geometry](reference-geometry.json) · [Physical test protocol](../experiments/bench.md)
