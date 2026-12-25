"""write.py: the notes with the words of the book -> tools/rites/officiola_notes.json"""
import json,os,re,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from match import *
import gen as G
P=json.load(open('/tmp/loch_pieces.json')); H=json.load(open('/tmp/loch_set.json')); LN={r['id']:{p['id']:p['lines'] for p in r['editions']['1895']['parts']} for r in o.RITES}
clean=lambda s: re.sub(r'\[\+|\]','',s)
def nl(c): return nz(c)
def lay(v,line):
    cl=re.match(r'\([cf]b?\d\)',v)[0]; g=v[len(cl):]
    g=re.sub(r"<sp>'?ae</sp>|<sp>'æ</sp>",'æ',g); g=re.sub(r"<sp>'?oe</sp>",'œ',g); g=re.sub(r'</?sc>|</?c>|<i>[^<]*</i>|<v>[^<]*</v>|<sp>[^<]*</sp>\.?','',g); g=g.replace('ex(c)sti(','ex(c)ti(')
    S=[[a,b] for a,b in re.findall(r'([^()]*)\(([^()]*)\)',g)]; W1=[w for w in clean(line).replace(' / ',' ').split() if w!='⁎']; out=cl
    wi=-1; rest=''; star=' ⁎ ' in line; half=nz(clean(line).split(' ⁎ ')[0]) if star else None; acc=''
    words=[]   # groups of syllables
    for t,n in S:
        L=nz(t)
        if not L: words.append(('bar',n)); continue
        if t[:1].isspace() or not words or words[-1][0]=='bar' and (t[:1].isspace() or not words) or words[-1][0]!='w': words.append(['w',[]]) if (t[:1].isspace() or not any(w[0]=='w' for w in words)) else None
        # a bar inside a word: the word goes on
        k=next(i for i in range(len(words)-1,-1,-1) if words[i][0]=='w')
        if t[:1].isspace() and words[-1][0]!='w': words.append(['w',[]]); k=len(words)-1
        words[k][1].append([t,n,len(words)-1-k]) if k==len(words)-1 else words[k][1].append([t,n,1])
    q=[w for w in words if w[0]=='w']; assert len(q)==len(W1),(len(q),len(W1),line[:60],[''.join(x[0] for x in w[1]) for w in q][:40])
    res=cl; wi=0; done=''
    for w in words:
        if w[0]=='bar':
            b=w[1].strip()
            if star and nz(done)==half and b and '*' not in res[-3:]: res+=' *('+b+')'; star=False
            elif b: res+=' ('+b+')'
            continue
        b=W1[wi]; wi+=1; txt=''.join(nz(x[0]) for x in w[1]); assert nz(b)==txt or nz(b).replace('oe','ae')==txt,(b,txt,line[:50]); res+=' '; j=0
        for si,(t,n,_) in enumerate(w[1]):
            need=len(nz(t)); s=''
            while j<len(b) and (len(nz(s))<need or (si==len(w[1])-1)): s+=b[j]; j+=1
            res+=s+'('+n+')'
        assert j==len(b),(b,j); done+=b
        if star and nz(done)==half: res+=' *' if False else ''; 
    return re.sub(r'\s+',' ',res).replace('(::) (::)','(::)').strip()
SC={};T={}
def put(key,mode,v):
    x=SC.setdefault(key,dict(mode=mode,src='',v=[]))
    if v not in x['v']: x['v'].append(v)
    return '%s.%d'%(key,x['v'].index(v))
n=0
for r,L in P.items():
    for e in L:
        for v,(p,i) in zip(e['v'],e['lines']):
            l=LN[r][p][i]; v=re.sub(r'\*\s*\(','(',v); z=lay(v,l['la']); z=re.sub(r'^(\([cf]b?\d\)) ',r'\1 '+('<sp>V/</sp>.() ' if l['k']=='V' else '*() ' if l['la'].startswith('⁎') else ''),z); T['%s|%s|%s'%(r,p,nz(clean(l['la'])))]=put('lo'+re.sub(r'\W','',e['id']),e['mode'],z); n+=1
NOAMEN=[]
# the Te Deum: the notes of the Processionary of 1913
TD=json.load(open(W+'data/rites/chant.json'))['td13']; cl0=re.match(r'\([cf]b?\d\)',TD['v'][0])[0]; miss=0
strip=lambda v: nz(re.sub(r"<[^>]*>",'',re.sub(r'\([^()]*\)','',v)))
for r in LN:
    for p,L in LN[r].items():
        on=False
        for l in L:
            if l['k']=='R': on='Te Deum' in l.get('sh','')
            if on and l['k']=='T' and l.get('ve'):
                k=nz(clean(l['la'])); v=[x for x in TD['v'] if strip(x)==k]
                if not v: miss+=1; print('td?',l['la']); continue
                v=v[0] if v[0].startswith('(c') or v[0].startswith('(f') else cl0+' '+v[0]
                T['%s|%s|%s'%(r,p,k)]=put('lotd13',TD['mode'],lay(v,l['la'])); n+=1
for x in H:
    for s,v in zip(x['S'],x['v']):
        am=s.rstrip().endswith('Amen.'); k=nz(s)
        if am and x['amen']: v=re.sub(r'\s*\(::\)\s*$','',v)+' (::) A(%s)men.(%s) (::)'%tuple(x['amen'])
        elif am: NOAMEN.append('%s|%s'%(x['rite'],x['part'])); k=re.sub('amen$','',k)
        T['%s|%s|%s'%(x['rite'],x['part'],k)]=put('lohy'+re.sub(r'\W','',x['id']),x['mode'],re.sub(r'\s+',' ',v)); n+=1
json.dump(dict(scores=SC,lines=T,noamen=NOAMEN),open(W+'tools/rites/officiola_notes.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print(n,'lines',len(T),'scores',len(SC),sum(len(x['v']) for x in SC.values()),'bytes',len(json.dumps(SC,ensure_ascii=False)),'no amen',len(NOAMEN))
for k in ('lo6957','lo18472','lo11708','lohy4696'): print(k,*SC.get(k,{}).get('v',[])[:4],sep='\n   ')
