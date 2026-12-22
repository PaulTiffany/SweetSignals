# One conversation, three clocks

[Production manifest](manifest.json) · [Fifteen cues](cues.csv) · [Verified reel signatures](reels.json) · [Screening record](check.json)

The Aurora edition of *The Keeper of Sweet Street* has 33,680 frames at 25 frames per second. The first 490 frames belong to the prologue. Six accepted recordings and the intervening sound design then carry the story. The feature retained the compressed stereo soundtrack of the earlier Keeper print. The standalone second song uses its own encode. The two feature audio hashes match. The original music and moving images stay with the production.

## Trace a light

1. The [dialogue table](https://github.com/pratyushasharma/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv) supplies REC sw061b001_7071. We chose the first eligible nonoverlapping triple in sorted recording and onset order. Its local labels are 2, 3 and 2. [Timing record](../results/signal.json).
2. Within each coda, divide cumulative inter-click intervals by their sum. The animation multiplies those phases by the reported duration and adds the relative onset. It stretches the entire exchange by 4.86 and adds 169.94 seconds within the duet, which starts at 190.92 in the film.
3. The first pulse lies in frame 9021 at 06:00.86. The final pulse lands at 06:24.081. Frame numbers start at zero. These are timing targets from the animation code. Camera visibility and brightness vary.
4. The edible pattern maps each phase to 6 + 28 × phase mm on each side. The optical press instead uses fixed positions and maps the first call to thickness. [Build both](../workshop/README.md).

The butterfly Celeste carries the high answering voice. Around 06:52.60 her wings unfold into the orchestra. The calf appears under that light at 07:05.84. The score stays intact. The lights represent timing alone, with no recorded or imitated whale sound added.

## Verify

Run **python production/record.py** to regenerate the cue comparison and check the supplied metadata. Add **--film "path to MP4"** to compare a local print byte for byte. A different encode will have a different digest. Only a studio checkout with the original media, FFmpeg and ffprobe can run **--capture** with the studio root as argument. It writes fresh evidence to run/production.

The record documents the six selected sources, chapters, outputs and a selection of scripts and shader signatures. It cannot recreate the private media or prove authorship. Reel hashes cover coded picture slices. The screening report records automated checks, including differences between adjacent frames. Editorial review used selected listening and viewing passes. No claim of a complete real-time audience screening.
