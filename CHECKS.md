[Sweet Signals](README.md)  /  Verification

# What has actually been tried?

**The camera has seen a manufactured flash. It has yet to see a hole open in sugar.** That distinction runs through the project. Here is the evidence behind each claim and where the next test begins.

## An exchange in the water

The [plan](experiments/SS-03.md) dates to commit [bf7cd5b](https://github.com/PaulTiffany/SweetSignals/commit/bf7cd5b). In the first run, the checker rejected eight valid single clicks. Removing them would have put calls next to each other that weren’t neighbors in the recording. We kept the rows in order and corrected the check.

[Failed run](results/SS-03/preflight/manifest.json) · [Repair](results/SS-03/preflight/repair.md) · [Completed calculation](results/SS-03/manifest.json)

The calculation at [58ea73e](https://github.com/PaulTiffany/SweetSignals/commit/58ea73e) read 500,380 bytes from the [pinned input](experiments/inputs.json). The [numerical checks](results/SS-03/validation_summary.json) cover the model fit, train and test separation, and agreement with the earlier scores. For the scientific comparison, see [what happened when an older call took the neighbor’s place](results/SS-03/README.md#which-b-would-you-keep).

## Fresh checkout receipts

On 21 December 2026 the production computer fetched two recursive clones from GitHub. Each clone obtained the upstream observations separately. Both produced the same [results.json](results/SS-03/results.json) using Python 3.13.4 and NumPy 2.1.3 on Windows.

- **[First replay · 9b42167](results/SS-03/replays/9b42167/manifest.json)** reproduced the numerical file without the studio input cache.
- **[Second replay · fd1ce96](results/SS-03/replays/fd1ce96/manifest.json)** also reproduced all three tool meshes, settings, geometry report and synthetic optical test report byte for byte. [Build revision](https://github.com/PaulTiffany/SweetSignals/commit/fd1ce966f565d621b46801de4ba2872d7871785d).

These two runs check reproducibility on one machine. They add no new observations. The project AI ran the local checks. It has not run the optional hosted workflow or obtained independent review.

<details>
<summary>Reassemble either archived evidence bundle</summary>

Copy one replay folder to a fresh temporary directory. Keep its manifest, validation record and checksum list. Add the unchanged [results.json](results/SS-03/results.json) and [summary.md](results/SS-03/summary.md). The two shared files are stored once.

From that directory, run `sha256sum -c SHA256SUMS` where available. All four entries should match. The results file has SHA-256

~~~text
2d093768dce3764804a28e187e2c8eeba9c6ba0b6cc83ec8dc886885ef277b7c
~~~

For a new run, compare the scores as described in the [replay guide](REPLAY.md). The new manifest will record a different time.

</details>

## Picture and music

**Starlight.** The [current record](production/starlight.json) counts 74,560 frames and eight chapters. The painted movement replaces an interval of picture between two keyframes. The studio compared all compressed audio packets and all picture packets outside that interval before and after assembly. The [public checker](production/record.py) verifies the two editions’ cue sheets, the illustrated preview and still, the 23 reel intervals and chapter arithmetic. Full playback checks require the local print.

**Earlier editions.** The [studio capture](production/manifest.json) read six master recordings and three MP4s. It compared the compressed audio streams, regenerated the fifteen cue targets and recorded chapter boundaries. The [public check](production/README.md#check-a-print) works without the private media. A matching cue time tells you when to look. The camera can still be looking elsewhere.

**The short.** The [paper score](production/ISLAND.md) uses two rows from the same timing record. The [drawing script](production/ribbons.py) checks the two opposite lights at the midpoint, recovers both rhythms from the 25 positions and times, and verifies that the 625-pair round halves the variance. That is a calculation on ideal points. The paper masks and the imagined sugar mechanism have yet to be tested physically.

## In the kitchen and at the bench

**Pattern.** All three [A4 pages](output/pdf/Fifteen-Lanterns.pdf) were rendered with Poppler and visually inspected. Measure the printed 50 mm bar. The [dessert](workshop/README.md) awaits a kitchen trial.

**Press.** The generator rereads the three binary meshes, checks paired edges and signed volume, and evaluates the gaps at every grid sample and target center with one plate reflected. The [geometry report](workshop/plates/geometry.json) leaves physical fit, flatness, sticking and release open.

**Camera.** The [synthetic film](workshop/VIDEO.md#reproduce-the-software-check) contains nonuniform frame times, a flash and one missing event. The [saved output](workshop/fixture.json) recovered the other thirteen. The roster tests cover ideal linear gradients, incorrect order, missing trials and nonfinite data. The browser checks used desktop software.

**Next observation.** A real trial needs the complete roster, including rejects, plus section photographs, calibration, uncertainty, permitted footage and a fresh [review record](docs/templates/RECEIPT.md). No synthetic trial belongs in that roster.

[Replay the study](REPLAY.md) · [Read the plans](experiments/README.md) · [Check attribution](NOTICE.md)
