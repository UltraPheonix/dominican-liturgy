// dump: for ids matching argv[2] regex: id page | Latin | ordo directions citing it
global.window=global; require('/home/claude/dominican-liturgy/data/ordo.js');
const fs=require('fs');
const paras=fs.readFileSync('/home/claude/dominican-liturgy/tools/handoff/scratch/rubric_audit/paras.tsv','utf8').split('\n').filter(Boolean).map(l=>l.split('\t'));
const by={};
for(const sec in ORDO){const S=ORDO[sec]; for(const f of ['lines','adv']) (S[f]||[]).forEach((o,i)=>{ if(o.ref) for(const r of o.ref){(by[r]=by[r]||[]).push(`${sec}.${f}[${i}] m=${o.m||'*'} if=${o.if||''} | ${o.r||((o.w||'')+': '+o.la)}`);} });}
const re=new RegExp(process.argv[2]);
for(const [id,pg,la] of paras){ if(!re.test(id)) continue;
  console.log(`\n### ${id} (p.${pg})\n${la}`);
  // dedupe identical adv/lines
  const seen=new Set();
  for(const l of by[id]||[]){const k=l.replace(/^\w+\.(lines|adv)\[\d+\]/,''); if(seen.has(k)) continue; seen.add(k); console.log('  > '+l);} }
