# the English of the burial's psalms against the Office's Douay-Rheims on the site
import sys,re,json,glob,difflib
sys.path.insert(0,'t/tools/rites'); import burial
EN={}
for f in glob.glob('/tmp/wt-push2/data/office1909/psalter/*.json'):
    for k,v in json.load(open(f,encoding='utf-8')).items():
        if '.E' in k:
            for m in re.finditer(r'<n>(\d+):(\d+)</n> ([^\n]*)',v): EN.setdefault(m[1],[]).append(re.sub(r' [*†⁎]','',m[3]))
nz=lambda s:re.sub(r'[^a-z ]','',re.sub(r'\s+',' ',s.lower().replace('⁎',' ').replace('’',''))).split()
for n,rows in burial.PSALMS.items():
    pool=[nz(x) for x in EN.get(str(n),[])]
    if not pool: print(n,'not in psalter'); continue
    whole=' '.join(' '.join(p) for p in pool)
    for la,x,y,en in rows:
        w=' '.join(nz(en))
        if w in whole or 'eternal rest' in w: continue
        b=max(pool,key=lambda p:difflib.SequenceMatcher(None,w.split(),p).ratio()); print(n,'|',w,'\n      site:',' '.join(b))
