# From phone footage to a pilot report

[Return to build guide](README.md) · [Recording sheet](roster.csv) · [Offline calculator](../bench.html) · [Original pilot notes](../experiments/bench.md)

Record the coupon only. Exclude faces, conversations, private screens and location details. Keep video, timestamps and the marking page local. The marking page contains an actual video frame. The software does not upload anything.

## Before the first trial

Use a fixed support, a backlight with no visible flicker, locked focus and exposure, and a camera square to the whole coupon. Prefer landscape, at least 30 fps. Include a permanently opaque black patch and an unobstructed patch of light near the specimen and underwater. Avoid glare. Record at least a second before immersion. Keep the label of each physical side visible. The optical software rescales to 960 pixels wide and ignores rotation metadata. Make each 2.9 mm flat at least 12 pixels across after scaling. Reject drift over two pixels, bubbles covering a site or a moving mount. Do not update the positions mid-trial to get a desired answer.

Check a known through-hole and intact control. Use a second oblique view with a patterned background to distinguish visibility from an actual water-filled path. If observers cannot tell them apart, report an optical failure. A second person can score masked specimen IDs without seeing the target or first scorer. Keep both sets of observations and record any adjudication.

### Manual scoring

Use a player that shows frame presentation times. Record complete immersion as time zero. For every station identify the first frame of a continuous 0.20 s period with a visible through-path confirmed by the second view. Also retain the time of the previous intact frame. The event lies between those times. Subtract time zero once. Never infer seconds by dividing frame number by nominal frame rate in a variable-rate video.

Keep left and right in physical order from the body outward, even on a reversed trial. Use **L1 to L5, R1 to R5**, then the inner and outer left references, then the inner and outer right. Only the reference design needs the extra four times. Do not sort by opening order. Download and open **bench.html** locally for a single patterned coupon or complete the roster below.

## Assisted scoring on a computer

Use the [replay environment](../REPLAY.md), FFmpeg and ffprobe on PATH. Choose a clear frame near immersion before any openings. For example, if it is 1.4 seconds after the first frame, run the following in the repository root. Use the full path to a private clip if it is elsewhere.

~~~sh
python workshop/readfilm.py preview trial.mp4 1.4 marks.html --refs
~~~

Omit **--refs** for the ten-window or constant designs. Use a fresh destination. Open marks.html in a browser, zoom to see centers, then follow the labels. Click on each center. Mark the opaque tab for **blocked** and the unobstructed region for **clear**. Use Undo to correct errors. Enter the complete immersion timestamp relative to the first frame. This may differ from 1.4. Save points.json and supply its actual path.

~~~sh
python workshop/readfilm.py score trial.mp4 points.json run/P01
~~~

The source digest must match. The tool checks frame timestamps, decode count and geometry. It stops on gaps over 100 ms after immersion, overlapping sampling boxes or less than 40 gray levels of control contrast. It takes the median of a 5 × 5 box for each point. Each frame's blocked patch defines zero and clear patch defines one. A candidate needs a dark baseline for two frames and at least 0.20 s continuously at or above 0.70. Both thresholds are provisional. No fitting to the five target times.

- **trace.csv** contains elapsed time, normalized optical signals and both raw 8-bit references.
- **candidates.json** gives the last below-threshold time and first sustained bright frame, any return below threshold and the input digests. These times already have immersion subtracted. Review each event in the second view. The first crossing may be a bubble or thinning. Keep the optical estimate and your final observation separately.
- If no sustained event is visible, do not fill it from the target or the other wing. Preserve partial times and mark the coupon as failed, explaining the censoring or rejection. An early bright region, broken edge or uncertain origin can invalidate a trial.

## Reduce the pilot

Copy roster.csv to a private folder and keep its row order. Fill in the material, temperature in °C, recording ID, scorer code, zero timestamp and elapsed times in seconds. Leave unknown flow blank. Write **no** in failed for a completed coupon. For failed or stopped attempts write **yes**, give a reason and retain any measured times. Keep a separate roster per scorer. Document the chosen adjudication before calculating a combined result.

~~~sh
python workshop/pilot.py
python workshop/pilot.py --score filled.csv > pilot.json
~~~

The first command tests the reducer in memory. The second expects the 18-row roster. Do not use an output path that already holds a report. The reducer reports completion counts by batch, design and orientation, constant-control spread, individual wing errors, arithmetic and harmonic means and the reference correction. Nonpositive extrapolations are unavailable. Phase error is measured at the three interior positions in percentage points. Ties or reversals fail the order check. An endpoint reversal scores 100 points. Group results average per-coupon errors over the **available** method results, so inspect the denominators. They are descriptive. Do not treat windows as independent samples or present conditional accuracy without the failed trials.

## Reproduce the software check

~~~sh
python workshop/test_film.py run/synthetic
~~~

The [test](test_film.py) generates a 70-frame FFV1 movie with unequal frame durations, thirteen programmed openings, one missing opening, a one-frame flash and changing illumination. It also tests an already bright region and a wrong recording. The [saved check](fixture.json) shows the thirteen recovered times matched the encoded onset frames. This checks the timestamp and scoring implementation only. There is no physical sugar footage in these results. A Chromium check at widths 320, 360 and 1080 found no page overflow. The 1080-pixel check clicked all sixteen centers and recovered the exact point list, timestamp and file digest. No physical phone or accessibility study has been conducted.
