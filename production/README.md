[Sweet Signals](../README.md)  /  The musical

# One conversation, three clocks

[Watch Starlight on YouTube](https://youtu.be/PmjWF7YV84Y) · [Choose a chapter](https://paultiffany.github.io/SweetSignals/#film) · [Hear the fifteen clicks](https://paultiffany.github.io/SweetSignals/#whales)

[![The red-scarfed calf under the light of Celeste’s wings.](art/celeste.webp)](https://youtu.be/PmjWF7YV84Y?t=360)

*The Keeper of Sweet Street* · **Starlight edition** · 24 min 51.2 s · 50 frames per second

English captions · [SRT](captions/starlight.en.srt) · [WebVTT](captions/starlight.en.vtt) · [Timing checks and file signatures](captions/checks.json)

Both caption files follow the 50 fps Starlight master from the opening of the film. The film signature identifies that local master. YouTube encodes its own streaming copies.

[Eight chapters](starlight.json) · [O Holy Night in ink and gold](VIGIL.md) · [Play the last chapter on paper](ISLAND.md)

The high voice in *A Billion Miles from a Hug* belongs to Celeste, a butterfly. As she sings “I’ll try,” her wings open. Fourteen seconds later the calf swims under their light.

There’s another duet in that scene. You can watch it with the sound off.

## Find the third click

Open the [12-second preview](art/aurora.webp). In the second shot, look between the whales **4.56 seconds into the preview**. That frame is one of the few places you can compare all three clocks.

| Clock | Third click of the first call |
| --- | --- |
| [Water](../results/signal.json) | 0.469137 s from the first click |
| [Song](cues.csv#L4) | 02:52.22 into the duet |
| [Starlight](starlight-cues.csv#L4) | 06:03.14, frame 18,157 |
| [Aurora](cues.csv#L4) | 06:03.14, frame 9,078 |

The 12-second preview comes from Aurora. Its [cut list](ART.md#the-silent-preview) explains the fourth time on your player. Its second shot starts at frame 9,030. The target is 48 frames later. At 25 frames per second that’s 1.92 seconds after the cut at 2.64.

<details>
<summary>Reconstruct all fifteen targets</summary>

1. Take the first eligible triple with no overlapping calls, sorted by recording and onset. In the [published dialogue table](https://github.com/pratyushasharma/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) it comes from `sw061b001_7071`. The local labels run 2 → 3 → 2.
2. Add the intervals between clicks up to the click you want. Divide by the sum of all four intervals. That fraction is its **phase**.
3. Multiply by the call’s reported duration and add its onset relative to the first call. For the third click, 0.582988 × 0.804710 s gives about 0.469137 s.
4. Stretch the whole exchange by 4.86. Add 169.94 seconds to place it in the duet, then 190.92 seconds to place the duet in the feature.

The [Starlight cue sheet](starlight-cues.csv) runs from 06:00.86, frame 18,043, to 06:24.081, frame 19,204. The same seconds in [Aurora](cues.csv) correspond to frames 9,021 and 9,602. Count from zero and use the frame that contains the target. A target can fall in shadow or out of shot.

</details>

## Follow the answer

The film opens with 19.6 seconds of night watch. That is 980 frames in Starlight and 490 in Aurora. The six accepted recordings follow, with sound design between them. The light travels from the keeper to Celeste at about **06:52.60** and reaches the calf at **07:05.84**. We added no whale recordings or imitations to the song.

The [dessert](../workshop/README.md) keeps the same third click as a pair of holes, each **22.32 mm** from the center of the butterfly. In [*Once Around the Island*](ISLAND.md), that same click plays five different duets.

## Check a print

From the repository root with Python 3.12 or 3.13, run

~~~sh
python production/record.py
~~~

Look for `Timing reconstruction, published signatures and chapter continuity passed.` The [checker](record.py) rebuilds both cue sheets and checks that each set of chapters covers its film without gaps.

| Print | What the record covers |
| --- | --- |
| [Starlight](starlight.json) | Eight chapters, 74,560 frames, the illustrated vigil and a 144-second reprise. The [new preview](VIGIL.md) follows the painted movement. |
| [Aurora and the earlier Keeper print](manifest.json) | Seven chapters, 33,680 frames, [Aurora screening](check.json), [45 reel signatures](reels.json) and the [12-second preview](ART.md#the-silent-preview). |

The two earlier editions have matching compressed stereo audio hashes. Starlight extends the score. The new painted passage kept the assembled Starlight audio track byte for byte. The standalone second song has its own encode. The public record preserves the six master signatures, selected script and shader signatures, and output metadata. The full prints and recordings stay with the filmmakers.

<details>
<summary>If you have a studio copy</summary>

Use `python production/record.py --film "path to MP4"` to check one complete file against all three Keeper prints or the duet. Re-encoding changes the file digest. The separate Island short is outside this manifest.

The original Aurora capture path is unchanged. Only a studio checkout with the source files, FFmpeg and ffprobe can use `--capture` followed by the studio root. It writes fresh evidence under `run/production`. Start with that directory absent.

Each Starlight reel hash covers one complete silent MP4. Packet hashes cover the encoded payloads in demux order, omitting the MP4 container. The screening report includes automated differences between adjacent frames. Editorial review used selected listening and viewing passes. The records cannot establish authorship or substitute for an audience screening.

</details>

[See the artwork](ART.md) · [Play the paper duet](ISLAND.md) · [Check the evidence](../CHECKS.md)
