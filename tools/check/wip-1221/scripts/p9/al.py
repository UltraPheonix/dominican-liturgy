"""al.py DAY: the pieces of the Paschal form (machine reading of vol. 1) beside the eye-read texts of the same feast (vol. 2 / other form): word differences"""
import json,re,sys,unicodedata,difflib
sys.path.insert(0,'/tmp/p9'); from cmp import P,C,n
TIT={'04-20':'S. Agnétis de Monte Politiáno Virg. O.P.','04-29':'S. Petri Mártyris O.P.','04-30':'S. Catharínæ Senénsis Virg. O.P.','05-01':'SS. Philíppi et Jacóbi Apostolórum','05-02':'S. Athanásii Ep. Conf. et Eccl. Doct.','05-03':'Invéntio sanctæ Crucis','05-04':'S. Mónicæ Vid.','05-05':'S. Pii Quinti Papæ et Conf. O.P.','05-07':'Octava S. Catharínæ Senénsis O.P.','05-09':'S. Gregórii Nazianzéni Ep. Conf. et Eccl. Doct.','05-10':'S. Antoníni Ep. Conf. O.P.','05-11':'S. Stanislái Ep. Mart.','05-12':'B. Joánnæ de Lusitánia Virg. O.P.'}
def strs(x,path=''):
    if isinstance(x,str): yield path,x
    elif isinstance(x,dict):
        for k,v in x.items(): yield from strs(v,path+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): yield from strs(v,path+'[%d]'%i)
def W(s): return re.findall(r"[\wæœÆŒ́]+|[.,:;?!*]",unicodedata.normalize('NFC',s))
def cleanrd(t):
    t=re.sub(r'(\w)- (\w)',r'\1\2',t); t=re.sub(r'\s+([:;,.?!])',r'\1',t); return re.sub(r'\s+',' ',t).strip()
if __name__=='__main__':
    day=sys.argv[1]; D=json.load(open('/tmp/p9/parsed.json'))[day]; E=P.get(TIT[day],{})
    pool=list(strs(E)); L=E.get('lessons',{})
    for a in range(1,10):
        for b in range(a+1,10):
            if all(str(k) in L for k in range(a,b+1)): pool.append(('lessons %d-%d'%(a,b),' '.join(L[str(k)] for k in range(a,b+1))))
    for k,v in C.items():
        if 'Paschali' in k or 'Virginis' in k or 'Confessoris' in k or 'Martyris' in k: pool+= [(k[:30]+p,s) for p,s in strs(v)]
    items=[('ant%d'%i,a) for i,a in enumerate(D['ants'],1)]+[('vr',D.get('vr',''))]+[('L%s'%k,v) for k,v in D['lessons'].items()]+[('R%s'%k,v) for k,v in D['resp'].items()]
    for name,t in items:
        t=cleanrd(t); q=n(t)
        if len(q)<8: print(name,'EMPTY'); continue
        best=max(pool,key=lambda ps:difflib.SequenceMatcher(None,q[:300],n(ps[1])[:max(330,len(q[:300]))],autojunk=False).ratio() if n(ps[1])[:20][:8] and (q[:30] in n(ps[1]) or n(ps[1])[:30] in q or True) else 0)
        e=best[1]; a,b=W(t),W(e)
        # align from where e starts in t and vice versa
        sm=difflib.SequenceMatcher(None,[n(x) or x for x in a],[n(x) or x for x in b],autojunk=False)
        diffs=[(' '.join(a[i1:i2]),' '.join(b[j1:j2])) for op,i1,i2,j1,j2 in sm.get_opcodes() if op!='equal']
        acc=[(x,y) for x,y in zip(a,b) if n(x)==n(y) and x!=y]
        sm2=difflib.SequenceMatcher(None,a,b,autojunk=False); exact=[(' '.join(a[i1:i2]),' '.join(b[j1:j2])) for op,i1,i2,j1,j2 in sm2.get_opcodes() if op!='equal']
        print('##',name,len(a),'words | eye:',best[0][:50],len(b),'| letter diffs',len(diffs),'| all diffs',len(exact))
        for x in exact[:14]: print('    rd:',x[0][:70],' || eye:',x[1][:70])
