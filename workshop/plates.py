"""Make opposing press tools in mm. Cold bench samples only. NumPy 2.1.3."""
from pathlib import Path
import numpy as np
import json, csv, hashlib, struct
HERE=Path(__file__).resolve().parent
SIG=json.loads((HERE.parent/'results/signal.json').read_bytes())

def design(kind):
    row=[(side*x,0.,(2. if kind=="constant" else round(h,2))) for side in (-1,1)
         for x,h in zip(SIG['x_mm'],SIG['web_mm'])]
    if kind=='references':
        row += [(side*x,6.,2.) for side in (-1,1) for x in (11.,31.)]
    return row

def vertices(wells):
    # Sample just the working band finely. Include all flat centers, radii and outer lands.
    x,y = np.meshgrid(np.unique(np.r_[-52.,np.arange(-380,381,2)/10.,52.]),
                      np.unique(np.r_[-32.,np.arange(-40,101,2)/10.,32.]))
    z = np.full_like(x,4.)
    for a,b,h in wells:
        r=np.hypot(x-a,y-b)
        t=np.clip((r-1.45)/1.28,0,1)
        z+= (3.6-h)/2*(1-t*t*(3-2*t))
    top=np.stack([x,y,z],axis=-1)
    pts=top.reshape(-1,3)
    n=len(pts)
    idx=np.arange(n).reshape(x.shape)
    a=idx[:-1,:-1].ravel()
    b=a+1
    c=b+x.shape[1]
    d=c-1
    faces=np.r_[np.c_[a,b,c],np.c_[a,c,d]]
    a=np.r_[idx[0,:-1],idx[:-1,-1],idx[-1,:0:-1],idx[:0:-1,0]]
    b=np.roll(a,-1)
    f=np.r_[faces,faces[:,::-1]+n,np.c_[b,a,a+n],np.c_[b,a+n,b+n]]
    return np.r_[pts,pts*[1,1,0]][f].astype('<f4')

def save(path,v):
    vec=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
    out=np.zeros(len(v),dtype=[('data','<f4',(4,3)),('tag','<u2')])
    out['data'][:,1:]=v
    out['data'][:,0]=vec/np.linalg.norm(vec,axis=1)[:,None]
    path.write_bytes(struct.pack('<80sI',b'Sweet Signals 104 x 64 mm. Cold optical press only. Make two.',len(v))+out.tobytes())

def audit(path,wells):
    raw=path.read_bytes()
    n=struct.unpack_from('<I',raw,80)[0]
    assert len(raw)==84+n*50
    faces=np.frombuffer(raw,dtype=[('d','<f4',(4,3)),('tag','<u2')],offset=84)['d'][:,1:].astype(float)
    pts,ids=np.unique(faces.reshape(-1,3),return_inverse=True,axis=0)
    ids=ids.reshape(-1,3)
    i,j=ids.ravel(),np.roll(ids,-1,axis=1).ravel()
    e=np.sort(i*len(pts)+j)
    assert np.array_equal(e,np.sort(j*len(pts)+i)) and (np.diff(e)>0).all()
    a,b,c=faces.transpose(1,0,2)
    normals=np.cross(b-a,c-a)
    volume=float((a*normals).sum()/6)
    assert volume>104*64*4 and np.min(np.linalg.norm(normals,axis=1))>0
    assert np.allclose(np.ptp(pts,axis=0)[:2],[104,64])
    top=pts[pts[:,2]>=4]
    heights={(round(x,2),round(y,2)):z-4 for x,y,z in top}
    gaps=[3.6-h-heights[-x,y] for (x,y),h in heights.items()]
    assert abs(min(gaps)-min(r[2] for r in wells))<1e-5
    assert all(abs(3.6-heights[x,y]-heights[-x,y]-h)<1e-5 for x,y,h in wells)
    return dict(sha256=hashlib.sha256(raw).hexdigest(),triangles=n,volume_mm3=round(volume,4),
                min_nominal_gap_mm=round(min(gaps),3),checks="directed edge pairs, positive volume, XY span, flipped-X paired gaps and centers")

def build(folder):
    folder.mkdir(exist_ok=True,parents=True)
    results={}
    with (folder/'settings.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['plate','station','x_mm','y_mm','rise_from_4mm_face_mm','nominal_pair_gap_mm'])
        for key in ('window','references','constant'):
            spec=design(key)
            p=folder/(key+'-plate-mm.stl')
            save(p,vertices(spec))
            results[key]=audit(p,spec)
            for k,(x,y,h) in enumerate(spec):
                w.writerow([key,k+1,x,y,f'{(3.6-h)/2:.3f}',f'{h:.2f}'])
    (folder/'geometry.json').write_bytes((json.dumps(results,indent=2,sort_keys=True)+'\n').encode())
    return results

if __name__=='__main__':
    out=HERE.parent/'run/plates'
    print(build(out))
