"""Millimeter solid for a bench prototype. No manufacturing or food suitability is implied."""
from run import *
import struct
def edges(x):
    # Continuous upper and lower lobes intersect the strong central spine.
    a=abs(x)
    upper=4.+15.*np.exp(-((a-25.)/14.)**2)+2.*np.exp(-(a/3)**2)
    lower=4.+8.*np.exp(-((a-15.)/12.)**2)+2.*np.exp(-(a/3)**2)
    return upper,lower
def surfaces(webs):
    x=np.linspace(-39.,39.,391)
    high,low=edges(x)
    u=np.linspace(0.,1.,91)[:,None]
    y=np.concatenate((-low*u[::-1],high*u[1:]))
    x=np.broadcast_to(x,y.shape)
    z=np.full_like(x,1.8)
    for u,h in zip(x_mm,webs):
        d=np.hypot(abs(x)-u,y)
        f=np.clip((d-1.45)/1.28,0.,1.)
        z=np.minimum(z,h/2+(1.8-h/2)*f*f*(3.-2.*f))
    assert np.all(z>0)
    for u,h in zip(x_mm,webs):assert abs(z[(x==u)&(y==0)][0]*2-h)<1e-7
    return np.stack([x,y,z],-1)
def solid(p):
    pts=p.reshape(-1,3);n=len(pts)
    j=np.arange(n).reshape(p.shape[:2]);a=j[:-1,:-1].ravel();b=a+1;c=b+j.shape[1];d=c-1
    f=np.r_[np.c_[a,b,c],np.c_[a,c,d]]
    a=np.r_[j[0,:-1],j[:-1,-1],j[-1,:0:-1],j[:0:-1,0]]
    b=np.roll(a,-1)
    ix=np.r_[f,f[:,::-1]+n,np.c_[b,a,a+n],np.c_[b,a+n,b+n]]
    # Every directed edge has exactly one reversed mate.
    a=ix.ravel();b=np.roll(ix,-1,axis=1).ravel()
    e=np.sort(a*(2*n)+b)
    assert (e==np.sort(b*(2*n)+a)).all() and np.min(np.diff(e))>0
    verts=np.r_[pts,pts*[1.,1.,-1.]]
    tri=verts[ix]
    normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    area2=np.linalg.norm(normals,axis=1)
    vol=np.sum(tri[:,0]*normals)/6.
    assert vol>0 and area2.min()>0
    return tri,normals/area2[:,None],vol
def export():
    out=HERE/'prototype';out.mkdir(exist_ok=True)
    web=json.loads((OUT/'signal.json').read_text())['web_mm']
    p=surfaces(web)
    tri,normals,vol=solid(p)
    d=np.zeros(len(tri),dtype=[('v','<f4',(4,3)),('tag','<u2')]);d['v'][:,0]=normals;d['v'][:,1:]=tri
    path=out/'Butterfly-window-mm.stl'
    path.write_bytes(struct.pack('<80sI',b'SS-02 solid mm. Simulated window coupon. Research bench use only.',len(tri))+d.tobytes())
    outline=np.r_[p[0],p[-1,::-1]]
    coords=' '.join(f'{x:.2f},{-y:.2f}' for x,y,z in outline)
    svg=['<svg xmlns="http://www.w3.org/2000/svg" width="108mm" height="66mm" viewBox="-54 -31 108 66"><rect x="-54" y="-31" width="108" height="66" fill="#fff9e9"/><g fill="#153844" font-family="Georgia" text-anchor="middle"><text y="-24" font-size="4">The ten lanterns  ·  SS–02</text>',f'<polygon points="{coords}" fill="#cae8df" stroke="#0c6064" stroke-width=".35"/>']
    for v in [-1,1]:
        for k,(x,w) in enumerate(zip(x_mm*v,web)):
            svg.append(f'<circle cx="{x}" r="2.73" fill="#f1a144"/><circle cx="{x}" r="1.45" fill="white"/><text x="{x}" y=".78" font-size="2.24">{k+1}</text><text x="{x}" y="19" font-size="2.6">{w:.2f}</text>')
    svg+=['<text y="23.8" font-size="2.36">Web thickness in mm   ·   backlight from below   ·   bench concept</text><path d="M-10 27v2h20v-2" stroke="#184353" fill="none" stroke-width=".4"/><text font-size="2.4" y="32">20 mm</text></g></svg>']
    (out/'Plan.svg').write_text(''.join(svg),encoding='utf8')
    report=dict(triangles=len(tri),volume_mm3=vol,span_mm=np.ptp(tri.reshape(-1,3),axis=0),oriented_pairs=True,sha256=digest(path),source=digest(HERE/'coupon.py'))
    save('geometry.json',report);print(report)
if __name__=='__main__':export()
