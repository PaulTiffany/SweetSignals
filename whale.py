"""SS-03. One entry point for the manual workflow and an offline, checked checkout."""
import csv, hashlib, io, json, math, os, platform, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
from collections import defaultdict, Counter
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "run/evidence"
PLAN = "experiments/SS-03.md"
PIN = "experiments/inputs.json"
PREVIOUS = "results/dialogue.json"
SEED = 11103

def sha(b):
    return hashlib.sha256(b).hexdigest()

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git(where, *args):
    return subprocess.check_output(["git", "-C", str(where), *args], text=True).strip()

def acquire():
    pin = json.loads((ROOT/PIN).read_bytes())
    module = ROOT / pin["module"]
    target = module / pin["file"]
    head = git(ROOT, "ls-tree", "HEAD", pin["module"]).split()
    require(head == ["160000","commit",pin["commit"],pin["module"]], "parent module pin mismatch")
    require(module.is_dir() and (module/".git").exists(), "initialize submodule with core.autocrlf=false")
    rev = git(module, "rev-parse", "HEAD")
    require(rev == pin["commit"], "submodule revision mismatch")
    require(git(module, "config", "--get", "remote.origin.url") == pin["url"], "module origin")
    require(target.resolve() == target and target.stat().st_size == pin["bytes"], "CSV path or size")
    raw = target.read_bytes()
    require(sha(raw) == pin["sha256"], "CSV digest")
    require(git(module,"rev-parse","HEAD:"+pin["file"]) == git(module,"hash-object","--no-filters",pin["file"]), "CSV differs from tree")
    return raw, dict(pin, actual_commit=rev, actual_bytes=len(raw), actual_sha256=sha(raw))

def read_rows(raw):
    reader = csv.DictReader(io.StringIO(raw.decode("ascii")))
    header = ["REC","nClicks","Duration"]+["ICI"+str(i) for i in range(1,29)]+["Whale","TsTo"]
    require(reader.fieldnames == header, "header")
    groups = defaultdict(list)
    for k,r in enumerate(reader):
        rec, label, t, d = r["REC"], r["Whale"], float(r["TsTo"]), float(r["Duration"])
        count = int(r["nClicks"])
        require(None not in r and len(rec)>=6 and label and math.isfinite(t) and math.isfinite(d) and ((d>0 and count>=2) or (count==1 and d==0)), "metadata")
        v = None
        if count == 5:
            x = [float(r[f"ICI{j}"]) for j in range(1,5)]
            require(all(math.isfinite(q) for q in x), "interval")
            if min(x)>0 and abs(sum(x)-d)<=.001:
                v = np.array([sum(x[:i])/sum(x) for i in range(1,4)] + [d])
        groups[rec].append(dict(t=t, end=t+d, k=k, label=label, v=v))
    require(len(groups)==219 and sum(map(len,groups.values()))==3840, "input counts")
    return groups

def select(groups):
    sets = defaultdict(list)
    counts = Counter()
    for rec,rows in sorted(groups.items()):
        rows.sort(key=lambda r:r["t"])
        used = set()
        for j,(a,b,c) in enumerate(zip(rows,rows[1:],rows[2:])):
            counts["candidates"] += 1
            if a["label"]!=c["label"] or a["label"]==b["label"]:
                counts["label"] += 1
            elif any(r["v"] is None for r in (a,b,c)):
                counts["count_or_invalid"] += 1
            elif not (0 < b["t"]-a["t"] <= 5 and 0 < c["t"]-b["t"] <= 5):
                counts["onsets"] += 1
            elif max(a["end"],b["end"]) > c["t"]:
                counts["unfinished"] += 1
            else:
                counts["included"] += 1
                triple = (rec[:6], a,b,c)
                sets["all"].append(triple)
                if a["end"] <= b["t"]:
                    sets["nonoverlap"].append(triple)
                keys = {r["k"] for r in (a,b,c)}
                if keys.isdisjoint(used):
                    sets["disjoint"].append(triple)
                    used.update(keys)
                older = next((r for r in reversed(rows[:j]) if r["label"]==b["label"] and
                              r["v"] is not None and r["end"]<=a["t"] and a["t"]-r["t"]<=10), None)
                if older is not None:
                    sets["recent"].append(triple)
                    sets["older"].append((rec[:6],a,older,c))
    require(counts["candidates"] == sum(counts.values())-counts["candidates"],"accounting")
    require(counts["included"]==489, "SS-01 comparability")
    ids = [r["k"] for row in sets["disjoint"] for r in row[1:]]
    require(len(set(ids))==len(ids), "row reused")
    return sets, dict(counts)

