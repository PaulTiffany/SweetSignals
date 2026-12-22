"""Local-only optical candidate picker. Python 3.12+, NumPy, FFmpeg and ffprobe."""
import subprocess as sp, numpy as np, argparse, json, csv, base64, hashlib, math, sys
from pathlib import Path

WIDTH=960
KEYS=[f"{s}{k}" for s in 'LR' for k in range(1,6)]
REFS=[s+'ref_'+k for s in 'LR' for k in ('inner','outer')]
CONTROLS=['blocked','clear']
def check(ok,why):
    if not ok:raise ValueError(why)
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def frames(path):
    info=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
                 'stream=width,height:frame=best_effort_timestamp_time','-of','json',str(path)]))
    t=np.array([float(f['best_effort_timestamp_time']) for f in info['frames']])
    check(len(t)>1 and np.isfinite(t).all() and np.min(np.diff(t))>0,"timestamps")
    t-=t[0]
    st=info['streams'][0]
    h=round(WIDTH*st['height']/st['width'])
    check(20<=h<=2400,'unsupported aspect')
    cmd=['ffmpeg','-nostdin','-v','error','-xerror','-noautorotate','-i',str(path),'-map','0:v:0','-vf',f'scale={WIDTH}:{h},setsar=1']
    return t,h,cmd
def preview(path,at,out,refs):
    t,h,cmd=frames(path)
    i=int(np.argmin(abs(t-at)))
    cmd[-1]+=f",select=eq(n\\,{i})"
    png=sp.check_output(cmd+['-frames:v','1','-f','image2pipe','-vcodec','png','pipe:1'])
    check(png.startswith(b'\x89PNG'),'preview')
    template=Path(__file__).with_name('mark.html').read_text(encoding='utf8')
    data=dict(source=digest(path),keys=KEYS+(REFS if refs else [])+CONTROLS,
              preview_s=t[i],size=[WIDTH,h],start_s=None,points=[])
    html=template.replace('/*CONFIG*/null',json.dumps(data)).replace('FRAME_DATA',base64.b64encode(png).decode())
    with out.open('x',encoding='utf8') as f:f.write(html)
    print(f'Mark centers on frame {i} at {t[i]:.6f} s in {out}. Keep this file private.')

def crossing(t,v):
    # Refuse a left-censored event or start nearer than two frames to a bright sample.
    if len(v)<3 or np.any(v[:2]>=.70):return dict(status='no dark baseline')
    start=None
    for i,w in enumerate(v):
        if w<.70:
            start=None
            continue
        if start is None:start=i
        if t[i]-t[start]>=.20-1e-8:
            return dict(status='candidate',last_below_s=float(t[start-1]),first_above_s=float(t[start]),
                        confirmed_until_s=float(t[i]),returns_below=bool((v[i+1:]<.70).any()))
    return dict(status='no sustained crossing')

def score(path,config,out):
    check(not out.exists(),'supply a new output directory')
    cfg=json.loads(config.read_bytes())
    check(digest(path)==cfg['source'],'different clip')
    t,h,cmd=frames(path)
    names=cfg['keys']
    check(names in (KEYS+CONTROLS,KEYS+REFS+CONTROLS) and len(cfg['points'])==len(names),'point list')
    check(cfg['size']==[WIDTH,h],"image dimensions")
    pts=np.array(cfg['points'],dtype=float)
    check(pts.shape==(len(names),2) and np.isfinite(pts).all(),'coordinates')
    pts=np.rint(pts).astype(int)
    check(((pts>=2)&(pts<[WIDTH-2,h-2])).all(),'point near edge')
    check(all(max(abs(pts[j]-pt))>=5 for i,pt in enumerate(pts) for j in range(i)),'overlapping boxes')
    origin=cfg['start_s']
    check(isinstance(origin,(float,int)) and 0<=origin<t[-1]-.2,'immersion time')
    t=t-origin
    wet=t>=-1e-8
    check(np.diff(t[wet]).max()<=.100001,'more than 100 ms gap')
    values=[]
    with sp.Popen(cmd+['-fps_mode','passthrough','-f','rawvideo','-pix_fmt','gray','pipe:1'],stdout=sp.PIPE) as p:
        while True:
            raw=p.stdout.read(WIDTH*h)
            if not raw:break
            frame=np.frombuffer(raw,np.uint8).reshape(h,WIDTH)
            values.append([float(np.median(frame[y-2:y+3,x-2:x+3])) for x,y in pts])
    check(not p.returncode and len(values)==len(t),'timestamp and pixel counts differ')
    a=np.array(values)[wet]
    delta=a[:,-1]-a[:,-2]
    check(delta.min()>=40,'insufficient separation of controls')
    y=(a[:,:-2]-a[:,[-2]])/delta[:,None]
    events={n:crossing(t[wet],v) for n,v in zip(names[:-2],y.T)}
    out.mkdir(parents=True)
    with (out/'trace.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['elapsed_s']+names[:-2]+['blocked_8bit','clear_8bit'])
        w.writerows(np.c_[t[wet],y,a[:,-2:]])
    report=dict(interpretation='Optical candidates only. Confirm through-paths independently.',events=events,
                video_sha256=cfg['source'],config_sha256=digest(config),start_s=origin,
                ffmpeg=sp.check_output(['ffmpeg','-version']).splitlines()[0].decode(),
                frames=len(t),timing="best effort PTS relative to first frame, minus start_s",
                after_start_frames=len(y),max_gap_s=float(np.diff(t[wet]).max()),trace_sha256=digest(out/'trace.csv'))
    (out/'candidates.json').write_bytes((json.dumps(report,indent=2,allow_nan=False)+'\n').encode())
    print(f"{sum(e['status']=='candidate' for e in events.values())} of {len(events)} candidate crossings. Review trace.csv and the second view.")
    return report

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    sub=ap.add_subparsers(dest='action',required=True)
    for name in ('preview','score'):
        p=sub.add_parser(name)
        p.add_argument('clip',type=Path)
        if name=='preview':
            p.add_argument('at',type=float)
            p.add_argument('--refs',action='store_true')
        else:p.add_argument('points',type=Path)
        p.add_argument('destination',type=Path)
    a=ap.parse_args()
    if a.action=='preview':preview(a.clip,a.at,a.destination,a.refs)
    else:score(a.clip,a.points,a.destination)
