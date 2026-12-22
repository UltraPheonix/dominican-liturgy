import json,glob,re,os
exec(open('psites.py').read())
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
def pages(b):
    pat={'24':'/home/claude/b1924/breviarium_1924/p%04d.json','09':'/tmp/w09/breviarium_1909_v1/p%04d.json'}[b]
    N=[(n,pat%n) for n in range(60,2200) if os.path.exists(pat%n)]
    for n,p in N:
        yield n,' '.join((x.get('text') or '').replace('-\n','').replace('\n',' ') for x in lj(p))
S={'09':load('office1909'),'24':load('office')}
strip=lambda s:re.sub(r'<[^>]*>','',s)
KEY={}
for b in S:
    for k,t in S[b].items():
        if b=='09' and '.L' not in k: continue
        L=t.split('\n'); m=re.match(r'<n>(\d+):(\d+)',L[0])
        if m and int(m.group(1)) in range(113,134) and (b=='09' or k[0]=='6') and not re.match(r'\d+:\d+\s*(When|I |O P|Give|Bless|Set|Be|Thou|My|How|Thy|Prin|In my|To thee|If it|They|Unless|Often|Out|O Lord|Lord|Behold)',strip(L[0])): KEY[(b,k)]=t
if __name__=='__main__':
    for b in ('09','24'):
        PG=[(n,re.sub(r'\s+','',na(t))) for n,t in pages(b)]
        for (bb,k),t in sorted(KEY.items(),key=lambda x:(int(re.match(r'<n>(\d+)',x[1]).group(1)),int(re.match(r'<n>\d+:(\d+)',x[1]).group(1)))):
            if bb!=b: continue
            L=t.split('\n'); f=re.sub(r'\s+','',na(re.sub(r'^\S+ ','',strip(L[0]))))[:38]; g=re.sub(r'\s+','',na(re.sub(r'^\S+ ','',strip(L[-1]))))[-30:]
            print(b,k,strip(L[0])[:30],[n for n,x in PG if f in x],[n for n,x in PG if g in x])
