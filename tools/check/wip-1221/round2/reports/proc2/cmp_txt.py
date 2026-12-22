# every Latin word of proc_saints.py (accents kept) against the machine text of the pages of 1913 and 1930: prints the words that neither / only one has
import json,re,sys
sys.path.insert(0,'/tmp/wt-proc2/tools/proc'); import proc_saints as d
def words(b,rng,off):
    t=''
    for n in rng:
        for x in json.load(open(b%(n+off))): t+=x['text']+'\n'
    t=re.sub(r'[-·•]\s*\n','',t).replace('\n',' ').replace('ş','s').replace('ı','i')
    return set(re.findall(r"[^\W\d_]+",t)),re.sub(r'[^a-záéíóúæœǽ]','',t.lower())
V='/home/claude/rites/vision/'
w13,s13=words(V+'vision_1913_Processionarium_Cormier/p%04d.json',list(range(96,124))+[160],16); w30,s30=words(V+'vision_1930_Processionarium/p%04d.json',range(61,76),0)
import unicodedata
def plain(x): return unicodedata.normalize('NFD',x.lower()).encode('ascii','ignore').decode() if not re.search('[æœ]',x.lower()) else unicodedata.normalize('NFD',x.lower().replace('æ','ae').replace('œ','oe')).encode('ascii','ignore').decode()
P13={plain(x.replace('ǽ','æ')) for x in w13}; P30={plain(x.replace('ǽ','æ')) for x in w30}
L13={x.lower() for x in w13}
seen=set(); no=[]; acc=[]
for s in d.SECTIONS:
    for it in s['items']:
        if it[0] in('rub','txt'):
            for x in re.findall(r"[^\W\d_]+",it[1]):
                if x in seen: continue
                seen.add(x); p=plain(x)
                a,b=p in P13 or p in plain(s13), p in P30 or p in plain(s30)
                if not a or not b: no.append((x,'1913' if a else '','1930' if b else ''))
                if x.lower() not in L13 and x.lower() not in s13: acc.append(x)
print(len(seen)); print('not in one or both:',no); print('not with these accents in 1913 text:',acc)
