# Proposed bench test · no observations yet

The proposed test would determine whether a static dissolution model is adequate to predict the order and relative timing of first through-holes in a real sample. Visible opening, taste perception and complete dissolution are distinct outcomes. This protocol concerns only opening. All samples are for optical measurement. No ingestion or animal exposure is involved.

## Before seeing a trial

Agree on a fabrication process with a suitably equipped confectionery lab. Measure the finished specimen's thickness map, including each web and a flat control. Record the actual material, composition, manufacture and conditioning history, dimensions, measurement method and uncertainty, and ambient conditions. Log departures from the drawing. No assumed values should be reported as measured.

Begin with a feasibility pilot. Include a constant-thickness flat control, single-window samples and opposing copies of each design. Repeat with the long axis reversed relative to the flow, randomizing order and allocating separate specimens across multiple batches. Report how many batches and coupons were actually available. Estimate variance and failure rates in the pilot before selecting sample size or registering a confirmatory test. The independent observation is a coupon, with batches as clusters. Windows on one coupon are paired.

## Record

Use a fixed, backlit camera looking normal to a sample with both faces exposed to water. Include a scale, timer and ID outside the outline. Record fluid temperature, volume, vessel, mount, flow direction, speed, uncertainty, and any concentration or bubble observations. Check the mount for edge obstruction. Keep immersion start observable. Complete immersion is the common time origin. Flag large delays between the first and last submerged points. Record the actual frame timestamps. A phone can vary frame rate.

Predefine the opening rule before scoring. One candidate is the first frame in a continuous 0.2 s interval with a water-filled through-path, verified in a second view if transparency makes a breakthrough ambiguous. Apply the same rule on both sides. Test on a known open reference and an intact flat control. If those cannot be distinguished optically, stop and record a failed measurement rather than using a brightness change as proof.

## Reduce

Use elapsed seconds. Left and right both run from the body toward the wing tips. For each wing the nominal x coordinates in mm are 6, 13, 20, 27 and 34 in absolute value. Reference readings at 11 and 31 mm come last, left pair first. Record misses, asymmetric wetting, cracking and merging separately. Never fill missed observations from the expected rhythm. A second scorer should mark times blind to the target. Keep raw clips, score sheets and a roster of all attempts. The optional [template](timestamps.csv) is blank.

Compare timing RMSE, order failures, and complete-trial fraction by orientation and batch. Fit no parameters to the held-out trials. Verify whether real mirrored opening times support the two model assumptions of constant local speed and comparable conditions at the upper and lower rows. If edge erosion destroys the wells first, redesign rather than excluding the failures.

This is a proposal for a future exploratory pilot. It has no human-approved prediction or success threshold.
