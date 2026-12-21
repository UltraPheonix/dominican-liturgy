import sys,json,glob,os,re
from playwright.sync_api import sync_playwright
B="http://127.0.0.1:8795/"
pages=sorted(os.path.basename(p) for p in glob.glob('/tmp/wt-qc/*.html'))
sizes=[tuple(map(int,x.split('x'))) for x in os.environ.get('SZ','360x740').split(',')]
JS=r"""()=>{
const out={};const vw=innerWidth;
out.scrollW=document.documentElement.scrollWidth;out.vw=vw;
out.title=document.title;
const ids={};document.querySelectorAll('[id]').forEach(e=>ids[e.id]=(ids[e.id]||0)+1);
out.dupIds=Object.entries(ids).filter(x=>x[1]>1).map(x=>x[0]);
out.imgNoAlt=[...document.images].filter(i=>!i.hasAttribute('alt')).map(i=>i.src.slice(-40));
const vis=e=>{const r=e.getBoundingClientRect();const s=getComputedStyle(e);return r.width>0&&r.height>0&&s.visibility!='hidden'&&s.display!='none'};
out.noName=[...document.querySelectorAll('button,[role=button],a[href],select,input:not([type=hidden])')].filter(vis).filter(e=>{
 const n=(e.getAttribute('aria-label')||e.innerText||e.value||e.title||'').trim()||(e.labels&&e.labels.length&&e.labels[0].innerText.trim())||e.getAttribute('aria-labelledby')||e.getAttribute('placeholder');return !n}).map(e=>e.outerHTML.slice(0,100));
out.small=[...document.querySelectorAll('button,[role=button],a[href],select,input:not([type=hidden]),summary,[role=tab]')].filter(vis).map(e=>{const r=e.getBoundingClientRect();return [e,r]}).filter(([e,r])=>(r.width<40||r.height<40)&&!(getComputedStyle(e).display=='inline'&&e.closest('p,li,td,span,div.note'))).map(([e,r])=>(e.tagName+'#'+e.id+'.'+(e.className+'').slice(0,30)+' '+Math.round(r.width)+'x'+Math.round(r.height)+' "'+(e.innerText||e.getAttribute('aria-label')||'').trim().slice(0,20)+'"'));
out.wide=[...document.querySelectorAll('body *')].filter(vis).filter(e=>{const r=e.getBoundingClientRect();return r.right>vw+2&&!e.closest('[style*=overflow],pre,table')&&getComputedStyle(e).position!='fixed'}).slice(0,6).map(e=>e.tagName+'#'+e.id+'.'+(e.className+'').slice(0,30)+' r='+Math.round(e.getBoundingClientRect().right));
const hs=[...document.querySelectorAll('h1,h2,h3,h4,h5,h6')].filter(vis).map(h=>+h.tagName[1]);
out.h1=hs.filter(x=>x==1).length;let skip=[];for(let i=1;i<hs.length;i++)if(hs[i]>hs[i-1]+1)skip.push(hs[i-1]+'>'+hs[i]);out.hskip=skip.slice(0,5);
// clipped text
out.clip=[...document.querySelectorAll('button,a,h1,h2,h3,label,summary,.tab,[role=tab]')].filter(vis).filter(e=>e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).overflow!='visible').slice(0,6).map(e=>e.tagName+'.'+(e.className+'').slice(0,25)+' "'+(e.innerText||'').trim().slice(0,25)+'" '+e.scrollWidth+'>'+e.clientWidth);
// fixed bars
out.fixed=[...document.querySelectorAll('body *')].filter(e=>{const s=getComputedStyle(e);return (s.position=='fixed'||s.position=='sticky')&&vis(e)}).map(e=>{const r=e.getBoundingClientRect();return e.tagName+'#'+e.id+'.'+(e.className+'').slice(0,20)+' top'+Math.round(r.top)+' h'+Math.round(r.height)+' w'+Math.round(r.width)}).slice(0,8);
// contrast
function lum(c){c=c.map(v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)});return .2126*c[0]+.7152*c[1]+.0722*c[2]}
function parse(s){const m=s.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(/[ ,\/]+/).filter(Boolean).map(Number);return [p[0],p[1],p[2],p.length>3?p[3]:1]}
function bg(e){let layers=[];while(e){const c=parse(getComputedStyle(e).backgroundColor);if(c&&c[3]>0){layers.push(c);if(c[3]>=1)break}e=e.parentElement}
 let base=[255,255,255];for(let i=layers.length-1;i>=0;i--){const c=layers[i];base=[0,1,2].map(k=>c[k]*c[3]+base[k]*(1-c[3]))}return base}
const bad=[];const seen=new Set();
const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let n;
while(n=w.nextNode()){const t=n.textContent.trim();if(t.length<2)continue;const e=n.parentElement;if(!e||!vis(e)||seen.has(e))continue;seen.add(e);
 const s=getComputedStyle(e);if(+s.opacity==0)continue;const fg=parse(s.color);if(!fg)continue;const b=bg(e);
 const a=fg[3];const f=[0,1,2].map(k=>fg[k]*a+b[k]*(1-a));const L1=lum(f),L2=lum(b);const cr=(Math.max(L1,L2)+.05)/(Math.min(L1,L2)+.05);
 const size=parseFloat(s.fontSize);const large=size>=24||(size>=18.66&&+s.fontWeight>=700);
 if(cr<(large?3:4.5)&&getComputedStyle(e).backgroundImage=='none')bad.push([cr.toFixed(2),e.tagName+'.'+(e.className+'').slice(0,25),t.slice(0,25)])}
bad.sort((a,b)=>a[0]-b[0]);out.contrast=bad.length;out.contrastTop=bad.slice(0,4);
return out}"""
def run(mode,pg_filter=None):
    res={}
    with sync_playwright() as p:
        b=p.chromium.launch()
        for (w,h) in sizes:
          for scheme in mode:
            ctx=b.new_context(viewport={'width':w,'height':h},color_scheme=scheme,has_touch=w<800,is_mobile=w<800)
            ctx.add_init_script("try{localStorage.setItem('seenNew','2026-12-13');localStorage.setItem('tourDone','1');localStorage.setItem('welDone','1')}catch(e){}")
            for pg in pages:
                if pg_filter and pg not in pg_filter: continue
                page=ctx.new_page();errs=[];fails=[]
                page.on('pageerror',lambda e:errs.append(str(e)[:150]))
                page.on('console',lambda m:errs.append('console:'+m.text[:150]) if m.type=='error' else None)
                page.on('requestfailed',lambda r:fails.append(r.url[-60:]))
                page.on('response',lambda r:fails.append(str(r.status)+' '+r.url[-60:]) if r.status>=400 else None)
                try:
                    page.goto(B+pg,wait_until='load',timeout=30000);page.wait_for_timeout(2500)
                    r=page.evaluate(JS);r['errs']=errs[:5];r['fails']=fails[:5]
                    if scheme=='light' or w==390: page.screenshot(path=f'/tmp/qc/out/ui/s/{pg[:-5]}_{w}_{scheme}.png',full_page=False)
                except Exception as ex: r={'EXC':str(ex)[:200]}
                res[f'{pg}|{w}|{scheme}']=r;page.close()
            ctx.close()
        b.close()
    return res
if __name__=='__main__':
    r=run(os.environ.get('SC','light').split(','),sys.argv[1:] or None)
    json.dump(r,open('/tmp/qc/out/ui/audit_'+os.environ.get('TAG','x')+'.json','w'),indent=1)
