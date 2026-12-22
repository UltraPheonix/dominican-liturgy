import json,re,glob,sys,unicodedata,pickle,os
def K(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('Æ','ae')
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',''.join(c for c in s if not unicodedata.combining(c)).replace('j','i'))
B={}
for b in ('antiphonarium_1933','matutinum_1936'):
    for f in sorted(glob.glob('am/vision_%s/p*.json'%b)):
        n=int(f[-9:-5]); L=json.load(open(f)); s='';idx=[]
        for l in L:
            k=K(l['text']); idx.append((len(s),len(s)+len(k),l['box'],l['text'])); s+=k
        B[(b,n)]=(s,idx)
pickle.dump(B,open('B.pkl','wb')); print(len(B))
