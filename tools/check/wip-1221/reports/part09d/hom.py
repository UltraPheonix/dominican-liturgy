import re,json
src=open('lh.py').read().split("cur=None; out=[]")[0]
exec(src)
from mont import lj as LJ
# order of the book: title headings by saint's name; use the page's running date heading and the head on the page
cur=None; R=[]
def l7(d):
    D=load(d)
    for L in rws(D,'M'):
        if head(L)=='Lectio vij': return k2(' '.join(strip(l) for f,l in L if '<n>' not in l and 'Jube' not in l and 'Benedictio' not in l and l!='<r>℟.</r> Amen.'))
    return None
for n in range(478,1112):
    for x in LJ('/tmp/w09/breviarium_1909_v2/p%04d.json'%n):
        t=re.sub(r'-\s*\n\s*','',x.get('text') or ''); t=re.sub(r'\s+',' ',t).replace('- ','')
        for m in re.finditer(r'(?:DIE|Die) ([IVXLC]+)\.? (?:VEL XXV\. )?([A-Z]+)',t):
            if m.group(2) in MO and (len(t)<200):
                try: cur='%02d-%02d'%(MO[m.group(2)],rom(m.group(1)))
                except Exception: pass
        m=re.search(r'Homilia in Evangelium (.{4,80}?)[\.,:]* (?:ut in|de) Com.{0,3}muni (.*?),? pag\.? ?([\dI\*]+)',t)
        if m: R.append((n,cur,m.group(1),m.group(2),m.group(3)))
bad=[];good=[];pasch=[];none=[]
for n,c,inc,com,pg in R:
    ds=day9.get(c,[])
    if not ds: none.append((n,c,inc)); continue
    for d in ds[:1]:
        L=l7(d); w=k2(inc.replace('prælia','prœlia')).split()[:2]
        if L is None: pasch.append((d,n,inc)); continue
        (good if ' '.join(w) in L[:330] else bad).append((d,n,title(load(d)).split('~')[0][:34],inc[:34],pg,re.sub(r'^.*discipulis suis |^.*in illo tempore ','',L)[:28]))
print(len(R),'bad',len(bad),'good',len(good),'paschal/no 3rd nocturn',len(pasch),'none',len(none))
for b in sorted(bad): print(b)
print('GOOD',[(g[0][5:],g[3][:18]) for g in good]); print('NONE',none); print('PASCH',pasch)
json.dump(sorted(bad),open('hom_bad.json','w'),ensure_ascii=False)
