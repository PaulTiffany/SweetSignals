"""Check the deployed shape, links, clip targets and live-art inputs without network access."""
import csv
import json
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = 'https://paultiffany.github.io/SweetSignals/'
FILM = 'https://youtu.be/PmjWF7YV84Y'

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.files = set()
        self.targets = set()
        self.times = []
        self.clicks = None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if 'id' in attr:
            assert attr['id'] not in self.ids, attr['id']
            self.ids.add(attr['id'])
        if 'data-times' in attr:
            self.clicks = json.loads(attr['data-times'])
        if 'data-watch' in attr:
            t = int(attr['data-watch'])
            assert attr['href'] in ([FILM, FILM+'?t=0'] if t == 0 else [FILM+'?t='+str(t)])
            self.times.append(t)
        if tag == 'img':
            assert 'alt' in attr and 'width' in attr and 'height' in attr
        for key in ('href','src'):
            if not attr.get(key):
                continue
            url = urlsplit(attr[key])
            if url.netloc:
                assert url.scheme=='https'
                continue
            if url.path:
                assert not url.path.startswith('/'), url
                self.files.add(unquote(url.path))
            elif url.fragment:
                self.targets.add(url.fragment)

def check(base):
    raw = (base / 'index.html').read_text(encoding='utf-8')
    assert '{{' not in raw and '{%' not in raw
    assert PUBLIC+'assets/poster.jpg' in raw and 'href="'+PUBLIC+'"' in raw
    page=Page()
    page.feed(raw)
    assert page.targets <= page.ids, page.targets-page.ids
    assert len(page.ids)>15
    for f in page.files | {'assets/type/roman.ttf','assets/type/italic.ttf','assets/type/OFL.txt'}:
        assert (base/f).is_file() and (base/f).stat().st_size, f
    chapters = json.loads((ROOT/'production/starlight.json').read_bytes())['chapters']
    assert page.times[1:9] == [row['start_frame']//50 for row in chapters]
    with (ROOT/'production/starlight-cues.csv').open(encoding='utf-8') as f:
        assert page.clicks == [float(r['relative_source_s']) for r in csv.DictReader(f)]
    for f in page.files:
        source = ROOT / f
        if source.is_file():
            assert source.read_bytes() == (base / f).read_bytes(), f
    assert not any(base.rglob('*.mp4')) and not (base/'scratch').exists()
    print('Checked the rendered programme, eight chapter links, 15 events and',len(page.files),'linked files.')

if __name__=='__main__':
    check(Path(sys.argv[1]))
