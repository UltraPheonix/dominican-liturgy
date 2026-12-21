# Compline / Little Hours in one line per day: ant, resp, hymn (first words | last strophes), Nunc dimittis ant ; Prime V ; strophes at the Hours
import sys; from L import *
def cl(s): return re.sub(r'<br>',' ',re.sub(r'<(?!br)[^>]+>|⟦[^⟧]*⟧','',s)).strip()
def blocks(D,H):
    out=[];cur=None
    for l in hour(D,H).split('\n'):
        m=re.match(r'(?:⟦[^⟧]*⟧)?<h>(.*?)</h>',l)
        if m: cur=[m.group(1),[]]; out.append(cur); continue
        if cur is not None and not re.match(r'(⟦[^⟧]*⟧)?<n>',l) and l.strip(): cur[1].append(cl(l))
    return out
def hymn(D,H):
    for h,ls in blocks(D,H):
        if h.startswith('Hymnus'): 
            s=[x for x in ls if not re.match(r'(℣|℟|Amen)',x)]
            return s
    return []
def comp(D):
    r={}
    for h,ls in blocks(D,'Completorium'):
        if h=='Psalmi': r['ps']=next((x[5:50] for x in ls if x.startswith('Ant.')),'')
        if h.startswith('Resp'): r['R']=next((x[8:60] for x in ls if x.startswith('℟.br')),ls[0][:40] if ls else '')
        if 'Nunc' in h or 'Simeonis' in h: r['nd']=next((x[5:55] for x in ls if x.startswith('Ant.')),'')
    r['hy']=hymn(D,'Completorium'); return r
if __name__=='__main__':
    for d in dates(sys.argv[1],sys.argv[2]):
        D=day(d); c=comp(D); hy=c['hy']; p=hymn(D,'Prima')
        pv=next((x for h,ls in blocks(D,'Prima') if h.startswith('Resp') for x in ls if x.startswith('℣.')),'')
        t=[ (hymn(D,H) or [''])[-1][:0]+' / '.join(s[:16] for s in (hymn(D,H) or [''])[-2:]) for H in ('Tertia',)]
        print(d[2:],datetime.date.fromisoformat(d).strftime('%a'),(D.get('t') or [''])[0][:26],'| C',c.get('ps','')[:30],'| R',c.get('R','')[:34],'| H',(hy or [''])[0][:14],'..',' / '.join(s[:22] for s in hy[-2:]),'| N',c.get('nd','')[:32],'| P',pv[3:34],'~',(p or [''])[-1][:26],'| T',t[0])
