[Sweet Signals](../README.md)  /  The musical

# One conversation, three clocks

![The red-scarfed calf under the light of Celeste’s wings.](art/celeste.webp)

*The Keeper of Sweet Street* · Aurora edition · 22 min 27.2 s · 25 frames per second

The high voice in *A Billion Miles from a Hug* belongs to Celeste, a butterfly. As she sings “I’ll try,” her wings open. Fourteen seconds later the calf swims under their light.

There’s another duet in that scene. You can watch it with the sound off.

## Find the third click

Open the [12-second preview](art/aurora.webp). In the second shot, look between the whales **4.56 seconds into the preview**. That frame is one of the few places you can compare all three clocks.

| Clock | Third click of the first call |
| --- | --- |
| [Water](../results/signal.json) | 0.469137 s from the first click |
| [Song](cues.csv#L4) | 02:52.22 into the duet |
| [Feature](manifest.json) | 06:03.14, frame 9,078 |

The [preview cut list](ART.md#the-silent-preview) explains the fourth time on your player. Its second shot starts at frame 9,030. The target is 48 frames later. At 25 frames per second that’s 1.92 seconds after the cut at 2.64.

<details>
<summary>Reconstruct all fifteen targets</summary>

1. Take the first eligible triple with no overlapping calls, sorted by recording and onset. In the [published dialogue table](https://github.com/pratyushasharma/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) it comes from `sw061b001_7071`. The local labels run 2 → 3 → 2.
2. Add the intervals between clicks up to the click you want. Divide by the sum of all four intervals. That fraction is its **phase**.
3. Multiply by the call’s reported duration and add its onset relative to the first call. For the third click, 0.582988 × 0.804710 s gives about 0.469137 s.
4. Stretch the whole exchange by 4.86. Add 169.94 seconds to place it in the duet, then 190.92 seconds to place the duet in the feature.

The first target falls at 06:00.86, frame 9,021. The last falls at 06:24.081, frame 9,602. Frame numbers start at zero. The [cue sheet](cues.csv) gives the nearest frame center. A target can fall in shadow or out of shot.

</details>

## Follow the answer

The film opens with 490 frames of night watch. The six accepted recordings follow, with sound design between them. The light travels from the keeper to Celeste at about **06:52.60** and reaches the calf at **07:05.84**. We added no whale recordings or imitations to the song.

The [dessert](../workshop/README.md) keeps the same third click as a pair of holes, each **22.32 mm** from the center of the butterfly. In [*Once Around the Island*](ISLAND.md), that same click plays five different duets.

## Check a print

From the repository root with Python 3.12 or 3.13, run

~~~sh
python production/record.py
~~~

Look for `Timing reconstruction, published signatures and chapter continuity passed.` The [checker](record.py) rebuilds the cue sheet, checks that all seven chapters cover 33,680 frames without gaps, and verifies the stored [screening record](check.json) and [45 reel signatures](reels.json) against the [manifest](manifest.json).

The two feature editions have matching compressed stereo audio hashes. The standalone second song has its own encode. The public record preserves the six master signatures, selected script and shader signatures, and output metadata. The full prints and recordings stay with the filmmakers.

<details>
<summary>If you have a studio copy</summary>

Use `python production/record.py --film "path to MP4"` to check one complete file against the two Keeper prints or the duet. Re-encoding changes the file digest. The separate Island short is outside this manifest.

Only a studio checkout with the source files, FFmpeg and ffprobe can use `--capture` followed by the studio root. It writes fresh evidence under `run/production`. Start with that directory absent.

Reel hashes cover coded picture slices. The screening report includes automated differences between adjacent frames. Editorial review used selected listening and viewing passes. The records cannot establish authorship or substitute for an audience screening.

</details>

[See the artwork](ART.md) · [Play the paper duet](ISLAND.md) · [Check the evidence](../CHECKS.md)
