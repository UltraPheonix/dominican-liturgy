# fv.py regex : search the machine text of the rites' books (Vision), printing book, page file and context
import json,re,glob,os,sys,unicodedata
def plain(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c)).lower()
R=re.compile(plain(sys.argv[1])); B=sys.argv[2].split(',') if len(sys.argv)>2 else ['1913','1930','form','1869']
for b in sorted(os.listdir('/home/claude/rites/vision')):
    if not any(x in b for x in B): continue
    for p in sorted(glob.glob('/home/claude/rites/vision/'+b+'/p*.json')):
        d=json.load(open(p)); d=d if isinstance(d,list) else d.get('lines') or d.get('text') or []
        t=plain(' '.join(l['text'] if isinstance(l,dict) else str(l) for l in d))
        for m in R.finditer(t): print(b[7:13],os.path.basename(p)[1:5],'…'+t[max(0,m.start()-60):m.end()+100])
