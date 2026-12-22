"""Known optical events in a synthetic variable-frame-rate FFV1 clip. No real samples."""
from readfilm import *
def test(root):
    root.mkdir(parents=True,exist_ok=False)
    clip=root/'synthetic.mkv'
    xy=[[100+50*i,90] for i in range(14)]+[[30,40],[925,40]]
    starts=[9+i*3 for i in range(14)]
    cmd=['ffmpeg','-v','error','-f','rawvideo','-s','960x180','-pix_fmt','gray','-r','40','-i','pipe:0',
         '-vf','setpts=2*N+floor(N/3)','-fps_mode','passthrough','-c:v','ffv1',str(clip)]
    with sp.Popen(cmd,stdin=sp.PIPE) as p:
        for i in range(70):
            im=np.full((180,960),35+i%11,dtype='uint8')
            im[33:48,918:933]=220
            for j,(x,y) in enumerate(xy[:-2]):
                if (j!=13 and i>=starts[j]) or i==5:
                    im[y-7:y+8,x-7:x+8]=212
            p.stdin.write(im.tobytes())
    check(p.returncode==0,'encoding')
    preview(clip,.10,root/'guide.html',True)
    settings=dict(source=digest(clip),points=xy,size=[960,180],start_s=.05,keys=KEYS+REFS+CONTROLS)
    cn=root/'points.json'
    cn.write_text(json.dumps(settings))
    r=score(clip,cn,root/'scores')
    errs=[]
    for i,key in enumerate(settings['keys'][:-3]):
        expected=(2*starts[i]+starts[i]//3)/40-.05
        errs.append(abs(r['events'][key]['first_above_s']-expected))
    check(max(errs)<.001,'timing error')
    check(r['events']['Rref_outer']['status']=='no sustained crossing','missing control')
    check(crossing(np.arange(10)*.04,np.ones(10))['status']=='no dark baseline','censor')
    settings['source']='changed'
    cn=root/'wrong.json'
    cn.write_text(json.dumps(settings))
    try:score(clip,cn,root/'invalid')
    except ValueError as e:check(str(e)=='different clip','digest guard')
    else:raise AssertionError('swapped file accepted')
    return dict(kind="generated FFV1 fixture only",frames=r['frames'],ffmpeg=r['ffmpeg'],
                timing="t(i)=(2i+floor(i/3))/40 s with 50 ms origin",detected=len(errs),missing_correctly_flagged=1,
                one_frame_flash_rejected=True,already_bright_rejected=True,wrong_clip_rejected=True,
                max_error_s=max(errs),software={n:digest(Path(__file__).with_name(n)) for n in ('readfilm.py','test_film.py','mark.html')})
if __name__=='__main__':
    root=Path(sys.argv[1])
    data=test(root)
    (root/'checks.json').write_bytes((json.dumps(data,indent=2)+'\n').encode())
    print(data)
