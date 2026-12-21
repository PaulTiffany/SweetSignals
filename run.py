"""Exploratory paired timing experiments. Local and hosted runs share this one entry point."""
import csv,hashlib,platform,json,time,sys,subprocess,urllib.request
from pathlib import Path
from collections import Counter,defaultdict
from itertools import groupby
import numpy as np
HERE=Path(__file__).resolve().parent
OUT=HERE/'results'
REV='7228c8eed2cc27ddd23b74c51aeccec9d762389e'
SHA='1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2'
source='https://raw.githubusercontent.com/pratyushasharma/sw-combinatoriality/'+REV+'/data/sperm-whale-dialogues.csv'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,d):
    (OUT/n).write_text(json.dumps(d,indent=2,sort_keys=True,allow_nan=False,default=lambda x:x.tolist())+'\n',encoding='utf8')
def getdata():
    p=HERE/'inputs'/'sperm-whale-dialogues.csv'
    if not p.exists():
        p.parent.mkdir(exist_ok=True)
        with urllib.request.urlopen(source,timeout=45) as r:b=r.read(500381)
        if hashlib.sha256(b).hexdigest()!=SHA:raise ValueError("download digest")
        p.write_bytes(b)
    if digest(p)!=SHA:raise ValueError("input checksum failed")
    with p.open(newline='') as f:raw=list(csv.DictReader(f))
    def convert(r):
        z=np.array([float(r['ICI'+str(j)]) for j in range(1,5)]).cumsum()
        if not np.all(np.isfinite(z)) or np.min(np.diff(np.r_[0,z]))<=0 or abs(z[-1]-r['d'])>.001:return None
        return np.r_[r['d'],z[:3]/z[3]]
    for r in raw:
        r.update(id=r['Whale'],rec=r['REC'],t=float(r['TsTo']),d=float(r['Duration']))
        assert np.isfinite([r['t'],r['d']]).all() and r['id'] and r['rec']
        r['val']=convert(r) if int(r['nClicks'])==5 else None
    raw.sort(key=lambda r:(r['rec'],r['t']))
    return raw
def triplets(raw):
    audit=Counter(rows=len(raw),five=sum(r['nClicks']=='5' for r in raw),valid=sum(r['val'] is not None for r in raw))
    tr=[]
    for rec,gen in groupby(raw,key=lambda r:r['rec']):
        rows=list(gen);audit['REC']+=1
        for a,b,c in zip(rows,rows[1:],rows[2:]):
            audit['candidate']+=1
            if a['id']!=c['id'] or b['id']==c['id']:audit['labels']+=1
            elif any(r['val'] is None for r in (a,b,c)):audit['invalid_or_other_count']+=1
            elif not (0<b['t']-a['t']<=5 and 0<c['t']-b['t']<=5):audit['gaps']+=1
            elif b['t']+b['d']>c['t']:audit['B_unfinished']+=1
            elif a['t']+a['d']>c['t']:audit['A_unfinished']+=1
            else:tr.append((a,b,c))
    audit['kept']=len(tr)
    assert sum(audit[k] for k in ['labels','invalid_or_other_count','gaps','B_unfinished','A_unfinished','kept'])==audit['candidate']
    return tr,dict(audit)
def prefix(t):return t[0]['rec'][:6]
def clean(t):return t[0]['t']+t[0]['d']<=t[1]['t']
def group_id(t):return t[0]['rec'],t[0]['id'],t[1]['id']
def values(tr):
    return np.stack([[r['val'] for r in x] for x in tr]).transpose(1,0,2)
def score(tr,dim,seed,placebo=False):
    A,B,C=values(tr)[:,:,dim]
    keys,idx,n=np.unique([prefix(t) for t in tr],return_counts=True,return_inverse=True)
    if len(n)<2:return {'unavailable':'<2 prefixes','triples':len(tr)}
    def reduce(v):return np.bincount(idx,v.mean(axis=1))/n
    def fit(b):
        den=reduce((b-A)**2);num=reduce((b-A)*(C-A))
        alpha=np.clip((num.sum()-num)/np.maximum(den.sum()-den,1.e-18),0,1)
        losses=np.asarray([reduce((p-C)**2) for p in (A,b,(b+A)*.5,A+alpha[idx,None]*(b-A))])
        return alpha,losses
    def gain(m):return np.sqrt(m[0])-np.sqrt(m[-1])
    weight,loss=fit(B)
    means=loss.mean(axis=1)
    rng=np.random.default_rng(seed)
    boot=gain(loss[:,rng.integers(len(n),size=(2000,len(n)))].mean(axis=-1))
    ans=dict(triples=len(tr),prefixes=len(n),rmse=dict(zip(('own','other','half','blend'),np.sqrt(means))),gain=gain(means),ci=np.percentile(boot,[2.5,97.5]),median_weight=np.median(weight),folds={key:dict(n=k,weight=w,rmse=np.sqrt(v)) for key,k,w,v in zip(keys,n,weight,loss.T)})
    if placebo:
        groups=defaultdict(list)
        for i,item in enumerate(tr):groups[group_id(item)].append(i)
        rng=np.random.default_rng(911);scores=[]
        for _ in range(249):
            shuffled=B.copy()
            for ids in groups.values():
                assert len(ids)>=2
                shuffled[ids]=B[np.roll(ids,rng.integers(1,len(ids)))]
            scores.append(gain(fit(shuffled)[1].mean(axis=1)))
        ans.update(shifts=np.percentile(scores,[2.5,50,97.5]),null_at_least=int(sum(x>=ans['gain']-1e-13 for x in scores)),null_samples=scores)
    return ans
