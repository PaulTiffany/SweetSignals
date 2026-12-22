# A score you can see

The [cover](art/sweet-signals.svg) reads the fifteen target times from [cues.csv](cues.csv). The horizontal position of each star encodes time since the first click. The vertical curve is decorative. Gold, rose and gold identify the three successive groups. On viewers that support SVG animation each point brightens at the film's timing, with an extra pause between repeats. The star positions remain readable in a still image.

The [illustrated plates](art/lanterns.svg) put each coda's five internal coordinates on both wings. The outer two anchor the interval at 6 and 34 mm from center. These are drawings of a proposed dessert. The [press section](art/cross-section.svg) shows one wing through its central cut with the vertical scale exaggerated. The [uncertainty plot](art/rhythm.svg) reads the two contrasts and intervals from [the exploratory study](../results/SS-03/results.json).

## The silent preview

[Four passages from Aurora](art/aurora.webp) are joined in story order. These are edited excerpts. The two clock times on either side of a cut are not consecutive moments in the original film. A still of Celeste is provided for reduced motion. The scene behind the final disclosure is a spoiler.

| First source frame | Start | Preview length | Subject |
| ---: | ---: | ---: | --- |
| 8,354 | 05:34.16 | 2.64 s | The keeper in the ball |
| 9,030 | 06:01.20 | 2.56 s | A pulse crosses the water |
| 10,276 | 06:51.04 | 3.68 s | Celeste opens her wings |
| 10,674 | 07:06.96 | 3.12 s | Light reaches the calf |

The 25 fps source was sampled every second frame, keeping its playback speed. FFmpeg encoded 150 frames at 12.5 fps into a silent 824 × 412 animated WebP. The [invitation](art/invite.webp) and [reply](art/reply.webp) use frames 11,761 and 12,290 at 760 × 380. The two 1000 × 500 stills use source frames [10,732](art/celeste.webp) and [33,052](art/supper.webp), counted from zero. All images and the clip are covered by the [project credit and license](../NOTICE.md). The public record excludes the full-length prints, sound recordings and production drafts.

## Regenerate the vector figures

Run [illustrate.py](illustrate.py) from the repository root with a directory containing the two Fraunces files below. Tested with Python 3.13.4 and FontTools 4.56.0. The script uses local evidence and converts the title letters to outlines. The other labels use system fonts. It never reads the film files.

~~~sh
python production/illustrate.py path-to-font-directory
~~~

Use [Fraunces from Google Fonts](https://github.com/google/fonts/tree/main/ofl/fraunces). Check each file with **git hash-object --no-filters**. The input names below are local aliases for the upright and italic variable fonts. The [upstream license](https://github.com/google/fonts/blob/main/ofl/fraunces/OFL.txt) covers those files.

| Local name | Git blob ID |
| --- | --- |
| roman.ttf | 8210f9488d3c732359a9292dd09aca3f2bae830e |
| italic.ttf | 2ddf59a11b89a3d6b2816ea6ae7965026c08143a |
