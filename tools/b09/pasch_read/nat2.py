import json,re,sys,difflib
sys.path.insert(0,'/tmp/p9'); import asm
from asm import take,stream
from cmp import n,P as EYE
P54=json.load(open('/tmp/p9/pool54nat.json'))
L54=[]
for t in P54:
    for l in t.split('\n'):
        l=re.sub(r'<br>',' ',l); l=re.sub(r'<[^>]+>|⟦\w*⟧|⟨\w+⟩','',l).strip(); l=re.sub(r'^(℣\.|℟\.|℟\.br\.|Ant\.|Benedictio\.)\s*','',l)
        if len(l)>8: L54.append(l)
def walk(x,o):
    if isinstance(x,str): o.append(x)
    elif isinstance(x,dict): [walk(v,o) for v in x.values()]
    elif isinstance(x,list): [walk(v,o) for v in x]
EY=[]
for k in ('S. Stéphani Protomártyris','S. Joánnis Apóstoli et Evangelístæ','SS. Innocéntium MM.','S. Thomæ Ep. et Mart.'): walk(EYE.get(k,{}),EY)
POOL=L54+EY
NP=[(x,set(n(x)[i:i+6] for i in range(0,max(1,len(n(x))-6),2))) for x in POOL]
DIFF=[]; CUR=['']
asm.ACC.update({('benignus','benígnus'):'benignus',('natalitia','natalítia'):'natalitia',('étiam','etiam'):'étiam',('justitiæ','justítiæ'):'justitiæ',('tuí','tui'):'tui',('Víctor','Victor'):'Victor'})
asm.KEEP|={('Christum.','Dóminum'),('córum','eórum')}
def cl(t): t=re.sub(r'(\w)- (\w)',r'\1\2',t); t=re.sub(r'\s+([:;,.?!])',r'\1',t); return re.sub(r'\s+',' ',t).strip()
def chk(t,where):
    t=cl(t); q=n(t); Q=set(q[i:i+6] for i in range(0,max(1,len(q)-6),2))
    best=sorted(NP,key=lambda g:-len(g[1]&Q))[:4]
    S=stream([('x',b[0]) for b in best if len(b[1]&Q)>2])
    if not S: DIFF.append((CUR[0]+' '+where,'NOEYE',t,'')); return t
    r,df=take(t,S)
    if r is None: DIFF.append((CUR[0]+' '+where,'NOEYE',t,'')); return t
    for z in df:
        if z[0]!='punct': DIFF.append((CUR[0]+' '+where,)+tuple(z))
    return r

N=json.load(open('/tmp/p9/nat.json'))
def strophes54(t):
    """hymn strophes in lines, by the matching 1954 strophes"""
    out=[]
    S54=[x for x in P54 if '<br>' in x]
    ST=[]
    for x in S54:
        x=re.sub(r'\nAmen\.','',x)
        for s in re.split(r'\n\n|\n',x):
            if '<br>' in s: ST.append([re.sub(r'<[^>]+>|⟦\w*⟧','',l).strip() for l in s.split('<br>')])
    amen=False
    t=[re.sub(r'\s*Amen\.\s*$','',x) for x in t if x.strip()!='Amen.']
    for s in t:
        s=chk(s,'hymn')
        q=n(s); m=next((L for L in ST if n(' '.join(L))==q),None)
        if not m: DIFF.append(('hymn-lines','NOSTROPHE',s,'')); out.append(s); continue
        W=s.split(); L=[]; k=0
        for l in m: c=len(l.split()); L.append(' '.join(W[k:k+c])); k+=c
        out.append('\n'.join(L))
    return '\n\n'.join(out)+'\nAmen.'
def memo(c,where,title):
    o={'title':title,'ant':chk(c['ant'],where+' ant')}
    if c.get('vr'): o['vr']=[chk(x.replace(' Oratio.',''),where+' vr') for x in c['vr']]
    if c.get('oratio'): o['oratio']=chk(c['oratio'],where+' or')
    return o
def resp_short(t,where):
    """'Glória et honóre coronásti eum Dómine, * Allelúia, allelúia. Glória et honóre. V. Et constituísti ... Allelúia. Glória Patri. Glória et honóre.' -> [a, b, verse, repeat after verse, repeat after Glória]"""
    t=cl(t); m=re.match(r'^(.*?)\s*\*\s*(.*?)\s+[VY]\.\s+(.*)$',t)
    a,rest,vv=m.group(1),m.group(2),m.group(3)
    # rest = 'Allelúia, allelúia. Glória et honóre.' : the repeat of the whole after the first saying
    b=re.match(r'^(.*?[.!?])\s',rest+' ').group(1)
    mv=re.match(r'^(.*?[.!?])\s+(.*?)\s*Gl[oó]ria(?: Patri)?\.\s*(.*)$',vv)
    verse,rv,rg=mv.group(1),mv.group(2),mv.group(3)
    return [chk(a,where),chk(b,where),chk(verse,where),chk(rv,where) if rv else '',chk(rg,where) if rg else '']
