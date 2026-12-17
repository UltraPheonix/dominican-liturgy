import json,re,glob,sys
exec(open('/tmp/qc/hymatch.py').read().split("out=[]")[0])
PICK={'sanctorummeritis':'5015','ogloriosadomina':'Ta1-752','virginisproles':'5042','hostisherodes':'6441','voxclara':'6616','auroralucisrutilat':'Ta2b-42','praeclaracustos':'Ta1-644','verbumsupernumprodiens':'Na1b','iamchristesol':'9895','noctesurgentes':'Nn11b','laudibusvirgonimis':'Ta2b-569','catharinaecollaudemus':'6591','praesensdies':'10004','magnevincenti':'5617','utantoninigloriam':'GB5548','dumludovicigloria':'5168','granderaymundi':'6531','ogentefelix':'4913','omnisexpertem':'6127','christesanctorumdecus':'7117'}
# the whole hymn as the site has it
full={}
for r in ('office','office1909'):
    C=json.load(open(W+'data/%s/common.json'%r))
    def cells():
        for x in C.values():
            if isinstance(x,str): yield x
        for f in glob.glob(W+'data/%s/20*/*.json'%r):
            for x in (json.load(open(f)).get('b') or {}).values():
                if isinstance(x,str): yield x
    for t in cells():
        L=t.split('\n')
        for i,l in enumerate(L):
            if re.match(r'<[rh]>Hymnus',l):
                j=i+1
                while j<len(L) and (not L[j].strip() or re.match(r'(⟦\w+⟧)?<n>',L[j])): j+=1
                if j<len(L):
                    k='hy'+K(L[j]); e=j
                    while e<len(L) and not re.match(r'<[rh]>',L[e]): e+=1
                    full.setdefault(k,(K(' '.join(x for x in L[j:e] if not x.startswith('<n>'))),L[j:e]))
add={}
for k,o in d.items():
    if o['kind']!='hy': continue
    for p,f in PICK.items():
        if k[2:].startswith(p):
            g=f.replace('GB','')
            if f.startswith('GB'): x=gt(next(z for z in GB if z['id']==5548)['gabc']); v=[g,'7',0,0]
            else: x=T[f]; v=list(S[f][0])
            ft,ln=full[k]; 
            import difflib
            r1=difflib.SequenceMatcher(None,x,ft,autojunk=False).ratio(); n1=len(k)-2
            print(k[2:50],f,v,'score',len(x),'hymn',len(ft),'line1',n1,'whole?',round(r1,2),'| first-strophe',x[:n1][-25:],k[2:][-25:])
print('=== write')
import difflib
new={}
def cuts(g):
    """letters at each double bar of the score"""
    n=0;o=[]
    for tx,nt in re.findall(r'([^()]*)\(([^()]*)\)',re.sub(r'<[^>]*>','',g.split('%%')[-1])):
        if re.match(r'^[cf]b?\d$',nt): continue
        n+=len(K(tx))
        if nt.strip().startswith('::'): o.append(n)
    return o
for k,o in d.items():
    if o['kind']!='hy': continue
    for p,f in PICK.items():
        if not k[2:].startswith(p): continue
        g=f.replace('GB','')
        if f.startswith('GB'):
            raw=next(z for z in GB if z['id']==5548)['gabc']; raw=json.loads(raw) if raw.startswith('"') else raw; raw=raw if isinstance(raw,str) else raw[0][1]
            open(W+'data/chant/op/5548.gabc','w').write(raw.strip()+'\n'); v=['5548','7',0,1]
        else: raw=open(W+'data/chant/op/%s.gabc'%f).read(); v=list(S[f][0])
        x=gt(raw); ft,ln=full[k]; n1=len(k)-2; r1=difflib.SequenceMatcher(None,x,ft,autojunk=False).ratio(); lined=n1<40
        c=cuts(raw); first=min(c,key=lambda q:abs(q-(n1 if not lined else (c[0] if c[0]>40 else c[1])))) if c else len(x)
        if r1>=.97 and abs(len(x)-len(ft))<12: e=v; e[3]=1; how='whole'
        elif len(x)<1.4*first: e=[v[0],v[1],v[2],0,'',first if lined else n1]+v[6:7]; how='first strophe score'
        else: e=[v[0]+'!k.0.%d'%first,v[1],v[2],0,'',first if lined else n1]+v[6:7]; how='cut to the first strophe'
        # the words of the first strophe must be the same
        a=x[:first]; b=(ft if lined else k[2:])[:max(n1,first) if not lined else first]
        print(k[2:34],how,e[:6],c[:3],round(difflib.SequenceMatcher(None,a,b,autojunk=False).ratio(),2)); new[k]=e
json.dump(new,open('/tmp/qc/hynew.json','w'),ensure_ascii=False)
