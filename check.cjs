// Exercise the instrument offline with element stand-ins. No browser or microphone.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const html=fs.readFileSync(__dirname+'/bench.html','utf8');
const pool={},get=id=>pool[id]??={setAttribute(k,v){this[k]=v},value:'',innerHTML:''};
for(const m of html.matchAll(/id="(.*?)"[^>]*?value="([^"]*)"/g))get(m[1]).value=m[2];
get('speed').value='4.86';get('curve').value='20';get('g').value='25';
const context={document:{getElementById:get},performance:{now:()=>0},requestAnimationFrame:f=>f(30000)};
vm.createContext(context);
vm.runInContext(html.split('<script>')[1].split('</script>')[0],context);
assert.equal(vm.runInContext('events.length',context),15);
assert.equal(vm.runInContext('Math.round(1000*events[14].x)',context),4778);
get('go').onclick();assert(get('head').transform);
assert(get('result').innerHTML.includes('Calibrated'));
const values=vm.runInContext('(()=>{let [l,r]=simulated();return decode(l.slice(0,5),r.slice(0,5),l.slice(5).concat(r.slice(5)))})()',context);
assert(values[2].rms<.01 && values[1].rms>.05);
get('clocks').value='';get('calculate').onclick();assert(!get('result').innerHTML.includes('Calibrated'));
get('left').value='0 1';get('calculate').onclick();assert(get('result').textContent.includes('positive'));
get('clear').onclick();assert.equal(get('right').value,'');
console.log('Renderer controls, 15 pulses, ideal timing, 10/14 window inputs and invalid data passed.');