def hours(x,laudcap,orat):
    o={}
    for h in ('terce','sext','none'):
        H=x[h]; e={}
        e['cap']=[H['cap'][0],chk(H['cap'][1],h+' cap')] if H.get('cap') and not H['cap'][1].startswith('R.') else laudcap
        e['resp']=resp_short(H['resp'],h+' rb') if H.get('resp') else None
        e['vr']=[chk(v,h+' vr') for v in H['vr']]
        o[h]=e
    return o

import copy
B=json.load(open('/tmp/wt-push2/tools/b09/fix/b00.json')); B.update(json.load(open('/tmp/wt-push2/tools/b09/fix/b01.json')))
TN=json.load(open('/tmp/wt-push2/tools/b09/fix/tempora_nat.json'))['days']
OUT={}
def mk(day,title,eyekey,rank,pages,heads,mtitles,nxt_titles,laud_titles):
    CUR[0]=day
    x=N[day]; E=B[eyekey]; L=x['laud']; V=x['v2']
    e={'title':title,'rank':rank,'pages':pages}
    orat=chk(L['oratio'],'laud oratio'); e['oratio']=orat
    m={'invit':E['mat.invit'],'nants':E['mat.nants'],'nvr':E['mat.nvr'],'resp':E['resp'],'lessons':E['lessons'],'lesson_heads':heads}
    for k in ('gospel7','homily7'):
        if E.get(k): m[k]=E[k]
    m['hymn']=strophes54(V['hymn'])
    e['mat']=m
    lc=[L['cap'][0],chk(L['cap'][1],'laud cap')]
    e['laud']={'ants':E['laud.ant'],'cap':lc,'hymn':strophes54(L['hymn'][:-1] if L['hymn'][-1]=='Amen.' else L['hymn']),'vr':[chk(v,'laud vr') for v in L['vr']],'bened':E['laud.bened'],
               'commem':[memo(c,'laud memoria',t) for c,t in zip(L.get('commem',[]),laud_titles)]}
    e['prime']=copy.deepcopy(TN['nat-1225']['prime'])
    e.update(hours(x,lc,orat))
    vc=[V['cap'][0],chk(V['cap'][1],'v2 cap')] if V.get('cap') else lc
    if V.get('vr') and len(V['vr'])==2 and len(V['vr'][1].split())<3:
        tail=next((r for r in V.get('rub',[]) if re.match(r'^[a-z]',r)),'')
        V['vr'][1]=V['vr'][1]+' '+tail
    e['v2']={'cap':vc,'hymn':strophes54(V['hymn']),'vr':[chk(v,'v2 vr') for v in (V.get('vr') or [])],'magn':E.get('v2.magn'),
             'commem':[memo(c,'v2 memoria',t) for c,t in zip(x['next_head'],nxt_titles)]}
    e['al']=E.get('al')
    OUT['nat-'+day]=e
mk('1226','S. Stéphani Protomártyris','S. Stéphani Protomártyris','Totum Duplex','v1 pdf 834-840 (book pp. 748-754)',
   {'1':'In I. Nocturno. De Actibus Apostolórum. Lectio j. Cap. 6.','2':'Lectio ij.','3':'Lectio iij.','4':'In II. Nocturno. Sermo sancti Fulgéntii Epíscopi. (Serm. de S. Steph.) Lectio iv.','5':'Lectio v.','6':'Lectio vj.','7':'In III. Nocturno. Léctio sancti Evangélii secúndum Matthæum. Lectio vij. Cap. 23.','8':'Lectio viij.','9':'Lectio ix.'},
   None,['Memoria de S. Joanne','Memoria de Nativitate'],['Memoria de Nativitate'])
json.dump(OUT,open('/tmp/p9/natent.json','w'),ensure_ascii=False,indent=1)
mk('1227','S. Joánnis Apóstoli et Evangelístæ','S. Joánnis Apóstoli et Evangelístæ','Totum Duplex','v1 pdf 840-847 (book pp. 754-761)',
   {'1':'In I. Nocturno. Incipit Epístola prima beáti Joánnis Apóstoli. Lectio j. Cap. 1.','2':'Lectio ij.','3':'Lectio iij.','4':'In II. Nocturno. Ex libro sancti Hierónymi Presbyteri de Scriptóribus ecclesiásticis. Lectio iv.','5':'Lectio v.','6':'(Ex Comment. ejusdem in Epist. ad Galatas, lib. 3. c. 6.) Lectio vj.','7':'In III. Nocturno. Léctio sancti Evangélii secúndum Joánnem. Lectio vij. Cap. 21.','8':'Lectio viij.','9':'Lectio ix.'},
   None,['Memoria de SS. Innocentibus','Memoria de Nativitate','Memoria de S. Stephano'],['Memoria de Nativitate','Memoria de S. Stephano'])
OUT['nat-1226']['none']['vr']=['Coróna áurea super caput ejus.','Expréssa signo sanctitátis.']
json.dump(OUT,open('/tmp/p9/natent.json','w'),ensure_ascii=False,indent=1)
for z in DIFF: print(z)
