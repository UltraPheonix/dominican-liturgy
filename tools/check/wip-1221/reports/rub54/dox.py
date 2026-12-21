from mat import *
def last(x,h):
    for hd,ls in blocks(x,h):
        if hd=='Hymnus':
            t=[l for f,l in ls if '<br>' in l and not l.startswith('<n>')]
            if not t: return None
            s=[re.sub('<br> ?','/',q).strip() for q in t]
            p=s[-2] if len(s)>1 else ''
            tag='+MM' if any('Mater gráti' in q for q in s[-3:]) else '+QA' if any('Auctor ómnium' in q for q in s[-3:]) else '+TE' if any('Tu esto nostrum' in q for q in s[-3:]) else ''
            return tag+' '+s[-1][:62]
    return None
if __name__=='__main__':
    prev=None; runs=[]
    for d in dates():
        x=day(d)
        if x.src!='b24a': continue
        k=(last(x,'Prima'),last(x,'Tertia'),last(x,'Sexta'),last(x,'Nona'),last(x,'Completorium'))
        if runs and runs[-1][0]==k: runs[-1][2]=d
        else: runs.append([k,d,d])
    for k,a,b in runs: 
        print(a,b,day(a).title[:26],'|',' ## '.join(str(q)[:44] for q in k) if len(set(k))>1 else 'ALL '+str(k[0]))
