"""sync.py [-30] PAGES GABC : aligns our file with the page (notes and strokes), prints every stroke whose kind differs, every stroke only on one side, every flat that still governs; with OUT=dir writes the file with the strokes of the page.
GDIR = where the files are."""
import sys,os,re
from lib import items,kind,H
G=os.environ.get('GDIR','/tmp/wt-push2/tools/proc/gabc/')
B={'c4':'i','c3':'g','c2':'e','f3':'k','c1':'j','f4':'b'}
def parse(name):
    raw=open(G+name+'.gabc',encoding='utf8').read(); hd,body=raw.split('%%',1); tk=[]
    gr=list(re.finditer(r'([^()]*)\(([^)]*)\)',body))
    for gi,m in enumerate(gr):
        g=m.group(2); s=re.sub(r'<[^>]*>','',m.group(1).replace('<sp>V/</sp>','℣').replace('<sp>R/</sp>','℟')).strip()
        if re.match(r'^[cf]b?[1-4]$',g.strip()): tk.append(dict(k='clef',v=g.strip(),g=gi,o=0,s=s,w=1)); continue
        if re.fullmatch(r"::|:|;\d?|,|'|`",g.strip()): tk.append(dict(k='bar',v=g.strip(),g=gi,o=m.start(2)+g.index(g.strip()),s=s,w=1)); continue
        new=bool(re.match(r'\s',m.group(1))); first=True
        for u in re.finditer(r"([a-mA-M])([xy])?|(;\d?|:|,)",g):
            if u.group(3): 
                tk.append(dict(k='bar',v=u.group(3),g=gi,o=m.start(2)+u.start(),s='',w=0))
            elif u.group(2): tk.append(dict(k='acc',v=u.group(1).lower()+u.group(2),g=gi,o=m.start(2)+u.start(),s='',w=0))
            else: tk.append(dict(k='n',v=u.group(1).lower(),g=gi,o=m.start(2)+u.start(),s=s if first else '',w=new and first)); first=False
    return raw,hd,body,gr,tk
def staffs(pages,ed='13'):
    out=[]
    for ps in pages.split(','):
        pp,_,r=ps.partition(':'); it=items(int(pp),ed)
        for si in (range(len(it)) if not r else range(int(r.split('-')[0]),int(r.split('-')[-1])+1)): out.append((int(pp),si,it[si][0],it[si][1]))
    return out
def align(tk,sts):
    got=[(l,c,x,e) for c,(pp,si,L,its) in enumerate(sts) for x,l,e in its]
    w=[(i,t) for i,t in enumerate(tk) if t['k'] in('n','bar')]
    a=[l for l,_,_,_ in got]; b=['|' if t['k']=='bar' else t['v'] for _,t in w]; pos={}; miss=[]
    for op,i1,i2,j1,j2 in H.align(a,b):
        if op in('equal','replace'):
            for d in range(j2-j1): pos[w[j1+d][0]]=dict(c=got[i1+d][1],x=got[i1+d][2],ok=op=='equal',l=got[i1+d][0],e=got[i1+d][3])
        if op=='delete' or op=='replace': miss+=[got[k] for k in range(i1,i2)]
        if op=='insert' : pass
    return pos,miss,got
def main(pages,name,ed='13'):
    raw,hd,body,gr,tk=parse(name); sts=staffs(pages,ed); pos,miss,got=align(tk,sts)
    where=lambda c,x:'%d:%d@%d'%(sts[c][0],sts[c][1],int(x)//2)
    print('##',name,pages); edits=[]; near=''; last=None
    for i,t in enumerate(tk):
        if t['s']: near=(near+' '+t['s'])[-26:]
        if i in pos: last=pos[i]
        if t['k']!='bar' or t['v']=='::' : continue
        p=pos.get(i)
        if p is None or not p['ok']: print('  STROKE not found on the page: %s after "%s" near %s'%(t['v'],near,where(last['c'],last['x']) if last else '?')); continue
        k=kind(p['e'])
        if k!=t['v']: edits.append((t['o'],len(t['v']),k)); print('  %-3s -> %-3s after "%s" %s [%.1f-%.1f]'%(t['v'],k,near,where(p['c'],p['x']),*p['e']))
    for l,c,x,e in miss:
        if l=='|' and kind(e)!=':': print('  STROKE only on the page: %s %s [%.1f-%.1f]'%(kind(e),where(c,x),*e))
    nb=body
    for o,n,k in sorted(edits,reverse=True): nb=nb[:o]+k+nb[o+n:]
    if os.environ.get('OUT'): open(os.environ['OUT']+name+'.gabc','w',encoding='utf8').write(hd+'%%'+nb)
if __name__=='__main__':
    av=sys.argv[1:]; ed='13'
    if av[0]=='-30': ed='30'; av=av[1:]
    for i in range(0,len(av),2): main(av[i],av[i+1],ed)
