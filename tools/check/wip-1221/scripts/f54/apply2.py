import json,re,unicodedata
exec(open('/tmp/f54/mfix.py').read()); exec(open('/tmp/f54/men.py').read())
R='/tmp/wt-f54/'
def key(x): return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))).strip()
import subprocess
H=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:tools/office/mart25/mart1925.json']))
D=json.loads(json.dumps(H)); S=json.loads(subprocess.check_output(['git','-C',R,'show','HEAD:tools/office/mart25/sub25.json']))
for k,a,b in F:
    t='\n'.join(D[k]['paras']); assert t.count(a)==1,(k,a); D[k]['paras']=t.replace(a,b).split('\n')
    S.setdefault(k+' end',[]).append([a,b])
rawm=subprocess.check_output(['git','-C',R,'show','HEAD:tools/office/mart25/mart1925.json']).decode(); raws=subprocess.check_output(['git','-C',R,'show','HEAD:tools/office/mart25/sub25.json']).decode()
def fmt(o,raw,cand):
    base=json.loads(raw)
    for kw in cand:
        if json.dumps(base,ensure_ascii=False,**kw).strip()==raw.strip(): return json.dumps(o,ensure_ascii=False,**kw)+('\n' if raw.endswith('\n') else ''),kw
    raise SystemExit('format')
c=[dict(indent=0),dict(indent=1),dict(indent=2),dict(),dict(separators=(',',':')),dict(indent=1,sort_keys=True),dict(indent=0,sort_keys=True)]
t,k1=fmt(D,rawm,c); open(R+'tools/office/mart25/mart1925.json','w',encoding='utf-8').write(t)
t,k2=fmt(S,raws,c); open(R+'tools/office/mart25/sub25.json','w',encoding='utf-8').write(t); print(k1,k2)
new=json.load(open('/tmp/f54/newla.json')); raw=subprocess.check_output(['git','-C',R,'show','HEAD:tools/office/b24/en24.json']).decode(); E=json.loads(raw); n=0
fixla=lambda x:x.replace('mirabíliter ) ','mirabíliter ').replace('Institútrix cujus','Institútrix; cujus').replace('insígnis Anachorétæ,','insígnis Anachoréta,').replace('Maríæ. in Templo','Maríæ in Templo').replace('Viviáni, Epíscopi et Confessóris.','Viviáni, Epíscopi et Confessóris')
import datetime
for i,(d,la) in enumerate(new):
    la=fixla(la); assert la in D[d]['paras'],(d,la[:50]); y=2026 if d>'11-01' else 2027; first=(datetime.date(y,int(d[:2]),int(d[3:]))-datetime.timedelta(1)).isoformat()
    kk='t|'+key(la); assert kk not in E['lines'],kk
    E['lines'][kk]={'batch':'xmas54-mart','en':EN[i],'first':first,'kind':'AI','la':la,'n':1,'src':'AI translation'}; n+=1
t,k3=fmt(E,raw,[dict(indent=1)]); open(R+'tools/office/b24/en24.json','w',encoding='utf-8').write(t); print(n,'English lines',k3)