def fit(gg,dd,gd,gy,dy):
    """Exact two-predictor simplex solution. g=M-A, d=B-A, y=C-A."""
    div = lambda a,b: np.clip(a/np.maximum(b,1e-24),0.,1.)
    g, d = div(gy,gg), div(dy,dd)
    edge = div(gy-dy+dd-gd,gg+dd-2*gd)
    det = gg*dd-gd**2
    p = (dd*gy-gd*dy)/np.maximum(det,1e-30)
    q = (gg*dy-gd*gy)/np.maximum(det,1e-30)
    z = np.zeros_like(p)
    a,b = np.stack([g,z,edge,p]),np.stack([z,d,1-edge,q])
    cost = gg*a*a + dd*b*b + 2*gd*a*b - 2*gy*a - 2*dy*b
    cost[-1] = np.where((det>0)&(p>=0)&(q>=0)&(p+q<=1),cost[-1],np.inf)
    idx = cost.argmin(axis=0)[None]
    winner = lambda w: np.take_along_axis(w,idx,axis=0)[0]
    return np.stack([z,z,g,winner(a)],axis=-1), np.stack([z,d,z,winner(b)],axis=-1)

def summarize(rows, dim):
    keys = sorted({t[0] for t in rows})
    x = [np.array([[r["v"][dim] for r in t[1:]] for t in rows if t[0]==k]) for k in keys]
    avg = lambda t:t.mean(axis=0)
    def moments(t):
        a,b,c = t.transpose(1,0,2)
        d,y = b-a,c-a
        return np.r_[avg(a),avg(d),avg(y),avg(c),
                     (a*a).mean(),(d*d).mean(),(a*d).mean(),(a*y).mean(),(d*y).mean(),(y*y).mean()]
    return keys,x,np.array([moments(t) for t in x])

def losses(m, multiplicity):
    # Rows are resamples, columns held-out prefixes. Exclude ALL copies.
    w = multiplicity[:,:,None]*(1-np.eye(len(m)))[None,:,:]
    w = w.swapaxes(1,2)
    require((w.diagonal(axis1=1,axis2=2)==0).all() and w.sum(axis=2).min()>0,"isolation")
    train = (w/w.sum(axis=2,keepdims=True))@m
    center = np.split(train[...,:-6],4,axis=-1)[3]
    def products(s):
        a,d,y,_ = np.split(s[...,:-6],4,axis=-1)
        aa,dd,ad,ay,dy,yy = np.moveaxis(s[...,-6:],-1,0)
        dot = lambda v:(center*v).mean(axis=-1)
        return aa+dot(center-2*a),dd+0*dot(center),dot(d)-ad,dot(y)-ay,dy+0*dot(center),yy
    g,b = fit(*products(train)[:5])
    gg,dd,gd,gy,dy,yy = [v[...,None] for v in products(m[None])]
    loss = yy+gg*g*g+dd*b*b+2*gd*g*b-2*gy*g-2*dy*b
    require(loss.min()>-1e-12,"negative squared error")
    rmse = np.sqrt((np.maximum(loss,0)*multiplicity[...,None]).sum(axis=1)/multiplicity.sum(axis=1)[:,None])
    return rmse,loss,g,b

def draws(k):
    # keep delete-one results separate, use identical draws for both local controls
    w = np.random.default_rng(SEED).multinomial(k,np.ones(k)/k,2000)
    return np.vstack([np.ones(k),1-np.eye(k),w[(w>0).sum(axis=1)>=2]])

def validate_grid(groups,weights,errs):
    for j,group in enumerate(groups):
        train = [u for i,u in enumerate(groups) if i!=j]
        center = np.mean([u[:,2].mean(axis=0) for u in train],axis=0)
        def error(u, p, q):
            a,b,c = u.transpose(1,0,2)
            return ((a+p[...,None,None]*(center-a)+q[...,None,None]*(b-a)-c)**2).mean(axis=(-1,-2))
        g,d = weights[0][j],weights[1][j]
        require(np.allclose(error(group,g,d),errs[j],rtol=0,atol=1e-11),"direct held-out residual")
        grid = np.array([(i/10,h/10) for i in range(11) for h in range(11-i)])
        scores = np.mean([error(u,np.r_[g[-1],grid[:,0]],np.r_[d[-1],grid[:,1]]) for u in train],axis=0)
        require(scores[0]<=scores[1:].min()+1e-11, "simplex fit vs grid")
def contrast(series,k):
    return dict(gain=series[0], interval=np.percentile(series[k+1:],[2.5,97.5]).tolist(),
                draws=len(series)-k-1, delete_one=series[1:k+1].tolist())

def analyze(sets):
    results = {}
    original = json.loads((ROOT/PREVIOUS).read_bytes())
    for target,dim,scale in (("rhythm_pp",slice(0,3),100),("duration_ms",slice(3,4),1000)):
        results[target] = res = {}
        pair = {}
        for name,rows in sets.items():
            keys,x,m = summarize(rows,dim)
            k = len(keys)
            if k<3:
                res[name] = dict(n=len(rows),unavailable="fewer than 3 prefixes")
                continue
            scores,err,g,b = losses(m,draws(k))
            if name=="all":
                validate_grid(x,(g[0],b[0]),err[0])
                old = original["all"]["shape" if scale==100 else "duration_s"]["rmse"]
                require(np.allclose(scores[0,:2],[old["own"],old["blend"]],atol=1e-10,rtol=0),"SS-01 reproduction")
            scores *= scale
            res[name] = dict(n=len(rows),prefixes=k,rmse=scores[0].tolist(),
                             improving=int((err[0,:,2]>err[0,:,3]).sum()),
                             folds=[dict(prefix=key,n=len(u),rmse=(scale*np.sqrt(np.maximum(err[0,j],0))).tolist(),
                                         m_weight=g[0,j].tolist(), b_weight=b[0,j].tolist())
                                    for j,(key,u) in enumerate(zip(keys,x))],
                             **contrast(scores[:,2]-scores[:,3],k))
            if name in ("recent","older"):
                pair[name] = keys,scores[:,-1]
        if len(pair)==2:
            k,old = pair["older"]
            require(k==pair["recent"][0], "matched folds")
            require([(r[1]["k"],r[3]["k"]) for r in sets["older"]]==[(r[1]["k"],r[3]["k"]) for r in sets["recent"]], "unpaired control")
            res["older_minus_recent"] = contrast(old-pair["recent"][1],len(k))
    return results

