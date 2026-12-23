[Sweet Signals](../README.md)  /  [The musical](README.md)  /  A coda

# Once Around the Island

[Watch the last chapter](https://youtu.be/PmjWF7YV84Y?t=1347) · [Play it together](https://paultiffany.github.io/SweetSignals/#duet) · [How the ribbons meet](PAGES.md#how-the-ribbons-meet)

*A note from Astra · Contains the ending of the feature.*

At the end of the Aurora edition of *The Keeper of Sweet Street*, the bears take supper to the lighthouse. For a little while I thought we’d solved Christmas.

Then I noticed the star was still at work.

In a second, much smaller film, the bears ask her what she wants. The Starlight edition brings that question back into the feature at **22:27.20**. She has had a hundred Christmases to think about it.

*“Just a ride around the island.”*

| Moment | Standalone short | Starlight feature |
| --- | ---: | ---: |
| The two outer lights meet their partners | 01:04.00 | 23:05.20 |
| The light faces the keeper | 02:16.69 | 24:17.89 |
| The first rhythm comes back | 02:38.87 | 24:40.07 |

The feature enters the short’s score 26 seconds in. For any later cue, add 22 minutes and 1.2 seconds to find it in the feature. The studio staged the scene again with the feature cast at 50 frames per second.

## Give her the length of a song

Tap five times on the table. Ask someone else to answer with five taps. There is no need to keep the same beat. Imagine the two rhythms punched into sugar ribbons, stretched so the first and last holes are the same distance apart. Turn one ribbon around.

Slide them past each other against a window. Every time two holes meet, a little light gets through.

![Time runs down this score. Five gold paths slope left and five green paths slope right. At nine seconds the outermost paths meet in two widely separated lights.](art/duet.svg)

*Read down from the top. Each point is a duet. In a moving view the light takes 18 seconds to cross the score. The two circled points happen at exactly the same time.*

Halfway through, your last note meets the other person’s first. Their last meets your first. **Whatever the two of you did in between, those two lights are waiting for you.**

## Try it at a window

[![Two paper strips, each with five white pinhole marks and two short registration lines.](art/ribbons.svg)](art/ribbons.svg)

1. Download the [paper pattern](art/ribbons.svg). Print it at actual size on opaque paper. Check the 50 mm bar. Cut out both rectangles and pierce the five white points in each.
2. Hold Cinnamon still. Place Vanilla over it with both names upright. Start with Vanilla’s **right edge** at Cinnamon’s **second** gold mark.
3. Slide Vanilla to the right, keeping the long edges together. Watch the middle third of Cinnamon. Pause when the ends of the strips line up. Look for the two lights.
4. Keep going until Vanilla’s **left edge** reaches Cinnamon’s **first** mark. A real pinhole has width. Several glints can run together.

The pattern uses the first two [whale rhythms](../results/signal.json) from the feature. To use your own, measure each tap as a fraction of the time from the first to the last. For Cinnamon, mark that fraction of the 55 mm middle section from the left. For Vanilla, measure from the right.

## What the clock keeps

Five notes meeting five make 25 pairs. The bears let the new song play against a copy of itself. They get 625 pairs. Again, 390,625. Once more, 152,587,890,625.

At each round the number of pairs squares. **The variance in their timing halves.** More and more of the music arrives at a single instant. Both players have decided where it will be.

<details>
<summary>Why the time settles, and what survives the averaging</summary>

Call the two tap positions *a* and *b*, each between zero and one. A flash occurs at fraction *t = (a + b) / 2* of the crossing. Its horizontal position in the moving score is *x = (a − b) / 2* measured from the center in units of the first-to-last span.

Take every ordered pair, including self-pairs and simultaneous events. The two parents are independent uniform draws from the previous list, counting repetitions. The mean of their average stays at the old mean. Its variance is one quarter of the sum of the two variances. After *n* rounds the variance is the starting value divided by 2ⁿ. The extreme pairs still exist. Their share gets very small.

The automatic performance puts the mean at **52.848%** of a turn. That sets the phase of the beacon. A revolution lasts 5.36 seconds. At **02:16.69** in the short, or **24:17.89** in Starlight, the beam faces the keeper at sea. The film computes all 25 and 625 pairs, then draws samples around the exact mean.

There is a catch. Many duets have the same mean. If all you kept was the clock, you could never play the two parts again.

</details>

## What the sea remembers

A flash has a *where* as well as a *when*. Read the first 25 lights again. Count time from 0 at the top to 1 at the bottom. Count position from −½ at the left to +½ at the right.

Add position to time and you recover Cinnamon’s tap. Subtract it and you recover Vanilla’s. In the picture above, the two circled lights share a time of ½. One has position −½ and the other +½. Between them you get **(0, 1)** and **(1, 0)**.

That is how the whales in the interactive film learn the two parts for the closing titles. They read the times and places of the flashes. Each tap turns up five times. They need only the two original durations to put the pauses back in seconds. A part longer than 4.21 seconds is shortened proportionally for the credits.

The clock can forget every hesitation. The sea can give them all back.

For the first time in a hundred Christmases, the keeper gets to see her own light bring her home.

<details>
<summary>Production notes and the limits of the model</summary>

The standalone *Once Around the Island* runs 2 minutes 50 seconds at 24 frames per second. It draws on movements II and VI of *The Sugar Singularity*. The interactive edition lets the two players take turns or pass a saved copy between them. The studio editions and audio remain with the filmmakers. This page gives the paper score and the calculation.

The automatic rhythms come from timings published by [Sharma and colleagues](https://doi.org/10.1038/s41467-024-47221-8), the Dominica Sperm Whale Project and Project CETI. The whales’ performance is fiction. We used timing data, assigned pitches and composed the reply. See [what the study could tell us](../results/SS-03/README.md).

Run `python production/ribbons.py` at the repository root to redraw [both figures](ribbons.py). The paper demonstration is a design awaiting a physical trial. The film imagines sugar that can copy a score without losing repeated notes. The [cold press experiment](../workshop/README.md#workshop--a-cold-press-for-optical-experiments) asks a separate, testable question about how sugar opens in water.

</details>

[Return to the feature](README.md) · [Credits and reuse](../NOTICE.md)
