"""Prepare a small, explicit Jekyll source tree. Run at the repository root."""
import csv
import hashlib
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / '_pages'
MEDIA = [
    "bench.html", "workshop/mark.html", "output/pdf/Fifteen-Lanterns.pdf",
    "production/art/lanterns.svg", "production/art/ribbons.svg",
    "production/captions/starlight.en.srt", "production/captions/starlight.en.vtt",
    "production/starlight-cues.csv"
]
STILLS = ["shore", "tea", "wings", "round", "table", "vigil", "afternoon", "island"]

def prepare():
    if OUT.exists():
        raise SystemExit("Choose a clean checkout or move the existing _pages directory before preparing a new build.")
    feature = json.loads((ROOT/"production/starlight.json").read_bytes())
    captions = json.loads((ROOT/"production/captions/checks.json").read_bytes())
    assert captions['sha256'] == feature['feature']['sha256']
    for name, sha in captions['caption_sha256'].items():
        assert hashlib.sha256((ROOT/"production/captions"/("starlight.en"+Path(name).suffix)).read_bytes()).hexdigest() == sha
    chapters = []
    for still, row in zip(STILLS,feature["chapters"],strict=True):
        assert (ROOT/f"site/assets/stills/{still}.webp").exists()
        sec = row["start_frame"] // 50
        chapters.append(dict(name=row["name"], t=sec, stamp=f'{sec//60:02}:{sec%60:02}', image=still))
    with (ROOT/"production/starlight-cues.csv").open(encoding="utf-8",newline="") as f:
        attacks = [float(row['relative_source_s']) for row in csv.DictReader(f)]
    assert len(attacks)==15 and attacks==sorted(attacks) and attacks[0]==0
    shutil.copytree(ROOT/'site',OUT)
    for src in MEDIA:
        target = OUT / src
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(ROOT/src,target)
    data = OUT / '_data'
    data.mkdir(exist_ok=True)
    (data/'score.json').write_text(json.dumps(dict(chapters=chapters, clicks=attacks)),encoding='utf-8')
    print("Staged eight chapters, fifteen clicks and both caption files.")

if __name__ == "__main__":
    prepare()
