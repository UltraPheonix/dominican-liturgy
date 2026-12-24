"""words.py: every word of every score against the words of the site's Latin texts; a word that stands nowhere is a slip, a word cut in two or two run together"""
import re,glob,json,unicodedata,collections,os,sys
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')+'/'
def nf(t):
    t=t.replace('<sp>\'ae</sp>','ǽ').replace('\u200e','')
    t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c)).lower().replace('æ','ae').replace('œ','oe').replace('ǽ','ae')
    return t.replace('j','i').replace('v','u')
D=collections.Counter()
def feed(t):
    for w in re.findall(r'[^\W\d_]+',re.sub(r'<[^>]*>','',t)): D[nf(w)]+=1
for r in ('office','office1909'):
    C=json.load(open(W+'data/%s/common.json'%r)); C=C.get('b',C)
    for v in C.values():
        if isinstance(v,str): feed(v)
    for f in glob.glob(W+'data/%s/202*/*.json'%r):
        J=json.load(open(f)); K=J.get('k',{})
        for v in K.values(): feed(v)
    for f in glob.glob(W+'data/%s/psalter/*.json'%r): feed(open(f,encoding='utf-8').read())
for f in ('data/masses.js','data/orations.js','data/holyweek_text.js','data/ordinary.js','data/prefaces.js','data/addiv.js'):
    if os.path.exists(W+f): feed(open(W+f,encoding='utf-8').read())
T=json.load(open(W+'data/chant/office.json')); used=collections.defaultdict(list)
for k,v in T.items(): used[v[0].split('!')[0].split('~')[0]].append(k)
out=[]
for f in sorted(glob.glob(W+'data/chant/op/*.gabc')+glob.glob(W+'gabc/*.gabc')):
    try: s=open(f,encoding='utf-8').read()
    except: continue
    i=os.path.basename(f)[:-5]
    b=s[s.rfind('%%')+2:] if '%%' in s else s
    b=re.sub(r"<sp>'(ae|æ)</sp>",'ǽ',b); b=re.sub(r"<sp>'(oe|œ)</sp>",'œ',b); b=re.sub(r'<v>\\\'y</v>','ý',b); b=re.sub(r'<sp>ae</sp>|<v>\\ae</v>','æ',b); b=re.sub(r'<sp>oe</sp>','œ',b)
    b=re.sub(r'<alt>.*?</alt>|<v>[^<]*</v>|<sp>[^<]*</sp>|<c>|</c>|<sc>|</sc>|<b>|</b>|<nlba>|</nlba>|<eu>|</eu>|<pr>|</pr>|<clear>|</clear>','',b); b=re.sub(r'<i>([aeiouyæœáéíóúýǽmAEIOU]{1,3})</i>',r'\1',b); b=re.sub(r'<i>.*?</i>','',b); b=re.sub(r'[{}]','',b)
    t=re.sub(r'\([^()]*\)','\u00b7',b); t=re.sub(r'(?<=\w)-(?=·)','',t)
    # words: runs of letters and middle dots
    ws=re.findall(r'[^\W\d_](?:[·\u0301]*[^\W\d_])*\.?',t)
    ws=[w.replace('·','') for w in ws]
    for j,w in enumerate(ws):
        ab=w.endswith('.'); n=nf(w.rstrip('.'))
        if D[n] or len(n)<2 and n in 'aeo' or n in ('eu','ou','euouae','u'): continue
        near=' '.join(ws[max(0,j-2):j+3])
        # cut in two?
        kind='unknown'
        if j+1<len(ws) and D[n+nf(ws[j+1].rstrip('.'))]: kind='cut'
        elif j and D[nf(ws[j-1].rstrip('.'))+n]: kind='cut'
        elif any(D[n[:q]] and D[n[q:]] and q>1 and len(n)-q>1 for q in range(2,len(n)-1)): kind='run together?'
        elif ab and any(1 for z in D if z.startswith(n)) : kind='abbreviation'
        out.append((kind,i,w,near,bool(used.get(i))))
C=collections.Counter((o[0],o[4]) for o in out); print(len(D),C)
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else '/tmp/words.json','w'),ensure_ascii=False)
