import json,glob,re,collections
W='/tmp/wt-posture'
def days(rite,W=W):
    base=W+'/data/'+('office1909' if rite=='1909' else 'office')
    C=json.load(open(base+'/common.json',encoding='utf-8')) if rite=='1909' else {}
    for f in sorted(glob.glob(base+'/20??/*.json')):
        d=json.load(open(f,encoding='utf-8')); b=d.get('b') or {}
        yield f[-15:-5].replace('/','-'),d,{h:[(b.get(r[0],C.get(r[0],'')).split('\n'),b.get(r[1],C.get(r[1],'')).split('\n') if len(r)>1 and r[1] else None) for r in rows] for h,rows in d['h'].items()}
plain=lambda s:re.sub(r'<[^>]+>','',re.sub(r'^⟦\w*⟧','',s)).strip()
