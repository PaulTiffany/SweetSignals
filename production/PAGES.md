[Sweet Signals](../README.md)  /  [The musical](README.md)  /  GitHub Pages

# Five taps each

[Watch the film](https://youtu.be/PmjWF7YV84Y) · [Hear the fifteen lights](https://paultiffany.github.io/SweetSignals/#whales) · [Play the duet](https://paultiffany.github.io/SweetSignals/#duet)

Give Cinnamon five evenly spaced taps. Ask Vanilla to wait until the very last moment to squeeze in the last four. Play it back. At five seconds, look as far left and right as you can.

The two outer lights always come on together. The rest of the music belongs to the two of you.

## How the ribbons meet

Each player’s first tap goes at 0 and last tap at 1. The three in between keep their relative timing. The ribbons slide in opposite directions. A hole at *x* on Cinnamon’s ribbon and a hole at *y* on Vanilla’s cross at **(x + y) / 2** of the way through the piece. Their meeting place is **(1 + x − y) / 2** of the way across the window.

Put in (0, 1) and (1, 0). Both pairs meet halfway through the ten seconds, one at each end. There are 25 pairs in all. Some sound at the same instant. Try the [paper version](ISLAND.md) against a window.

The [instrument](../site/assets/signal.js) uses a browser clock and synthesized notes. Tap times stay in memory on that page. **Start over** clears them. Keyboard players can tab to Cinnamon and use the space bar. Focus passes to Vanilla and then to the play button. Reduced motion keeps the ribbons still while the points of contact light up.

## What comes from the film

- The [night sky and bears](../site/assets/night.webp) are a new rendering for this page. The [poster](../site/assets/poster.jpg) is a smaller copy of the Starlight cover. The [chapter images](../site/assets/stills/) are frames from the feature.
- The [chapter record](starlight.json) counts frames at 50 fps. Links round down to the preceding whole second so the first note survives the jump. The English [SRT](captions/starlight.en.srt) and [WebVTT](captions/starlight.en.vtt) tracks each contain 250 cues. The [caption record](captions/checks.json) ties them to the local master.
- The [fifteen timings](starlight-cues.csv) come from [published sperm whale observations](../results/SS-03/README.md). The listening buttons play pitched tones at the original spacing or 4.86 times slower. The pitches are our invention. No field recording plays here.
- The [programme](../site/index.html) loads the YouTube player only when a visitor chooses a scene. With JavaScript off, links go straight to YouTube. The paper ribbons, captions, data and [recipe](../output/pdf/Fifteen-Lanterns.pdf) work either way.

## Rebuild the programme

From a clean checkout with Python 3.12 or 3.13 and Jekyll 3.10 on the path, run these commands at the repository root. A standard checkout suffices for the site. The [research replay](../REPLAY.md) also needs the pinned upstream data.

~~~sh
python production/record.py
python production/pages.py
jekyll build --source _pages --destination _site --safe
python production/check_site.py _site
python -m http.server 8000 --bind 127.0.0.1 --directory _site
~~~

Open [the local preview](http://127.0.0.1:8000/). The preview serves the project at the root. The canonical address and sharing image point to the public site.

[Staging](pages.py) checks the caption signatures, generates the chapter and click data, and copies [the site](../site/) plus a short list of public files into `_pages`. It stops if that directory already exists. Use a fresh checkout for a clean rebuild. Keep private media outside the site directory.

The [Pages workflow](../.github/workflows/jekyll-gh-pages.yml) runs on pushes to main or by hand. [Post-build checks](check_site.py) verify the chapter links, click times, in-page destinations, image dimensions and linked files before the workflow sends `_site` to Pages.

For a release check, open a chapter and close it with Escape. Play both speeds, then try the duet with keyboard and touch. Check the narrowest layout, reduced motion, the direct YouTube links with scripting off, and both caption downloads.

[Live programme](https://paultiffany.github.io/SweetSignals/) · [Deployment history](https://github.com/PaulTiffany/SweetSignals/actions/workflows/jekyll-gh-pages.yml) · [Credits and reuse](../NOTICE.md)
