"""exp.py: what the rule of the book would print for each note, against what was read; the places that differ or are doubtful"""
import json,re,collections
W='/tmp/wt-push2/data/chant/op/'
def syl(i):
    g=open(W+i+'.gabc',encoding='utf-8').read().split('%%')[-1]; words=[[]]; k=0
    for t,n in re.findall(r'([^()]*)\(([^()]*)\)',g):
        if re.fullmatch(r'[cf]b?\d|::|:|;|,|;\d|,\d|',n.strip()): continue
        q=[c.lower() for c in re.findall(r'[a-mA-M](?![xy#])',n)]; t=re.sub(r'<[^>]*>','',t)
        if re.match(r'\s',t) or not words[-1]: words.append([])
        if t.strip() or not words[-1]: words[-1].append([t.strip(),q,k])
        else: words[-1][-1][1]=words[-1][-1][1]+q
        k+=len(q)
    return [w for w in words if w]
def run():
    R=json.load(open('/tmp/qc/jd/all.json')); O={}
    for i,r in R.items():
        if not r: continue
        S=re.findall(r'\.?[sdrRlL?]',r['s']); D={d[0]:d for d in r['d']}; E={}
        for w in syl(i):
            acc=[bool(re.search('[áéíóúýǽ]',x[0].lower())) for x in w]; sure=any(acc) or len(w)<3
            if len(w)==2 and not any(acc): acc=[True,False]
            if len(w)==1: acc=[True]
            for (t,q,k),a in zip(w,acc):
                if len(q)==1 and sure: E[k]='T' if a else 's'
        O[i]=(S,D,E,r)
    return O
if __name__=='__main__':
    O=run(); c=collections.Counter(); L=[]
    for i,(S,D,E,r) in O.items():
        for z,s in enumerate(S):
            x=s[-1]; tail=x in 'rRlL'; e=E.get(z)
            dif=(e=='T' and not tail and x!='d') or (e=='s' and tail)
            dd=D.get(z)
            k='none' if x=='?' else ('differs from rule' if dif else 'agrees' if e else 'no rule')+(' + doubt '+dd[1] if dd else '')
            c[k]+=1
            if x=='?' or dif or (dd and not (e and not dif)): L.append((i,z,k))
    for k,v in c.most_common(): print(v,k)
    print(len(L)); json.dump(L,open('/tmp/qc/jd/look.json','w'))
