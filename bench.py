"""Generate a phone-sized instrument with no network dependencies."""
from run import *
page="""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' file: data:">
<title>Sweet Signals · A small laboratory</title>
<style>
*{box-sizing:border-box}body{background:radial-gradient(ellipse at 76% 0,#342647,transparent 55%),#071829;color:#f7eedc;font:17px/1.5 'Segoe UI',system-ui,sans-serif;margin:0;letter-spacing:.007em;--a:#7de5dd;--b:#ffc78a}
main{max-width:850px;margin:auto;padding:2rem clamp(13px,5vw,44px)}
h1,h2{font-family:Georgia,serif;font-weight:normal;line-height:1.12;margin:.5em 0 .26em}h1{font-size:clamp(43px,8vw,72px);font-style:italic}h2{font-size:clamp(29px,4vw,38px)}
p{margin:.74rem 0}small,footer,.small{font-size:14px;color:#c6cddd}
em{color:var(--a);font-style:normal}strong{color:var(--b)}section,footer{border-top:1px solid #716157;margin-top:2rem;padding-top:1.45rem}
.k{font-size:12px;color:var(--b);letter-spacing:.18em;text-transform:uppercase;font-weight:600}
a{color:var(--a);text-underline-offset:4px}button,select,input{font:inherit;color:inherit;background:#142942;border:1px solid #52748c;border-radius:8px;padding:9px 12px}
button{cursor:pointer}button:first-child{color:#081d2a;background:var(--a);border:0;font-weight:600}
button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid var(--b);outline-offset:2px}
svg{width:100%;display:block;overflow:visible}svg text{font-family:Georgia;fill:#e7e3ce}
.actions{display:flex;align-items:center;gap:.68rem;flex-wrap:wrap;margin:.75rem 0}label{display:block;color:#c6cddd}
.sliders{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(210px,1fr))}input[type=range]{width:100%;accent-color:var(--a);padding:.5rem 0}
input[type=text]{width:100%;display:block;font-family:monospace;margin:.38rem 0 .68rem;padding:.8rem .72rem}
output{color:var(--b);font-variant-numeric:tabular-nums}
.readout{background:#0e2539;border-radius:14px;border:1px solid #304765;padding:12px 16px;margin:1.1rem 0}
summary{color:var(--b);cursor:pointer}details{padding:.67rem 0}table{width:100%;text-align:left;border-collapse:collapse;font-size:15px}td,th{border-bottom:1px solid #325068;padding:.375em}
</style>
<main>
<div class=k>One Eleven Sweet Street &nbsp; ✦ &nbsp; Field notebook 01</div>
<h1>Sweet Signals</h1>
<p>Can a sweet keep time? Follow five clicks from a recorded sperm whale exchange to a dissolving sculpture, then try to read the rhythm back.</p>
<section><div class=k>01 &nbsp; Eastern Caribbean</div><h2>Two voices, three codas</h2>
<p>Each mark is one click. The two lanes show local caller labels in a single exchange. A coda is a short group of clicks. The film stretches all the intervals by the same factor.</p>
<svg id="score" viewBox="0 0 680 143" role="img" aria-label="Two rows of clicks over about 4.78 seconds"></svg>
<div class=actions><button id="go">Follow the lights</button><select id="speed" aria-label="Speed"><option value="4.86">Film pace · 4.86× slower</option><option value="1">Original timing</option></select></div>
<p class=small>The pulses use published timings. No animal sounds are played or transmitted. The story is imaginary. No words have been decoded.</p>
<details><summary>Did the next rhythm follow the partner?</summary>
<p>In 489 eligible sequences across 17 recording prefixes, adding the partner to the animal’s own previous rhythm reduced prediction error from 2.48% to 2.35% of a coda. The uncertainty interval for the improvement includes zero. Duration prediction was slightly worse. A local timing control is worth following up in independent recordings.</p></details></section>
<section><div class=k>02 &nbsp; Prototype</div><h2>Five lanterns on each wing</h2>
<p>Thinner windows open sooner in a simple model of surface retreat. One side can run ahead. Matched windows let us correct a steady gradient. Slide the controls to see where that trick breaks.</p>
<svg id="sweet" viewBox="0 0 680 264" role="img" aria-label="Two mirrored wings, ten signal windows and four reference windows"></svg>
<div class=sliders><label>Left to right gradient &nbsp; <output id="gval"></output><input id="g" type="range" min="-35" max="35" value="25"></label>
<label>Curvature &nbsp; <output id="kval"></output><input id="curve" type="range" min="-20" max="30" value="0"></label></div>
<label>Immersion time &nbsp; <output id="tval"></output><input id="tm" type="range" min="0" max="90" step=".1" value="22"></label>
<p class=small>Illustration at 0.070 mm/s combined retreat with no random noise. Full opening turns the dot white. The simulation in the research record includes noise. Neither is a tested recipe.</p>
<div class="actions"><button id="use">Load simulated times</button><a href="prototype/References.svg">Dimension guide</a></div>
</section>
<section><div class=k>03 &nbsp; Measurement</div><h2>Read your own timestamps</h2>
<p>Enter elapsed seconds from a fixed backlit view. Time the first opening in each window, from center outward on both wings. Use the same start frame. For the 14-window design, add the two upper reference readings per side, inner first.</p>
<label>Left wing · five times<input id="left" type="text" autocomplete="off" placeholder="Five seconds values"></label>
<label>Right wing · five times<input id="right" type="text" autocomplete="off"></label>
<label>References · left inner, left outer, right inner, right outer<input id="clocks" type="text" autocomplete="off" placeholder="Optional"></label>
<div class=actions><button id="calculate">Read rhythm</button><button id="clear">Clear</button></div>
<div class=readout aria-live="polite" id="result">Waiting for times.</div>
<p class=small>Times stay in the page. The numbers are elapsed times in seconds. RMSE measures the average size of a timing error at the three internal clicks relative to the observed first-to-last span. Do not sort out-of-order values. Record a missing window as a failed trial.</p>
</section>
<footer><p>SS-01 and SS-02 · exploratory work. Source exchange sw061b001_7071. Timings from <a href="https://github.com/pratyushasharma/sw-combinatoriality">Sharma and colleagues</a>. See the adjacent README and results for the plans, code, assumptions and limitations. Use the <a href="prototype/Plan.svg">10-window plan</a> for the simpler design.</p></footer>
</main><script>
const S=@SIGNAL@,get=id=>document.getElementById(id),data=S.dialogue,phase=data[0].phase;
const pct=x=>(x*100).toFixed(2)+'%',X=S.x_mm;
const map=(a,f)=>a.map(f).join(''),pad=x=>x.toFixed(3);
const events=data.flatMap((r,i)=>r.phase.map((p,j)=>({x:r.onset-data[0].onset+p*r.duration,y:i%2,j})));
function plot(){
 get('score').innerHTML=[0,1].map(j=>`<text x="0" y="${41+62*j}" font-size="22">${j?'B':'A'}</text><path d="M34 ${34+62*j}h632" stroke="#587285"/>`).join('')+map(events,(e,k)=>`<circle id="pt${k}" cx="${44+126*e.x}" cy="${34+62*e.y}" fill="${e.y?'#ffc589':'#7de5dd'}" r="7"/>`)+`<path id="head" stroke="#fff" d="M44 10V118"/><text x="44" y="140" font-size="18">0 s</text><text x="646" y="140" text-anchor="end" font-size="18">4.78 s</text>`;
}
let ticket=0;
function play(){
 const id=++ticket,begin=performance.now(),scale=+get('speed').value;
 function step(now){
  if(id!==ticket)return;
  const t=(now-begin)/1000/scale;
  get('head').setAttribute('transform','translate('+126*Math.min(t,4.78)+' 0)');
  events.forEach((e,k)=>get('pt'+k).setAttribute('r',String(7+7*Math.exp(-(((t-e.x)/.051)**2)))));
  if(t<4.99)requestAnimationFrame(step)
 }
 requestAnimationFrame(step)
}
function simulated(){
 const g=+get('g').value/100,k=+get('curve').value/100;
 const time=(x,h)=>h/(.07*(1+g*x/34+k*(x/34)**2));
 return [-1,1].map(d=>[...X.map((x,i)=>time(d*x,S.web_mm[i])),time(d*11,2),time(d*31,2)])
}
function draw(){
 const times=simulated(),t=+get('tm').value;
 get('gval').textContent=get('g').value+'%';get('kval').textContent=get('curve').value+'%';get('tval').textContent=t.toFixed(1)+' s';
 get('sweet').innerHTML=map([-1,1],(d,j)=>{
 let shape=[];
 for(const dir of [1,-1])for(let i=0;i<79;i++){
 const x=(dir>0?i:78-i)*.5;
 const y=dir>0?4+15*Math.exp(-(((x-25)/14)**2))+2*Math.exp(-((x/3)**2)): -4-8*Math.exp(-(((x-15)/12)**2))-2*Math.exp(-((x/3)**2));
 shape.push((340+8*x*d)+','+(157-7.7*y))
 }
 return `<polygon points="${shape.join(' ')}" fill="#193e53" stroke="#c69a61" stroke-width="2"/>`+map([...X,11,31],(x,i)=>{
 const r=times[j][i],on=t>=r;
 return `<g transform="translate(${340+d*x*8} ${i<5?157:111})"><circle r="18" fill="${on?'#fff8dd':i<5?'#cd7656':'#13697b'}" stroke="#ffe1a1"/><circle r="${Math.min(15,15*t/r)}" fill="${on?'#fff8dd':'#ffcc86'}"/><text y="6" text-anchor="middle" style="fill:#112233;font-size:18px">${i<5?i+1:'R'}</text></g>`
 })
 })
}
function decode(l,r,ref){
 const pair=l.map((a,j)=>2*a*r[j]/(a+r[j]));
 const rows=[['One wing',l],['Mirror pair',pair]];
 if(ref){
 const a=1/ref[0]+1/ref[2],b=1/ref[1]+1/ref[3];
 const z=pair.map((t,j)=>t*(a+(b-a)*(X[j]**2-121)/840));
 if(z.some(v=>v<=0))throw Error('The references predict a nonpositive rate. Check the model and timestamps.');
 rows.push(['Calibrated',z])
 }
 return rows.map(([label,v])=>{
 if(v[4]<=v[0])return {label,error:'Reversed endpoints'};
 let p=v.map(a=>(a-v[0])/(v[4]-v[0]));
 return {label,p,ordered:p.every((v,j)=>j===0||v>p[j-1]),rms:Math.sqrt(p.slice(1,4).reduce((s,v,j)=>s+(v-phase[j+1])**2,0)/3)}
 })
}
function parse(id,n){
 let a=get(id).value.trim().split(/[, ]+/).map(Number);
 if(a.length!==n||a.some(x=>!Number.isFinite(x)||x<=0))throw Error('Check '+id+'. Enter '+n+' positive elapsed times in seconds.');
 return a
}
function read(){
 try{
 const results=decode(parse('left',5),parse('right',5),get('clocks').value.trim()?parse('clocks',4):null);
 get('result').innerHTML='<table><tr><th>Method</th><th>RMSE</th><th>Order</th></tr>'+map(results,r=>'<tr><td>'+r.label+'</td><td>'+(r.error?'—':pct(r.rms))+'</td><td>'+(r.error||(r.ordered?'Intact':'Lost'))+'</td></tr>')+'</table><p class="small">Target &nbsp; '+phase.map(pad).join(' · ')+'</p>'+map(results,r=>r.p?'<p class="small">'+r.label+' &nbsp; '+r.p.map(pad).join(' · ')+'</p>':'')
 }catch(e){get('result').textContent=e.message}
}
function use(){
 let [l,r]=simulated();
 get('left').value=l.slice(0,5).map(pad).join(' ');
 get('right').value=r.slice(0,5).map(pad).join(' ');
 get('clocks').value=[...l.slice(5),...r.slice(5)].map(pad).join(' ');
 read()
}
plot();draw();use();
get('go').onclick=play;get('use').onclick=use;get('calculate').onclick=read;
for(const x of ['g','curve','tm'])get(x).oninput=draw;
for(const x of ['left','right','clocks'])get(x).oninput=()=>get('result').textContent='Read the edited times to update.';
get('clear').onclick=()=>{for(let k of ['left','right','clocks'])get(k).value='';get('result').textContent='Waiting for times.'}
</script></html>"""
(HERE/'bench.html').write_text(page.replace('@SIGNAL@',(OUT/'signal.json').read_text()),encoding='utf8')
