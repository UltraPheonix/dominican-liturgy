import json,re,sys,unicodedata
exec(open('/tmp/f54/mfix.py').read())
R='/tmp/wt-f54/'; p=R+'tools/office/mart25/mart1925.json'; raw=open(p,encoding='utf-8').read(); D=json.loads(raw)
E=json.load(open(R+'tools/office/b24/en24.json',encoding='utf-8'))['lines']
def key(x): return re.sub(r'\s+', ' ', re.sub(r'[^a-z ]', ' ', ''.join(c for c in unicodedata.normalize('NFD', x.lower().replace('æ', 'ae').replace('ǽ', 'ae').replace('œ', 'oe').replace('j', 'i')) if not unicodedata.combining(c)))).strip()
out={}
for k,a,b in F:
    t='\n'.join(D[k]['paras']); n=t.count(a)
    if n!=1: print('??',k,n,a[:60]); continue
    old=set(t.split('\n')); t2=t.replace(a,b); D[k]['paras']=t2.split('\n')
    for q in t.split('\n'):
        if q not in t2.split('\n'):
            e=E.get('t|'+key(q)); print('OLD',k,q[:70],'…| EN:',(e or {}).get('en','-- none')[:3000] if len(sys.argv)>1 else bool(e))
    for q in t2.split('\n'):
        if q not in old: e=E.get('t|'+key(q)); print('   NEW',k,q[:80],'|',(e['en'][:80] if e else '-- none'))
json.dump(D,open('/tmp/f54/mart_new.json','w',encoding='utf-8'),ensure_ascii=False)
print(repr(raw[:200]), raw.count('\n'))
