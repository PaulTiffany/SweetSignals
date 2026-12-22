# First experiment: Galileo's rolling ball

**Does a ball roll at a steady speed, or does it pick up speed as it goes downhill?**

About 400 years ago, Galileo studied a ball rolling down a slope. In his book *Two New Sciences* (1638), he described how he used a water clock to time the ball. A gentle slope made the ball move slowly enough to measure.

## 1. Read Galileo's numbers

These numbers come from Galileo's notes, as read by a historian. They show how far the ball had gone at each tick of time. Each tick has the same length.

| Time (ticks) | Distance (points) |
| ---: | ---: |
| 1 | 33 |
| 2 | 130 |
| 3 | 298 |
| 4 | 526 |
| 5 | 824 |
| 6 | 1192 |
| 7 | 1620 |
| 8 | 2104 |

Think about two ideas:

- If the ball moves at a steady speed, it goes twice as far in twice the time.
- If its speed grows at a steady rate from rest, it goes four times as far in twice the time.

Which idea fits the numbers better? Try to guess before running the test.

The [data file](galileo.csv) holds the same numbers as the table. See the source notes below for where they came from.

## 2. Let the computer compare the ideas

The computer makes a set of predictions for each idea. It checks how far each prediction is from the recorded numbers. It reports root-mean-square error (RMSE), a measure of the size of the differences that gives larger misses more weight. Smaller is better.

Follow the [first lesson](../../guides/WALKTHROUGH.md) to run the test. Leave the distances box empty to use Galileo's data. You do not need to write code, pay for data, or install any extra tools.

The computer may finish its work even if the results go against your guess. That is fine. A good fit does not prove an idea is true in every case.

## 3. Optional: perform the experiment yourself

You need a light ball, a stiff board, a few books, a ruler or tape measure, and a phone camera.

Work on the floor or a low, firm surface. Keep people, pets and things that can break out of the way. Put a soft stop at the end of the ramp. Do not use stairs, balconies, glass balls or heavy objects.

1. Use the books to raise one end of the board a little. Make sure it cannot slip. Mark where the ball will start. Put the ruler next to the ball's path.
2. Set your phone where it can see the whole path and the ruler. Keep the camera still. Start filming and let the ball go without a push.
3. Try a few more times. Keep the ramp the same. Save all your trials, even ones that did not go well.
4. Pick a trial before looking at the test results. Write down why you picked it.
5. Play back the video. Find the moment the ball starts. Measure how far it has gone at equal times after that moment, such as 0.25, 0.50, 0.75 and 1.00 seconds. Use the same point on the ball each time. Stop before the ball hits the soft stop.
6. Write down at least four distances in centimetres. If you cannot see or measure the ball well enough, try a slower ramp or a video player with better time controls. Do not make up numbers.
7. Go to your copy of Phone Science. Start the same test again. Enter your distances, with a comma between each number. Enter the time between readings in seconds (from 0.001 to 10).

Which idea fits your own numbers better? If neither fits well, check how you measured time, placed the camera, and let the ball go. Keep the results. Do not change the numbers to fit your guess.

This is your own version of the experiment. It is not an exact copy of Galileo's tools. The computer can study your numbers, but it cannot check how you took them. Keep notes on your setup. Do not post private videos or personal details on GitHub.

## Sources and historical boundaries

These notes give the details for anyone who wants to check our sources. You do not need to read them to try the lesson.

The eight cumulative distances are attributed to manuscript Gal. 72, folio 107 verso (Biblioteca Nazionale Centrale, Florence), as interpreted by Stillman Drake and reproduced in George Johnson's *The Ten Most Beautiful Experiments* (2008). The final entry 2104 is the corrected value; 2123 is also reported as the earlier inscription. We use 2104. We have not independently transcribed the manuscript image or recovered every apparatus detail. The historical distance unit is the *punto* (plural *punti*); no conversion to modern units is assumed.

The [analysis code](experiment.py) fits two zero-intercept, one-parameter models, distance = constant × time and distance = constant × time², to the same observations. It reports root-mean-square error on those data, not independent predictive performance. The constant-acceleration model assumes release from rest. Neither model is taken as universally true.

- [Galileo's notes on motion — digital manuscript project](https://www.mpiwg-berlin.mpg.de/texts/Galileo.Nuncius.html), Max Planck Institute for the History of Science and partners.
- [George Johnson, The Ten Most Beautiful Experiments](https://penguinrandomhousesecondaryeducation.com/book/?isbn=9780307268662), published excerpt, Galileo chapter: source for the numerical transcription and correction.
- [Rice University, Galileo's Inclined Plane Experiment](https://galileo.library.rice.edu/lib/student_work/experiment95/inclined_plane.html), 1995: physical replication of the rolling ball and water-clock procedure.
- [Museo Galileo, inclined plane](https://catalogue.museogalileo.it/object/InclinedPlane.html): a later teaching instrument, not Galileo's verified original apparatus.

We attribute the historical numbers to their sources. We do not redistribute manuscript images or copyrighted modern text. The [software checks](test_experiment.py) document the mechanical tests.