def whales(raw):
    tr,audit=triplets(raw)
    assert len(tr)>0
    strict=list(filter(clean,tr))
    groups=Counter(map(group_id,tr));top=Counter(map(prefix,tr)).most_common(1)[0][0]
    subsets={'all':tr,'nonoverlap':strict,'omit_'+top:[t for t in tr if prefix(t)!=top],'shift':[t for t in tr if groups[group_id(t)]>1]}
    out={'counts':audit}
    print(audit)
    for name,items in subsets.items():
        out[name]={}
        for target,dim in [('duration_s',slice(0,1)),('shape',slice(1,4))]:
            a=score(items,dim,111,name=='shift');out[name][target]=a
            print(name,target,{k:v for k,v in a.items() if k not in ('folds','null_samples')})
    def entry(r):
        return dict(rec=r['rec'],label=r['id'],onset=r['t'],duration=r['d'],phase=[0.,*r['val'][1:],1.])
    save('dialogue.json',out)
    with (OUT/'errors.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['REC','A_label','B_label','target_onset_s','outcome','own_mse','other_mse','blend_mse'])
        for key,dim in [('duration_s',slice(0,1)),('shape',slice(1,4))]:
            for t in tr:
                a,b,c=[r['val'][dim] for r in t];alpha=out['all'][key]['folds'][prefix(t)]['weight']
                w.writerow([*group_id(t),t[-1]['t'],key,*[np.mean((p-c)**2) for p in (a,b,a+alpha*(b-a))]])
    return [entry(r) for r in strict[0]]


x_mm=np.array([6.,13.,20.,27.,34.])
def thickness(q):return np.rint((.6+2*q)/.05)*.05
def read_times(left,right):
    if np.any(left<=0) or np.any(right<=0):raise ValueError('Positive elapsed times required')
    return 2*left*right/(left+right)
def normalize(t):
    return (t-t[...,:1])/np.maximum(1e-10,t[...,4:]-t[...,:1])
def candy(raw,motif):
    phases=np.array([[0.,*r['val'][1:],1.] for r in raw if r['val'] is not None])
    rng=np.random.default_rng(112);n=20000
    q=phases[rng.integers(len(phases),size=n)]
    h=thickness(q);x=x_mm/34.
    rate=rng.uniform(.04,.1,(n,1));grad=rng.uniform(-.25,.25,(n,1))
    dry=rng.normal(0,.03,(2,n,5))
    wet=rng.normal(1,.03,(2,n,5))
    assert np.min(h+dry)>0 and np.min(wet)>0
    a=h/(1+grad*x);b=h/(1-grad*x)
    assert np.max(abs(read_times(a,b)-h))<1e-12
    summary={}
    for label,g,curve in [('flat',0,0),('linear',grad,0),('curved',grad,.2)]:
        def timing(i,side):
            return np.rint(30*(h+dry[i])/(rate*wet[i]*(1+side*g*x+curve*x*x)))/30
        l=timing(0,-1);r=timing(1,1);other=timing(1,-1)
        result={}
        for k,t in [('one',l),('same_pair',read_times(l,other)),('mirrored_arithmetic',(l+r)*.5),('mirrored_harmonic',read_times(l,r))]:
            err=np.clip(normalize(t)[:,1:4]-q[:,1:4],-1.,1.)
            err[t[:,-1]<=t[:,0]]=1.
            order=(np.diff(t,axis=1)<=0).any(axis=1)
            result[k]=dict(rmse=np.sqrt(np.mean(err**2)),misordered=np.mean(order),abs_error_quantiles=np.percentile(abs(err),[50,90,95,99]))
            print(label,k,round(result[k]['rmse'],6),result[k]['misordered'])
        summary[label]=result
    save('erosion.json',summary)
    signal=dict(dialogue=motif,selected=0,x_mm=x_mm,web_mm=thickness(np.array(motif[0]['phase'])),model='Two-sided constant retreat. Simulated, uncalibrated.',source=source)
    save('signal.json',signal)
    print('score for animation',signal)
if __name__=='__main__':
    start=time.monotonic()
    OUT.mkdir(exist_ok=True)
    raw=getdata()
    motif=whales(raw);candy(raw,motif)
    def revision():
        try:return subprocess.check_output(['git','rev-parse','HEAD'],cwd=HERE,text=True).strip()
        except Exception:return 'unversioned export'
    save('receipt.json',dict(date='2026-12-21',classification='exploratory',environment=[sys.version,platform.platform(),np.__version__],command='python run.py',elapsed_s=time.monotonic()-start,source=source,data_sha256=SHA,revision=revision(),seeds=[111,911,112],hashes={str(p.relative_to(HERE).as_posix()):digest(p) for p in [HERE/'run.py',HERE/'experiments/design.md',OUT/'dialogue.json',OUT/'errors.csv',OUT/'signal.json',OUT/'erosion.json']}))

