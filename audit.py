"""Cross-checks for the reported results, independent of the estimator's grouped reductions."""
from run import *
import struct
def main():
    for f in ('receipt','extension-receipt'):
        receipt=json.loads((OUT/(f+'.json')).read_text())
        for name,sha in receipt['hashes'].items():assert digest(HERE/name)==sha,name
    for source,geometry in [('window','geometry'),('references','reference-geometry')]:
        report=json.loads((OUT/(geometry+'.json')).read_text())
        file=HERE/'prototype'/('Butterfly-'+source+'-mm.stl')
        assert digest(file)==report['sha256']
        data=file.read_bytes();n=struct.unpack_from('<I',data,80)[0]
        assert n==report['triangles'] and len(data)==84+n*50
        rec=np.frombuffer(data,dtype=[('v','<f4',(4,3)),('key','<u2')],offset=84)
        a,b,c=rec['v'][:,1:].astype('float64').transpose(1,0,2)
        vol=abs((np.cross(a,b)*c).sum()/6)
        assert abs(vol-report['volume_mm3'])<.001
    raw=getdata()
    triples,_=triplets(raw)
    a,b,c=values(triples)
    result=json.loads((OUT/'dialogue.json').read_text())['all']
    g=np.array(list(map(prefix,triples)))
    for name,ix in [('duration_s',slice(0,1)),('shape',slice(1,4))]:
        test=[]
        for k in sorted(set(g)):
            mask=g!=k;unique=Counter(g[mask])
            weights=np.sqrt([1/unique[z] for z in g[mask]])[:,None]
            X=((b-a)[mask,ix]*weights).reshape(-1,1)
            Y=((c-a)[mask,ix]*weights).ravel()
            w=np.clip(np.linalg.lstsq(X,Y,rcond=None)[0][0],0,1)
            assert abs(w-result[name]['folds'][k]['weight'])<1e-10
            test.append(np.mean(((a+(b-a)*w-c)[~mask,ix])**2))
        assert abs(np.sqrt(np.mean(test))-result[name]['rmse']['blend'])<1e-10
    with (OUT/'errors.csv').open() as f:assert len(list(csv.DictReader(f)))==2*len(triples)
    print('Input, evidence, 34 blocked fits, prediction ledger and both exported solids passed.')
if __name__=='__main__':main()
