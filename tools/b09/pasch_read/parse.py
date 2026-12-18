"""parse.py: the raw Matins blocks of each Paschal-form day -> pieces (invit, ants, psalm rubric, vr, lessons with heads, resp)"""
import json,re
R=json.load(open('/tmp/p9/raw.json'))
def clean(t):
    t=re.sub(r'(\w)- (\w)',r'\1\2',t); t=re.sub(r'\s+',' ',t).strip(); return t
OUT={}
for day,B in R.items():
    T=[]; pg=[]
    for p,t in B:
        t=clean(t)
        m=re.match(r'^(.*?)\s+((?:\([^)]*\)\s*)?Lectio (?:ij|iij)\.)$',t)
        if m and re.match(r'^[RK]\.',t): T+= [m.group(1),m.group(2)]; pg+=[p,p]; continue
        T.append(t); pg.append(p)
    D={'ants':[],'lessons':{},'heads':{},'resp':{},'rub':[],'pages':sorted(set(pg))}
    cur=None; lastR=None
    for i,t in enumerate(T):
        if t.startswith('Invitatorium'): D['invit']=t; continue
        if re.match(r'(Super Psalmos )?Aña\.',t):
            a=re.sub(r'^(Super Psalmos )?Aña\. ','',t); m=re.search(r' (Psalm[iu]s? .*|Tres Psalmi.*)$',a)
            if m: D['psalms']=m.group(1); a=a[:m.start()]
            D['ants'].append(a); continue
        if re.match(r'[VY]\. ',t) and 'vr' not in D and not D['lessons']: D['vr']=t; continue
        m=re.match(r'(?:[RK]\.|R\.) ?(j|ij|iij)\. (.*)',t)
        if m: lastR=len(D['resp'])+1; D['resp'][lastR]=m.group(2); cur=None; continue
        if D['resp'] and lastR and '—' not in D['resp'][lastR] and (re.match(r'^[VYX]\. ',t) or re.match(r'^[a-zæœáéíóú]',t) or not re.search(r' [VYX]\. ',D['resp'][lastR])) and not re.match(r'(De |Lectio|\(Ex|#|T |¶|AD |Ante |Psalm)',t):
            D['resp'][lastR]+=' '+t; continue
        m=re.search(r'(?:#+ )?Lectio (j|ij|iij)\.?(.*)$',t)
        if m and len(t)<160:
            n={'j':1,'ij':2,'iij':3}[m.group(1)]; pre=t[:m.start()].strip(); D['heads'][n]=(D.pop('_pend','')+' '+pre+' Lectio '+m.group(1)+'.'+m.group(2)).strip(); cur=n; D['lessons'][n]=''; continue
        if re.match(r'(#+ )?(AD PRETIOSA|Evangelium|DIE [XVI]|Secúndum [A-Z]|IN illo|Ante Laudes|AD LAUDES)',t): cur=None; D['rub'].append(t); continue
        if cur and not re.match(r'(T |¶|#)',t): D['lessons'][cur]=(D['lessons'][cur]+' '+t).strip(); continue
        if re.match(r'(De |Léctio|Lectio sancti|Sermo|\(Ex|Homil)',t) and len(t)<200: D['_pend']=(D.get('_pend','')+' '+t).strip(); continue
        D['rub'].append(t)
    D['lessons']={k:re.sub(r'\s*Tu autem,? Dómine\.*\s*$','',v) for k,v in D['lessons'].items()}
    OUT[day]=D
json.dump(OUT,open('/tmp/p9/parsed.json','w'),ensure_ascii=False,indent=0)
for d,D in OUT.items(): print(d,len(D['ants']),'vr' in D,sorted(D['lessons']),{k:len(v) for k,v in D['lessons'].items()},sorted(D['resp']),D.get('psalms','')[:70])
