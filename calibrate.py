"""SS-02b. Independently timed references estimate curvature without knowing immersion speed."""
from coupon import *
refs=np.array([11.,31.])
def estimate(opening,clocks):
    # clocks shape (..., side, reference); t = h / rate
    r=(2./clocks).mean(axis=-2)
    lam=(x_mm**2-refs[0]**2)/(refs[1]**2-refs[0]**2)
    return opening*((1-lam)*r[...,:1]+lam*r[...,1:])
def stats(t,q):
    err=np.clip(normalize(t)[:,1:4]-q[:,1:4],-1,1)
    err[t[:,4]<=t[:,0]]=1.
    return dict(rmse=np.sqrt((err**2).mean()),misordered=(np.diff(t,axis=1)<=0).any(1).mean())
def simulate():
    raw=getdata()
    phases=np.array([[0.,*r['val'][1:],1.] for r in raw if r['val'] is not None])
    n=20000;rng=np.random.default_rng(113)
    q=phases[rng.integers(len(phases),size=n)];h=thickness(q)
    x=np.r_[x_mm,refs][None,None,:]/34.
    base=rng.uniform(.04,.1,(n,1,1));g=rng.uniform(-.25,.25,(n,1,1))
    sides=np.array([-1.,1.])[None,:,None]
    hd=np.concatenate([h,np.full((n,2),2.)],axis=1)
    dims=hd[:,None,:]+rng.normal(0,.03,(n,2,7));wet=rng.normal(1,.03,(n,2,7))
    result={}
    for name,k,power in [('linear',0,2),('convex',.2,2),('concave',-.15,2),('quartic',.2,4)]:
        rate=base*(1+g*sides*x+k*x**power)
        if power==2:
            t=hd[:,None,:]/rate
            assert np.max(abs(estimate(read_times(t[:,0,:5],t[:,1,:5]),t[:,:,5:])-h))<1e-12
        times=np.rint(30*dims/(rate*wet))/30
        a=read_times(times[:,0,:5],times[:,1,:5])
        b=estimate(a,times[:,:,5:])
        result[name]=dict(original=stats(a,q),calibrated=stats(b,q))
        print(name,result[name])
    save('calibration.json',result)
def prototype():
    web=json.loads((OUT/'signal.json').read_text())['web_mm']
    p=surfaces(web)
    # Widen the perimeter above the inner references. Leave all signal wells untouched.
    x=p[...,0]; y=p[...,1]
    top,_=edges(x)
    y+=1.85*np.exp(-((np.abs(x)-10)/5.2)**2)*np.clip((y-3)/(top-3),0,1)
    margin=[]
    for x in list(refs)+list(-refs):
        r=np.hypot(p[...,0]-x,p[...,1]-6)
        assert np.min(p[...,2][r<=2.73])>1.79
        m=min(r[0].min(),r[-1].min(),r[:,0].min(),r[:,-1].min())-2.73
        assert m>1.
        margin.append(float(m))
        a=np.clip((r-1.45)/1.28,0.,1.)
        p[:,:,2]=np.minimum(p[:,:,2],1.+.8*a*a*(3.-2.*a))
        assert abs(2*p[...,2][r<1.44].mean()-2)<1e-7
    tri,normals,vol=solid(p)
    d=np.zeros(len(tri),dtype=[('v','<f4',(4,3)),('tag','<u2')]);d['v'][:,0]=normals;d['v'][:,1:]=tri
    path=HERE/'prototype'/'Butterfly-references-mm.stl'
    path.write_bytes(struct.pack('<80sI',b'SS-02b solid mm. Simulated window coupon with references. Bench use only.',len(tri))+d.tobytes())
    picture=(HERE/'prototype'/'Plan.svg').read_text(encoding='utf8').replace('The ten lanterns  ·  SS–02','Reference wings  ·  SS–02b')
    outline=np.r_[p[0],p[-1,::-1]]
    coords=' '.join(f'{x:.2f},{-y:.2f}' for x,y,z in outline)
    left,tail=picture.split('<polygon points="',1)
    picture=left+'<polygon points="'+coords+'"'+tail.split('"',1)[1]
    marks=''.join(f'<circle cx="{x}" cy="-6" r="2.73" fill="#398188"/><circle cx="{x}" cy="-6" r="1.45" fill="white"/><text x="{x}" y="-5.36" font-size="1.82">R</text>' for x in list(refs)+list(-refs))
    (HERE/'prototype'/'References.svg').write_text(picture.replace('</g>',marks+'</g>').replace('Web thickness in mm','R = 2.00 mm'),encoding='utf8')
    save('reference-geometry.json',dict(minimum_nominal_edge_clearance_mm=min(margin),sha256=digest(path),triangles=len(tri),volume_mm3=vol))
if __name__=='__main__':
    start=time.monotonic();simulate();prototype()
    save('extension-receipt.json',dict(source=source,data_sha256=SHA,seed=113,classification='exploratory after SS-02',python=sys.version,numpy=np.__version__,command='python calibrate.py',elapsed_s=time.monotonic()-start,hashes={p:digest(HERE/p) for p in ('calibrate.py','coupon.py','run.py','experiments/extension.md','results/calibration.json','results/reference-geometry.json')}))
