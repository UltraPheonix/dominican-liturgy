# the dots reading of the 1909 Breviary as one text file per pdf page, in the shape of tools/b09/reocr.sh's (offices.ocr_page)
import json, re, os, sys, glob
def jl(f):
    s=open(f).read()
    try: return json.loads(s)
    except Exception:
        try: return json.loads(re.sub(r'\\(?![\"\\/bfnrtu])', r'\\\\', s))
        except Exception: return None
n=bad=0
for vol in sys.argv[1:]:
    for f in sorted(glob.glob('/home/claude/dots/breviarium_1909_%s/p*.json'%vol)):
        p=int(f[-9:-5]); B=jl(f)
        if B is None: bad+=1; continue
        ls=[]
        for b in B:
            if b.get('category') in ('Page-header','Page-footer','Picture'): continue
            t=b.get('text') or ''
            t=re.sub(r'<[^>]+>','',t)
            ls+= [l for l in t.split('\n')]
        open('/tmp/b09/ocr_dots/%s-%04d.txt'%(vol,p),'w').write('\n'.join(ls)); n+=1
print(n,'pages',bad,'unreadable')
