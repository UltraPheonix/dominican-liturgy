# keyword parity Latin/English over distinct pairs of the 95 days
import re,glob,os,collections,unicodedata,json,sys
from s import Day
def n(t): return ''.join(c for c in unicodedata.normalize('NFD',t.replace('æ','ae').replace('œ','oe').replace('Æ','Ae').replace('ǽ','ae')) if not unicodedata.combining(c)).lower()
K=[('allelu','allel'),(r'\bdomin(us|e|um|o|i)\b','lord|sir|master|god|dominic'),(r'\bde(us|um|o|i)\b',r'god|divin|lord|deity'),(r'christ','christ'),(r'\bjes','jes'),(r'\bmari(a|ae|am)\b','mary|maria'),(r'\bspiritu|\bspiritus','spirit|ghost|breath|wind'),(r'\bpat(er|rem|ris|ri|re)\b','father'),(r'\bfili(us|um|i|o)\b','son|child'),(r'\bvirg','virgin|maid'),(r'\bmart','mart|witness'),(r'\bpetr','peter|petra|rock'),(r'\bcrux|\bcruc','cross|cruci'),(r'\bcael','heav|sk[iy]|cele|air|starry'),(r'\bterr','earth|land|ground|world|terr|country'),(r'\bcor(da|de|di|dis|dibus)?\b','heart|mind|breast|courage'),(r'\bsanct','saint|holy|sanct|hallow|holi|ghost'),(r'\bsurre','ris|rose|arose'),(r'\bmort','death|dead|die|mort|dying'),(r'\bvit(a|ae|am)\b','life|live|living|vine'),(r'\bgaud','joy|glad|rejoic|delight'),(r'\blaud','prais|laud|commend'),(r'\bglori','glor|boast'),(r'\bgrati','grace|thank|favou?r|free|gratuit|sake|pleas'),(r'\bmisericord','merc|compass|pit'),(r'\bjust','just|right|joseph'),(r'\boculi|\boculos','eye|sight'),(r'\bpac(em|is|e)\b|\bpax\b','peace'),(r'\bangel','angel'),(r'\bverb','word|speech|say|mouth')]
P=collections.OrderedDict(); L=set()
for f in sorted(glob.glob('/tmp/qc/out/r09a/D2p1/data/office1909/2027/*.json')):
    d=os.path.basename(f)[:5]
    for w in('new','live'):
        D=Day(w,'2027-'+d)
        for h,rows in D.D['h'].items():
            for r in rows:
                if len(r)<2 or not r[1]: continue
                a=D.g(r[0]).split('\n'); b=D.g(r[1]).split('\n')
                if len(a)!=len(b): continue
                for x,y in zip(a,b):
                    if '<n>' in x or x.startswith('§') or 'in preparation' in y: continue
                    if w=='new': P.setdefault((x,y),[]).append(d+h[:4])
                    else: L.add((x,y))
out=[]
for (x,y),w in P.items():
    a=n(x); b=n(y)
    miss=[l for l,e in K if re.search(l,a) and not re.search(e,b)]
    if 'allel' in b and 'allel' not in a: miss.append('+allel')
    ln=len(re.sub('<[^>]*>','',x))
    s=len(miss)*100/max(ln,40)
    if miss: out.append((s,len(w),w[0],(x,y) in L,miss,x,y))
out.sort(key=lambda t:-t[0])
json.dump(out,open('enkey.json','w'),ensure_ascii=False)
print(len(P),len(out))
