// every score of the site drawn in the four notations: the same notes, the same words, nothing outside the staff, no error
const {chromium}=require('playwright'),fs=require('fs');const W='/tmp/wt-push2/';
const files=[...fs.readdirSync(W+'data/chant/op').filter(f=>/\.gabc$/.test(f)).map(f=>'data/chant/op/'+f),...fs.readdirSync(W+'gabc').filter(f=>/\.gabc$/.test(f)).map(f=>'gabc/'+f)];
const step=+process.argv[2]||1,off=+process.argv[3]||0;const F=files.filter((f,i)=>i%step===off%step);
(async()=>{const b=await chromium.launch();const combos=process.argv[4]==='a'?[['',''],['1862','old']]:[['1862',''],['','old']],R={};
for(const [rh,lk] of combos){const out={};let errN=0;for(let part=0;part<F.length;part+=480){const c=await b.newContext({viewport:{width:1000,height:700}});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(String(e)));p.on('console',m=>{if(m.type()==='warning'||m.type()==='error')errs.push(m.text().slice(0,160))});
await p.addInitScript(([rh,lk])=>{localStorage.setItem('chantRhythm',rh);localStorage.setItem('chantLook',lk)},[rh,lk]);
await p.goto('http://127.0.0.1:8791/about.html');for(const s of ['js/exsurge.min.js','js/flats.js','js/play.js','js/chant.js'])await p.addScriptTag({url:s});
await p.evaluate(async()=>{await exsurge.opReady;await document.fonts.load("21px 'Crimson Text'")});
for(let i=part;i<Math.min(F.length,part+480);i+=60){Object.assign(out,await p.evaluate(async fs=>{const d=document.createElement('div');d.className='chant';d.style.width='700px';document.body.appendChild(d);const o={};
const key=s=>s.normalize('NFD').toLowerCase().replace(/[^a-zæœ]/g,'');
for(const f of fs){let g=await (await fetch(f)).text();const id=f.replace(/^.*\/|\.gabc$/g,'');if(window.Jandel&&Jandel.on())g=Jandel.mark(g,id);const h=g.lastIndexOf('%%')<0?'':g.slice(0,g.lastIndexOf('%%'));g=g.slice(g.lastIndexOf('%%')+ (g.lastIndexOf('%%')<0?1:2));const op=/office-part:\s*([^;\n]*)/.exec(h);
for(const w of [340,700]){d.innerHTML='';d.style.width=w+'px';try{await OPChant.render(d,g,{now:true,keepTP:true,dropCap:true,label:'Ant.',mode:'4',mel:!/^(Toni|Praef|Versus|Lit|Pater|Pax|Praec)/.test(op?op[1]:'')});}catch(e){o[f]=['ERR '+e];continue}
const S=[...d.querySelectorAll('.line svg')];let mx=0;S.forEach(s=>{const vb=s.getAttribute('viewBox').split(' ').map(Number),B=s.getBBox();mx=Math.max(mx,(B.x+B.width)-vb[2]);});
const pn=new Set([...d.querySelectorAll('.pn')].map(x=>(/pn(\d+)/.exec(x.getAttribute('class'))||[])[1]));
(o[f]=o[f]||[]).push([S.length,pn.size,key([...d.querySelectorAll('text.lyric,text.dropCap')].map(t=>t.textContent).join('')),Math.round(mx),!!d.querySelector('.jd'),!!d.querySelector('.jd-note'),d.querySelector('.o-msg')?1:0,Math.round(d.offsetHeight)]);}
}d.remove();return o},F.slice(i,i+60)));}errN+=errs.length;if(errs.length)console.log([...new Set(errs)].slice(0,3));await c.close();}
R[rh+'/'+lk]=out;console.log(rh+'/'+lk,Object.keys(out).length,'errors',errN);}
fs.writeFileSync('/tmp/qc/jd2/res'+(process.argv[4]||'')+'.json',JSON.stringify(R));await b.close()})();
