import json,re,glob,csv,collections,unicodedata
def bare(w):
    w=''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c))
    w=w.replace('œ','oe').replace('Œ','Oe').replace('æ','ae').replace('Æ','Ae')
    return w.lower().replace('j','i').replace('v','u')
V=collections.Counter();T=collections.Counter()
for f in glob.glob('/tmp/m25/vision_martyrologium_1925/p*.json'):
    for l in json.load(open(f)):
        for w in re.findall(r'[^\W\d_]+',unicodedata.normalize('NFC',l['text'].replace('-\n',''))): V[bare(w)]+=1
for f in glob.glob('/tmp/m25/t/*.tsv'):
    for r in csv.reader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        if len(r)>=12 and r[0]=='5':
            for w in re.findall(r'[^\W\d_]+',unicodedata.normalize('NFC',r[11])): T[bare(w)]+=1
M=json.load(open('mart_site.json'))
S=collections.defaultdict(list)
for dt,a,s in M:
    for l in a.split('\n')[1:]:
        t=re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨\d+\w*⟩','',l)
        if t.startswith(('℣','℟')): continue
        for w in re.findall(r'[^\W\d_]+',unicodedata.normalize('NFC',t)): S[w].append(dt)
none=[(w,len(d),d[0]) for w,d in S.items() if V[bare(w)]==0 and T[bare(w)]==0]
print(len(none))
print(sorted(none,key=lambda x:-x[1]))
json.dump(none,open('mart_none.json','w'),ensure_ascii=False)