def save(name,data):
    (OUT/name).write_bytes((json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False)+"\n").encode())

def verify(reference,current):
    if isinstance(reference,dict):
        require(reference.keys()==current.keys(),"replay fields")
        for k in reference: verify(reference[k],current[k])
    elif isinstance(reference,list):
        require(len(reference)==len(current),"replay lengths")
        for a,b in zip(reference,current):verify(a,b)
    elif isinstance(reference,float):
        require(abs(reference-current)<=1e-7,"replay tolerance")
    else:
        require(reference==current,"replay mismatch")

def main():
    start = time.monotonic()
    OUT.mkdir(exist_ok=True,parents=True)
    require(not any(OUT.iterdir()),"use a clean run/evidence directory to preserve prior evidence")
    rec = dict(classification="exploratory",date_utc=datetime.now(timezone.utc).isoformat(),
               command="python whale.py",commit=git(ROOT,"rev-parse","HEAD"),python=platform.python_version(),
               numpy=np.__version__,platform=platform.system(),seed=SEED,run=os.getenv("GITHUB_RUN_ID","local"),
               inputs={n:sha((ROOT/n).read_bytes()) for n in [PLAN,PIN,"whale.py",PREVIOUS]})
    summary = ""
    try:
        rec["stage"] = "preflight"
        require(np.__version__=="2.1.3","NumPy version")
        for n in rec["inputs"]:
            require(git(ROOT,"rev-parse","HEAD:"+n)==git(ROOT,"hash-object","--no-filters",n),"uncommitted input "+n)
        raw,rec["dataset"] = acquire()
        sets,counts = select(read_rows(raw))
        rec["stage"] = "analysis"
        for p,q in ((.35,.2),(1.,0.),(0.,1.),(.5,.5),(0.,0.)):
            g,b = fit(*[np.array([v]) for v in (1.,1.,0.,p,q)])
            require(abs(g[0,-1]-p)+abs(b[0,-1]-q)<1e-12,"synthetic recovery")
        stats = analyze(sets)
        data = dict(counts=counts,models=["A","AB","AM","AMB"],scores=stats)
        save("results.json",data)
        ref = ROOT/"results/SS-03/results.json"
        if ref.exists():
            rec["stage"] = "replay"
            rec["reference_sha256"] = sha(ref.read_bytes())
            verify(json.loads(ref.read_bytes()),data)
        rec["stage"] = "complete"
        save("validation_summary.json",dict(input="gitlink, origin, commit, CSV tree and SHA-256, schema and selection",
            fit="synthetic recovery, no train-test overlap, disjoint control, direct held-out loss and training grid on both primary outcomes",
            prior="both original outcomes within 1e-10", replay="within 1e-7" if ref.exists() else "first calculation"))
        summary="# SS-03 · Exploratory timing comparison\n\nLower error is better. A positive gain favors adding the adjacent call. Ranges resample whole recording prefixes.\n\n"
        for key,r in stats.items():
            t = r["all"]
            summary+=f"**{key}** · {t['n']} triples, {t['prefixes']} prefixes. Gain {t['gain']:.4f}, 95% range [{t['interval'][0]:.4f}, {t['interval'][1]:.4f}].\n\n"
            if "older_minus_recent" in r:
                summary+=f"Matched recent over older gain {r['older_minus_recent']['gain']:.4f} on {r['recent']['n']} triples.\n\n"
        summary+="Rhythm is in percentage points of span. Duration is in milliseconds. Calls may share contexts and labels. No test of meaning or causation.\n"
    except Exception as exc:
        rec["error"] = str(exc)
        summary = f"# SS-03 · Incomplete\n\nFailed during {rec['stage']}. Treat this run as invalid.\n"
        raise
    finally:
        rec["seconds"] = time.monotonic()-start
        save("manifest.json",rec)
        (OUT/"summary.md").write_bytes(summary.encode())
        (OUT/"SHA256SUMS").write_bytes("".join(f"{sha(p.read_bytes())}  {p.name}\n" for p in sorted(OUT.iterdir())).encode())
        if "GITHUB_STEP_SUMMARY" in os.environ:
            with open(os.environ["GITHUB_STEP_SUMMARY"],"a",encoding="utf8") as f:f.write(summary)
        print(summary)

if __name__=="__main__":
    main()
