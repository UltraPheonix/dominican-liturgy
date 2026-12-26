global.window={};require('/tmp/wt-push2/data/holyweek.js');const H=window.HOLYWEEK;const k=process.argv[2];
const sh=(t,n)=>(t||'').replace(/\s+/g,' ').slice(0,n||150);
for(const d of k?[k]:Object.keys(H)){const D=H[d];console.log('=====',d,Object.keys(D).join(','));for(const x of Object.keys(D))if(x!=='sections')console.log('  ',x,JSON.stringify(D[x]).slice(0,400));
for(const s of D.sections||[]){console.log(' --',s.at,s.la,'|',s.en,'|',(s.lines||[]).length,Object.keys(s).join(','));if(k)for(const l of s.lines||[])console.log('     ',Object.keys(l).join('/'),l.g||'',l.w||'',sh(l.r||l.read||l.la||l.n||l.h||JSON.stringify(l)),'||',sh(l.en,60))}}
