// Every Mass of the site opened as a low Mass (1939) and its parts noted: which Masses have a part less or more than the common form?
// node tools/check/mass_parts.js [SITE]   (3 minutes; server on 8791). Each rare form is to be explained or mended.
// Found with it on 25 Dec 2026: 10 Sept. (St Nicholas of Tolentine) had no Introit and no Gradual; Bl. Innocent V (22 June) no Alleluia.
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const W=fs.readFileSync(__dirname+'/../../data/masses.js','utf8');
const D=(new Function(W.replace('var DOMINICAN','var X')+';return X'))();const keys=[];D.sections.forEach(s=>s.items.forEach(k=>{if(keys.indexOf(k)<0)keys.push(k)}));console.log(keys.length);
const out={};let i=0;const t0=Date.now();
const wk=async()=>{const c=await b.newContext({viewport:{width:1300,height:900}});await c.addInitScript(()=>{localStorage.setItem('welcomed','1')});const p=await c.newPage();let er=[];p.on('pageerror',e=>er.push(e.message));
while(i<keys.length){const k=keys[i++];er=[];try{await p.goto((process.argv[2]||'http://127.0.0.1:8791')+'/index.html?n='+i+'#'+encodeURIComponent(k)+'&ordo=low&cal=1939',{waitUntil:'domcontentloaded'});
let r=null,q=null;for(let j=0;j<14;j++){await p.waitForTimeout(250);r=await p.evaluate(()=>{const m=document.querySelector('#mass');if(!m)return null;return {t:(document.querySelector('h1')||{}).textContent,S:[...m.querySelectorAll('section')].map(s=>{const h=s.querySelector('h2');return [h?h.textContent.trim():'',s.innerText.length,/Loading|undefined|NaN|\[object/.test(s.innerText)?1:0,[...s.querySelectorAll('.en,.m-en,.en-text,[lang=en]')].reduce((a,e)=>a+e.textContent.length,0)]})}});if(r&&q&&JSON.stringify(r)===q&&r.S.some(x=>/Canon/.test(x[0])))break;q=JSON.stringify(r)}
out[k]={r,er}}catch(e){out[k]={x:String(e).slice(0,100)}}}
await c.close()};
await Promise.all([wk(),wk(),wk()]);const H={};for(const k in out){const o=out[k];if(o.x||o.er.length)console.log('ERROR',k,o.x||o.er[0]);const f=(o.r?o.r.S:[]).map(x=>x[0]).filter(Boolean).join(' / ');(H[f]=H[f]||[]).push(k)}
const L=Object.entries(H).sort((a,b)=>b[1].length-a[1].length),B=L[0][0].split(' / ');for(const [f,ks] of L){const S=f.split(' / ');console.log(ks.length,ks.slice(0,6).join(' '),'| without:',B.filter(x=>!S.includes(x)).join(', '),'| with:',S.filter(x=>!B.includes(x)).join(', '))}
await b.close()})();
