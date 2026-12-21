import sys; sys.path.insert(0,'/tmp/qc/out/options')
from sim import *
import functools
out=collections.defaultdict(list)
matrix={}   # (rite,date,hour) -> dict combo -> status
COMBOS=list(itertools.product([0,1],[0,1],[0,1],[0,1]))  # alone,priest,full,next
def cname(c): return ''.join(n if v else '.' for n,v in zip('apfn',c))
DV=re.compile(r'^<r>℣\.</r> (?:D[óo]minus vob[íi]scum|The Lord be with you)',re.M)
EX=re.compile(r'^<r>℣\.</r> (?:D[óo]mine,? ex[áa]udi|Lord, hear my prayer)',re.M)
def process(rite):
    base=RITES[rite]; sh=load_shards(base); common=json.load(open(W+base+'common.json'))
    files=sorted(glob.glob(W+base+'20*/*.json'))
    stat=collections.Counter()
    for f in files:
        date=f[-15:-11]+'-'+f[-10:-5]
        day=json.load(open(f)); miss=[]
        cache={}
        def exp(id):
            if id not in cache:
                raw=day['b'].get(id) if id in day['b'] else common.get(id,'')
                cache[id]=(raw,expand(raw,sh,miss))
            return cache[id]
        for h in HOURS:
            rows=day['h'].get(h)
            if not rows:
                out['hour_missing'].append((rite,date,h,'','no rows')); continue
            sigs={}
            for c in COMBOS:
                alone,priest,full,nxt=c
                tot=0; la_all=[]; en_all=[]; mism=0; nrows=0; emptyhead=[]; leftover=[]
                for r in rows:
                    cl=[]
                    for id in r[:2]:
                        raw,lines=exp(id) if id else ('',[])
                        res=[]
                        for l in lines:
                            m=FL.match(l)
                            if m and not ok(m.group(1),alone,priest,full,nxt): continue
                            l=FL.sub('',l)
                            if not full: l=CAER.sub('',l,count=1)
                            res.append(l)
                        head=''
                        if res and res[0].startswith('<h>'): head=re.sub(r'</?h>','',res.pop(0)).strip()
                        while res and not res[0].strip(): res.pop(0)
                        while res and not res[-1].strip(): res.pop()
                        cl.append((head,res,raw))
                    (lh,ll,lraw),(eh,el,eraw)=cl
                    if not ll and '⟦' in lraw and not (lh or eh): continue
                    if (lh or eh) and not ll and not el: emptyhead.append(lh or eh)
                    if ll and el and len(ll)!=len(el): mism+=1
                    elif ll and not el and eraw.strip(): mism+=1
                    elif el and not ll: mism+=1
                    la_all+=ll; en_all+=el; nrows+=1
                    for l in ll+el:
                        if '⟦' in l or '⟧' in l or (not full and '⟨' in l): leftover.append(l[:80])
                txt='\n'.join(la_all)
                sigs[c]=dict(n=len(la_all),dv=len(DV.findall(txt)),ex=len(EX.findall(txt)),mism=mism,eh=len(emptyhead),lo=len(leftover),
                             last=(la_all[-1][:60] if la_all else ''),tail='|'.join(x[:50] for x in la_all[-3:]),bd=len(re.findall('Benedic[áa]mus D[óo]mino',txt)),fa=len(re.findall('Fid[ée]lium [áa]nim',txt)),ord=len(re.findall('<h>Oratio|Oratio',txt)),ex2=0)
                if not la_all: out['empty_hour'].append((rite,date,h,cname(c),''))
                for x in emptyhead: out['empty_heading'].append((rite,date,h,cname(c),x))
                for x in leftover[:2]: out['leftover_marker'].append((rite,date,h,cname(c),x))
            matrix[(rite,date,h)]=sigs
        if miss: out['unresolved_psalm_ref'].append((rite,date,'',''," ".join(sorted(set(miss))[:5])))
        stat['days']+=1
    return stat
import pickle
for rite in ('1954','1909'):
    print(rite,process(rite),flush=True)
pickle.dump(dict(matrix),open('/tmp/qc/out/options/matrix.pkl','wb'))
pickle.dump(dict(out),open('/tmp/qc/out/options/issues.pkl','wb'))
for k,v in out.items(): print(k,len(v),v[:3])
