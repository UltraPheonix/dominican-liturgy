"""§ X n. 5: where do the lessons of the I Nocturn come from? Book's direction on each feast's own page against what the site shows."""
import json,re,os,datetime
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
MON=dict(JAN=1,FEB=2,MAR=3,APR=4,MAI=5,JUN=6,JUL=7,AUG=8,SEP=9,OCT=10,NOV=11,DEC=12)
def rom(s):
    v=dict(I=1,V=5,X=10,L=50);t=0
    for a,b in zip(s,s[1:]+' '): t+= -v[a] if b!=' ' and v.get(b,0)>v[a] else v[a]
    return t
B=[];cur=None
for v,r in(('v1',(770,1290)),('v2',(480,1114))):
    cur=None
    for n in range(*r):
        p='/tmp/w09/breviarium_1909_%s/p%04d.json'%(v,n)
        if not os.path.exists(p): continue
        I=lj(p)
        for i,x in enumerate(I):
            t=re.sub(r'^[#\s]+','',(x.get('text') or '').replace('\n',' '))
            m=re.match(r'(?:(\d+) )?DIE ([XVLI]+)\.? ([A-Z]{3})[A-Z]*\.?',t)
            if i==0 or (m and re.search(r'DIE .*\d{3}$',t)): continue
            if m and m.group(3) in MON and len(t)<200:
                cur=dict(v=v,n=n,md='%02d-%02d'%(MON[m.group(3)],rom(m.group(2))),t=t[:90],x=[]);B.append(cur);continue
            if cur is not None: cur['x'].append(t)
J={}
for b in B:
    d=None;x=b['x'];tx=' '.join(x)
    for i,t in enumerate(x):
        if re.search(r'IN I\. NOCTURNO',t):
            d=' '.join([t]+x[i+1:i+4]);break
    b['has2']='IN II. NOCTURNO' in tx or 'Lectio iv' in tx
    b['d']=d;J.setdefault(b['md'],[]).append(b)
def kind(d): return 'SILENT' if d is None else 'SCRIPT' if re.search(r'Scrip|Ante Cineres|Post Cineres|Feri[aæ] curr|dicantur Lectiones De',re.sub(r'- ?','',d)) else 'COMMUNE' if 'Commun' in d and 'Lectiones' in d else 'PROPER'
if __name__=='__main__':
    for md in sorted(J):
        for b in J[md]:
            if not b['has2']: continue
            d=b['d'];k=kind(d)
            if k in('SILENT','SCRIPT'): print(md,b['v'],b['n'],k,'|',' '.join(b['x'][:2])[:60],'|',(d or '')[:110])
