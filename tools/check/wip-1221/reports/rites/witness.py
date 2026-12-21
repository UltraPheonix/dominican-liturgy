# compares every Latin line of data/rites/anointing.json and psalms.json with the Mac's machine reading of the same page (accents, case, stops ignored)
import json,re,unicodedata,difflib
V='/home/claude/rites/vision/vision_'; B={'Processionarium 1913':'1913_Processionarium_Cormier','Processionarium 1930':'1930_Processionarium'}
def bare(s):
    s=s.replace('æ','ae').replace('ǽ','ae').replace('Æ','Ae').replace('œ','oe').replace('Œ','Oe')
    return re.sub(r'[^a-z0-9 ]+',' ',''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower().replace('j','i')).split()
cache={}
def page(book,n):
    k=(book,n)
    if k not in cache:
        L=json.load(open(V+B[book]+'/p%04d.json'%n)); t=''
        if '1930' in book:   # two columns of a double page: left page first
            L=sorted(L,key=lambda x:(x['box'][0]>0.48))
        for x in L:
            s=x['text'].strip()
            t+= s[:-1] if s.endswith('-') else s+' '
        cache[k]=bare(t)
    return cache[k]
def src(s):
    m=re.match(r'(Processionarium \d+), pp?\. [\d-]+ \(pdf (\d+)(?:-(\d+))?\)',s)
    return m and (m.group(1),int(m.group(2)),int(m.group(3) or m.group(2)))
def clean(s):
    s=re.sub(r'\[\[[^|]*\|(.*?)\]\]',r'\1',s); s=re.sub(r'\{([^{}]*)\}',lambda m:m.group(1).split('|')[0],s); return re.sub(r'\[\+[^\]]*\]','',s)
def cmp(tag,la,s):
    m=src(s)
    if not m: return 0
    T=[]; [T.extend(page(m[0],n)) for n in range(m[1],m[2]+1)]
    w=bare(clean(la)); 
    sm=difflib.SequenceMatcher(None,T,w,autojunk=False)
    # best window: align words
    bl=[b for b in sm.get_matching_blocks() if b.size]
    joined=''.join(T); miss=[]
    cov=set()
    for b in bl: cov.update(range(b.b,b.b+b.size))
    i=0
    while i<len(w):
        if i in cov: i+=1; continue
        j=i
        while j<len(w) and j not in cov: j+=1
        q=''.join(w[max(0,i-1):j+1])
        if q not in joined and ''.join(w[i:j]) not in joined:
            best=(0,'')
            for x in range(0,max(1,len(T))):
                for ln in (j-i+1,j-i+2,j-i+3):
                    c=T[x:x+ln]; r=difflib.SequenceMatcher(None,q,''.join(c),autojunk=False).quick_ratio()
                    if r>best[0]-.02:
                        r=difflib.SequenceMatcher(None,q,''.join(c),autojunk=False).ratio()
                        if r>best[0]: best=(r,' '.join(c))
            miss.append((' '.join(w[max(0,i-1):j+1]),best[1],round(best[0],2)))
        i=j
    if miss: print(tag,'|',s.split(', ',1)[1],'|',miss)
    return len(w)
n=0
A=json.load(open('/tmp/wt-rites/data/rites/anointing.json'))
for e,v in A['editions'].items():
    for p in v['parts']:
        for l in p['lines']:
            if l['k']!='S' and not l.get('rep'): n+=cmp(e+' '+p['id'],l['la'],l['src'])
P=json.load(open('/tmp/wt-rites/data/rites/psalms.json'))
for e,ps in P.items():
    for q in ps:
        for v in q['v']:
            pages={'1913':lambda p:p+16,'1930':lambda p:(p-p%2+26)//2}[e]
            a=pages(q['p']); n+=cmp(e+' ps'+v[0],v[1],'Processionarium %s, p. %d (pdf %d-%d)'%(e,q['p'],a,a+2))
print(n,'words compared')
