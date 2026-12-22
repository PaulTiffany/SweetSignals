"""Generate a blocked pilot roster or summarize manually adjudicated times. No fake measured rows."""
import json,csv,random,math,argparse,statistics,hashlib
from pathlib import Path
from collections import defaultdict
HERE=Path(__file__).parent.resolve()
TARGET=json.loads((HERE.parent/'results/signal.json').read_bytes())['dialogue'][0]['phase']
MARKS=[s+str(k)+'_s' for s in 'LR' for k in range(1,6)]
REFS=[s+'ref_'+k+'_s' for s in 'LR' for k in ('inner','outer')]
HEADER=next(csv.reader((HERE.parent/'experiments/timestamps.csv').read_text(encoding='utf-8-sig').splitlines()))
def check(cond,msg):
    if not cond:raise ValueError(msg)
def layout():
    rng=random.Random(11104)
    jobs=[]
    for batch in ('B1','B2','B3'):
        seq=[(design,orientation) for design in ('constant','window','references') for orientation in ('front','back')]
        rng.shuffle(seq)
        for d,a in seq:
            jobs.append(dict(batch=batch,coupon='P%02d'%(len(jobs)+1),design=d,orientation=a))
    return jobs
def roster(path):
    with path.open('x',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=HEADER,lineterminator='\n')
        w.writeheader()
        w.writerows(layout())

def compare(xs):
    ordered=all(a<b for a,b in zip(xs,xs[1:]))
    if xs[-1]<=xs[0]:return dict(ordered=False,rmse_pp=100.,reversed_endpoints=True)
    phase=[(x-xs[0])/(xs[-1]-xs[0]) for x in xs]
    return dict(ordered=ordered,rmse_pp=100*math.sqrt(sum(min(1,(phase[i]-TARGET[i])**2) for i in (1,2,3))/3))
def numeric(r,k):
    t=float(r[k])
    check(math.isfinite(t) and t>0,"check "+k)
    return t
def reduce_one(row):
    meta={k:row[k] for k in ('coupon','batch','orientation','design')}
    check(row['failed'] in ('yes','no'),row['coupon']+': mark failure yes or no')
    if row['failed']=='yes':
        check(row['notes'].strip(),'failure needs notes')
        return dict(**meta,status='failed',reason=row['notes'])
    for k in ('recording','material','temperature_C','start_timestamp_s','scorer'):
        check(row[k].strip(),'missing '+k)
    check(math.isfinite(float(row['temperature_C'])) and 0<=float(row['start_timestamp_s'])<math.inf,'metadata')
    t=[numeric(row,k) for k in MARKS]
    left,right=t[:5],t[5:]
    h=[2/(1/a+1/b) for a,b in zip(left,right)]
    if meta['design']=='constant':
        return dict(**meta,status='complete',range_s=max(h)-min(h),mean_s=statistics.mean(h),outer_minus_inner_s=h[-1]-h[0])
    measures=dict(left=compare(left),right=compare(right),arithmetic=compare([(a+b)/2 for a,b in zip(left,right)]),harmonic=compare(h))
    if meta['design']=='references':
        v=[numeric(row,k) for k in REFS]
        r0,r1=1/v[0]+1/v[2],1/v[1]+1/v[3]
        rates=[r0+(r1-r0)*(x*x-121)/840 for x in (6,13,20,27,34)]
        if min(rates)>0:measures['corrected']=compare([a*b for a,b in zip(h,rates)])
        else:measures['corrected']=dict(unavailable="nonpositive extrapolation")
    return dict(**meta,status='complete',measures=measures)

def summarize(rows):
    plan=layout()
    check(len(rows)==len(plan),'keep every attempt, including failures')
    items=[]
    for r,p in zip(rows,plan):
        check(all(r[k]==v for k,v in p.items()),'roster changed at '+p['coupon'])
        items.append(reduce_one(r))
    grouped={}
    for field in ('batch','design','orientation'):
        grouped[field]={}
        for value in sorted({r[field] for r in items}):
            block=[r for r in items if r[field]==value]
            ok=[r for r in block if r['status']=='complete']
            groups=defaultdict(list)
            for r in ok:
                for method,a in r.get('measures',{}).items():
                    if 'rmse_pp' in a:groups[method].append(a)
            outcomes=dict(total=len(block),complete=len(ok),by_method={})
            for name,lst in groups.items():
                outcomes['by_method'][name]=dict(n=len(lst),mean_coupon_rmse_pp=statistics.mean(x['rmse_pp'] for x in lst),
                                                      order_failures=sum(not x['ordered'] for x in lst))
            grouped[field][value]=outcomes
    return dict(target_phase=TARGET,units="pp = percentage points of first-to-last span",by=grouped,attempts=items)
def selftest():
    # In memory only. Exact linear gradient, with references. One explicit failure.
    rows=layout()
    for row in rows:
        row.update(failed='no',material='fixture',temperature_C='20',start_timestamp_s='0',scorer='test',recording='fixture')
        for k,name in enumerate(MARKS):
            h=2 if row['design']=='constant' else .6+2*TARGET[k%5]
            row[name]=h/(.06*(1+(-1 if k<5 else 1)*.2*(6+7*(k%5))/34))
        for i,n in enumerate(REFS):row[n]=2/(.06*(1+(-1 if i<2 else 1)*.2*(11+20*(i%2))/34))
    rows[0].update(failed='yes',notes='fixture failure')
    report=summarize(rows)
    check(report['by']['batch']['B1']['complete']==5,'failed attempts')
    for r in report['attempts'][1:]:
        if r['design']=='constant':check(r['range_s']<1e-10,'constant')
        else:
            for k in ['harmonic']+(['corrected'] if r['design']=='references' else []):
                check(r['measures'][k]['rmse_pp']<1e-9,'ideal reduction')
    check(not compare([1,2,2,3,4])['ordered'] and compare([5,4,3,2,1])['rmse_pp']==100.,'order')
    rows[1]['L1_s']='nan'
    try:summarize(rows)
    except ValueError:pass
    else:raise AssertionError('NaN accepted')
    print('Synthetic pilot, constant control, paired timing, invalid entry, reversal and failure accounting passed.')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--new',type=Path)
    p.add_argument('--score',type=Path)
    a=p.parse_args()
    if a.new:roster(a.new)
    elif a.score:
        with a.score.open(encoding='utf-8-sig',newline='') as f:r=summarize(list(csv.DictReader(f)))
        r['input_sha256']=hashlib.sha256(a.score.read_bytes()).hexdigest()
        print(json.dumps(r,indent=2,allow_nan=False))
    else:selftest()
