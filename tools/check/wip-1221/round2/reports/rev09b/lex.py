import re,glob,json,unicodedata,collections
from corp import lj
def n(t): return ''.join(c for c in unicodedata.normalize('NFD',t.replace('æ','ae').replace('œ','oe').replace('Æ','Ae').replace('Œ','Oe').replace('ǽ','ae')) if not unicodedata.combining(c)).lower().replace('j','i')
if __name__!="__main__": raise SystemExit
L=collections.Counter()
for v in '12':
    for f in glob.glob('/tmp/w09/breviarium_1909_v%s/p*.json'%v):
        for x in lj(f):
            for w in re.findall(r'[^\W\d_]+',(x.get('text') or '').replace('-\n','')): L[n(w)]+=1
json.dump(L,open('/tmp/claude-0/s/397270239298/scratchpad/lex.json','w'))
print(len(L))
