[Sweet Signals](../README.md)  /  [The musical](README.md)  /  Artwork

# A score you can see

![Fifteen lights rise over the lighthouse in three groups. There is a long empty stretch between the first two groups.](art/sweet-signals.svg)

Find the widest gap between the lights. The first whale has finished. The next has yet to begin. That bit of empty sky lasts **1.673 seconds** in the timing record, or **8.13 seconds** in the feature.

The [cover](art/sweet-signals.svg) reads the fifteen target times from [cues.csv](cues.csv). The horizontal position of each star encodes time since the first click. The vertical curve is decorative. Gold, rose and gold identify the three successive groups. On viewers that support SVG animation each point brightens at the film's timing, with an extra pause between repeats. The star positions remain readable in a still image.

## What to measure

The [illustrated plates](art/lanterns.svg) put each coda's five internal coordinates on both wings. The outer two anchor the interval at 6 and 34 mm from center. These are drawings of a proposed dessert. The [press section](art/cross-section.svg) shows one wing through its central cut with the vertical scale exaggerated. The [uncertainty plot](art/rhythm.svg) reads the two contrasts and intervals from [the exploratory study](../results/SS-03/results.json).

The [paper duet](ISLAND.md) takes a different liberty. It gives both calls the same length. Time runs down the [new score](art/duet.svg) and position runs across it. The two circled points share one instant.

## The silent preview

<p align="center"><img src="art/invite.webp" alt="The bears invite the star to supper." width="49%"> <img src="art/reply.webp" alt="The keeper asks who will mind the light." width="49%"></p>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="art/celeste.webp">
  <img src="art/aurora.webp" width="100%" alt="Two Sugar Bears see the lighthouse keeper in a crystal ball. A calf sends a pulse of light. Celeste opens her sugar-glass wings, and their reflection fills the sky behind the calf.">
</picture>

<sub><em>The Keeper of Sweet Street</em> · Aurora edition · Christmas 2026 · 12-second silent preview · <a href="art/celeste.webp">Still frame</a></sub>

[Four passages from Aurora](art/aurora.webp) are joined in story order. These are edited excerpts. The two clock times on either side of a cut are not consecutive moments in the original film. A still of Celeste is provided for reduced motion. The scene behind the final disclosure is a spoiler.

1. **The keeper in the ball** · 2.64 s from frame 8,354 at 05:34.16.
2. **A pulse crosses the water** · 2.56 s from frame 9,030 at 06:01.20.
3. **Celeste opens her wings** · 3.68 s from frame 10,276 at 06:51.04.
4. **Light reaches the calf** · 3.12 s from frame 10,674 at 07:06.96.

Try the [third-click calculation](README.md#find-the-third-click). On the preview clock the four cuts begin at **0**, **2.64**, **5.20** and **8.88** seconds.

The 25 fps source was sampled every second frame, keeping its playback speed. FFmpeg encoded 150 frames at 12.5 fps into a silent 824 × 412 animated WebP. The [invitation](art/invite.webp) and [reply](art/reply.webp) use frames 11,761 and 12,290 at 760 × 380. The two 1000 × 500 stills use source frames [10,732](art/celeste.webp) and [33,052](art/supper.webp), counted from zero. All images and the clip are covered by the [project credit and license](../NOTICE.md). The public record excludes the full-length prints, sound recordings and production drafts.

## The painted preview

[The vigil](art/vigil.webp) collects three equal passages from Starlight. Each lasts 3.6 seconds. At 50 fps, use 180 source frames, keeping one in four. The source counts start at zero.

| First frame | Film time | Passage |
| ---: | ---: | :--- |
| 42,526 | 14:10.52 | The watch changes from the miniature set to painted paper. |
| 45,568 | 15:11.36 | The Holy Family, with a lamb on either side of the manger. |
| 50,710 | 16:54.20 | The bears bow together. |

The silent WebP contains 135 frames at 80 milliseconds each, 736 × 368 pixels. [The still](art/bethlehem.webp) comes from frame 45,638 at 15:12.76. [Read the painted score](VIGIL.md) for the music behind the cuts.

## Regenerate the vector figures

For the duet and paper pattern, use `python production/ribbons.py`. It needs only Python and the saved [phases](../results/signal.json). Both drawing scripts replace their own SVGs, so work in a copy if you are comparing editions.

For the four original figures, run [illustrate.py](illustrate.py) from the repository root with a directory containing the two Fraunces files below. Tested with Python 3.13.4 and FontTools 4.56.0. The script uses local evidence and converts the title letters to outlines. The other labels use system fonts. It never reads the film files.

~~~sh
python production/illustrate.py site/assets/type
~~~

The [bundled files](../site/assets/type/) come from [Fraunces on Google Fonts](https://github.com/google/fonts/tree/main/ofl/fraunces). Check each file with **git hash-object --no-filters**. The input names below are local aliases for the upright and italic variable fonts. The [upstream license](https://github.com/google/fonts/blob/main/ofl/fraunces/OFL.txt) covers those files.

- `roman.ttf` · `8210f9488d3c732359a9292dd09aca3f2bae830e`
- `italic.ttf` · `2ddf59a11b89a3d6b2816ea6ae7965026c08143a`

[Return to the scene](README.md) · [Rights and attribution](../NOTICE.md)
