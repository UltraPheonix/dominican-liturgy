from lib import *
T=json.load(open(SITE))
K=[('01-19','M\u00e1rii et Marthæ'),('01-19','Aud'),('01-30','Philippi'),('04-10','signavit'),('04-22','Tárbula'),('06-17','qui in persecuti'),('08-02','Theodótæ'),('09-07','Attíla'),('09-11','pœnitens'),('09-17','eamdem'),('09-22','Agáuno'),('10-21','hómines-ad'),('10-26','prædicatióni '),('10-26','Felícissimi'),('11-10','Eutýchen'),('11-11','Confessóris: cujus'),('12-13','persecutióne'),('12-13','lenónes'),('02-12','ostantin'),('04-10','bruncati'),('04-22','onstantinop'),('09-19','onsec')]
def loc(k,ctx):
    """find line for a text snippet by fuzzy matching"""
    best=(0,None)
    kc=key(ctx)
    for n,s in T[k]['pages']:
        L=vis(n,s)
        for i,(y,a,b,t) in enumerate(L):
            kt=key(t)
            m=difflib.SequenceMatcher(None,kc,kt,autojunk=False).find_longest_match(0,len(kc),0,len(kt)).size
            sc=sum(b_.size for b_ in difflib.SequenceMatcher(None,kc,kt,autojunk=False).get_matching_blocks() if b_.size>2)
            if sc>best[0]:best=(sc,(n,s,i,y,a,b,t))
    return best[1]
if __name__=='__main__':
    items=[]
    for k,q in K:
        t='\n'.join(T[k]['paras']); i=t.find(q)
        if i<0: print('NF',k,q); continue
        c=t[max(0,i-22):i+len(q)+22].replace('\n',' '); r=loc(k,c); print(k,'|',c,'|',r[0],r[1],r[6])
        n,s,_,y,a,b,_=r; items.append((f'{k} {n}{s} {c}',n,a-15,y-32,a+1090,y+82,1.1))
    sheet(items[:11],'k1.png',1240); sheet(items[11:],'k2.png',1240)
