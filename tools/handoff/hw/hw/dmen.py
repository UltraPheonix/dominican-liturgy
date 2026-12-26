"""dmen.py A B: the English and the Latin halves of pages of the St Dominic Missal, apart (a page is English above, Latin below)"""
import pymupdf,re,sys,collections
d=pymupdf.open('/tmp/en_sources/dm.pdf')
EN=set('the and of to in that he him his was they with for not you it is who said them were are be but from on at as all will had when my me your by this which have has there came shall unto into lord god'.split())
LA=set('et in ad est non qui eum cum autem ejus eis ut illi jesus dixit ei quia de per vos ego te sunt erat quod ex tu a ab si me illis ergo quem nos sed enim domine deus tuo tua nobis suis'.split())
def halves(n):
    p=d[n-1]; L=[]
    for b in p.get_text('dict')['blocks']:
        for l in b.get('lines',[]):
            t=''.join(s['text'] for s in l['spans']); 
            if t.strip(): L.append([l['bbox'][1],l['bbox'][0],l['bbox'][3],t.strip()])
    L.sort(); rows=[]
    for y,x,y1,t in L:
        if rows and abs(rows[-1][0]-y)<5: rows[-1][2].append((x,t))
        else: rows.append([y,y1,[(x,t)]])
    R=[(r[0],' '.join(t for x,t in sorted(r[2]))) for r in rows]
    # the best cut
    def sc(t): 
        w=re.findall('[a-z]+',t.lower()); return sum(x in EN for x in w)-sum(x in LA for x in w)
    S=[sc(t) for y,t in R]; best=max(range(len(R)+1),key=lambda i:sum(S[:i])-sum(S[i:]))
    return [t for y,t in R[:best]],[t for y,t in R[best:]]
def join(L):
    t=''
    for l in L:
        l=l.strip()
        t=t[:-1]+l if re.search(r'[a-z]-$',t) else (t+' '+l if t else l)
    return re.sub(r'\s+',' ',t)
if __name__=='__main__':
    a,b=int(sys.argv[1]),int(sys.argv[2]); w=sys.argv[3] if len(sys.argv)>3 else 'en'
    for n in range(a,b+1):
        e,l=halves(n); print('[%d]'%n,'\n'.join(e if w=='en' else l))
