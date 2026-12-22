import json,glob,re,unicodedata,pickle
def K(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','ae')
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',''.join(c for c in s if not unicodedata.combining(c)).replace('j','i'))
B={}
for t in ('t1','t2'):
    for f in sorted(glob.glob('/tmp/r3/vis/antiphonarium_1862_%s/p*.json'%t)):
        n=int(re.search(r'p(\d+)\.json',f).group(1)); L=json.load(open(f)); s='';idx=[]
        if not isinstance(L,list): L=L.get('lines') or []
        for l in L:
            k=K(l['text']); idx.append((len(s),len(s)+len(k),l.get('box') or l.get('b') or l.get('bbox') or l.get('boundingBox'),l['text'])); s+=k
        B[(t,n)]=(s,idx)
pickle.dump(B,open('B62.pkl','wb')); print(len(B)); print(B[('t1',150)][1][:3])
e=json.load(open('/tmp/qc/out/chant/errors.json'))['letter_mismatches']; T={x['score']:x for x in e}; G=5; out={}
for k,x in T.items():
    if not (k[:2] in('Ta','J1') or k in('11333','18500','18545','18493','17077','6717','5106')): continue
    t=K(x['text'])[:220]; gr=[t[i:i+G] for i in range(len(t)-G+1)]; r=[]
    for p,(s,idx) in B.items():
        h=sum(1 for g in gr if g in s)/len(gr)
        if h>.5: r.append((round(h,2),p))
    r.sort(reverse=True); print(k,x['text'][:44],r[:4])
