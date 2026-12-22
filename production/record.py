"""Private media stays on the maker's machine. Compare local signatures with the published manifest."""
import argparse, csv, json, hashlib, subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
FULL='The Keeper of Sweet Street - Aurora.mp4'
OLD='The Sugar Singularity - The Keeper of Sweet Street.mp4'
EXCERPT='A Billion Miles from a Hug - Aurora.mp4'
songs=['One Eleven Sweet Street','A Billion Miles from a Hug (Chorus Voice)',
       'Sugar to the Power of Sugar (Round Dance)','The Crystal Ball',
       'O Holy Night (Liquid Starlight)','An Infinite Afternoon']
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def probe(p):
    return json.loads(subprocess.check_output(['ffprobe','-v','error','-show_chapters','-show_streams','-of','json',str(p)]))
def require(ok,what):
    if not ok:raise ValueError(what)
def signature(path):
    return subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a:0','-c','copy','-f','hash','-hash','sha256','pipe:1']).decode().strip().split('=')[1]
def record(p):
    data=probe(p)
    v,a=data['streams'][:2]
    return dict(file=p.name,bytes=p.stat().st_size,sha256=digest(p),frames=int(v['nb_frames']),fps=v['avg_frame_rate'],
                pixels=[v['width'],v['height']],picture=v['codec_name'],audio=a['codec_name'],
                channels=a['channels'],rate=int(a['sample_rate']),compressed_audio_sha256=signature(p))
def cues(rate=25):
    path=ROOT/'results/signal.json'
    calls=json.loads(path.read_bytes())['dialogue']
    out=[]
    for group,c in enumerate(calls):
        for slot,phase in enumerate(c['phase']):
            elapsed=c['onset']-calls[0]['onset']+c['duration']*phase
            duet=169.94+elapsed*4.86
            movie=190.92+duet
            out.append([group+1,c['label'],slot+1,*[f"{v:.6f}" for v in (elapsed,duet,movie)],int(movie*rate)])
    return out
def cue_file(rate=25):
    import io
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    w.writerow(['call','local_label','click','relative_source_s','duet_s','feature_s','nearest_frame_center_zero_based'])
    w.writerows(cues(rate))
    return buf.getvalue().encode()
def capture(base):
    full,old,clip=[record(base/n) for n in (FULL,OLD,EXCERPT)]
    require(full['compressed_audio_sha256']==old['compressed_audio_sha256'],'audio mismatch')
    data=probe(base/FULL)
    chapters=[dict(name=x['tags']['title'],start_frame=round(float(x['start_time'])*25),end_exclusive=round(float(x['end_time'])*25)) for x in data['chapters']]
    masters=[]
    for j,n in enumerate(songs,1):
        path=base/'suno'/(n+'.mp3')
        masters.append(dict(movement=j,file=path.name,sha256=digest(path),bytes=path.stat().st_size,
                            duration_s=float(probe(path)['streams'][0]['duration'])))
    files=['aurora/'+n for n in ('soloist.py','duet.py','layers.py','winter.glsl','satin.glsl','printfilm.py','make.py','finish_print.py','reels.py')]
    files+=['musical/tracks.py','opus/sheet.py','opus/sound.py','opus/finish.py','aurora/check.json','aurora/reels.json']
    return dict(edition="Aurora",feature=full,previous=old,duet=clip,chapters=chapters,masters=masters,
                selected_local_files={n:digest(base/n) for n in files},signal_sha256=digest(ROOT/'results/signal.json'),
                timing_sha256=hashlib.sha256(cue_file()).hexdigest())
def main():
    args=argparse.ArgumentParser()
    args.add_argument('--capture',type=Path,help="studio root, write NEW evidence under run/production")
    args.add_argument('--film',type=Path,help='compare an MP4 with Starlight, Aurora, the earlier feature or the duet')
    opts=args.parse_args()
    if opts.capture:
        r=capture(opts.capture)
        out=ROOT/'run/production'
        out.mkdir(exist_ok=False,parents=True)
        (out/'manifest.json').write_bytes((json.dumps(r,indent=2,ensure_ascii=False)+'\n').encode())
        (out/'cues.csv').write_bytes(cue_file())
        return
    m=json.loads((HERE/'manifest.json').read_bytes())
    require(digest(ROOT/'results/signal.json')==m['signal_sha256'],'signal')
    require(cue_file()==(HERE/'cues.csv').read_bytes() and digest(HERE/'cues.csv')==m['timing_sha256'],'timing')
    require(m['feature']['compressed_audio_sha256']==m['previous']['compressed_audio_sha256'],'soundtrack')
    clips=m['chapters']
    require(len(clips)==7 and clips[0]['start_frame']==0 and clips[2]['start_frame']==4773,'chapters')
    require(all(x['end_exclusive']==y['start_frame'] for x,y in zip(clips,clips[1:])) and clips[-1]['end_exclusive']==m['feature']['frames'],'coverage')
    for name in ('check.json','reels.json'):
        require(digest(HERE/name)==m['selected_local_files']['aurora/'+name],name)
    s=json.loads((HERE/'starlight.json').read_bytes())
    require(cue_file(50)==(HERE/'starlight-cues.csv').read_bytes(),'Starlight cues')
    require(s['master_sha256']==[x['sha256'] for x in m['masters']],'Starlight sources')
    require(set(s['public_files'])=={'starlight-cues.csv','art/vigil.webp','art/bethlehem.webp'},'Starlight assets')
    for file,value in s['public_files'].items():
        require(digest(HERE/file)==value,file)
    plays=s['chapters']
    require(len(plays)==8 and [c['start_frame'] for c in plays]==[2*c['start_frame'] for c in clips]+[67360],'Starlight starts')
    require(all(x['end_exclusive']==y['start_frame'] for x,y in zip(plays,plays[1:])) and plays[-1]['end_exclusive']==s['feature']['frames']==74560,'Starlight continuity')
    require(s['feature']['fps']=='50/1' and s['screening']['samplesPerChannel']==74560*960,'Starlight timing')
    require(s['painted_section']==[42500,56300] and s['screening']['decoded']==74560,'Vigil')
    require([c['name'] for c in plays]==[c['name'] for c in clips]+['Once Around the Island'],'Chapter titles')
    require([c['chapter'] for c in s['screening']['chapters']]==[c['name'] for c in plays],'Sound chapters')
    binding=s['packet_comparison']
    require(binding['audioPacketSHA256']==s['feature']['compressed_audio_sha256'],'Audio packets')
    require(binding['paintedSection']==s['painted_section'] and binding['originalFramesRetained']==60760,'Picture packets')
    ranges=[r[1:3] for r in binding['paintedReels']]
    require(ranges==[[f,f+600] for f in range(42500,56300,600)],'Illustrated reels')
    print('Timing reconstruction, published signatures and chapter continuity passed.')
    if opts.film:
        h=digest(opts.film)
        catalogue=[m[k] for k in ('feature','previous','duet')]+[s['feature']]
        title=next((entry['file'] for entry in catalogue if entry['sha256']==h),None)
        require(title is not None,'Unrecognized print')
        print('Verified',title)
if __name__=='__main__':main()
