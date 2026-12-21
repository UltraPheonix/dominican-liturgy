import json,sys,re,subprocess,al
from PIL import Image
def blocks(p):
    return json.loads(open('%s/p%04d.json'%(al.RAW,p),encoding='utf-8').read(),strict=False)
def locate(p,pat):
    B=blocks(p); W=max(b['bbox'][2] for b in B if 'bbox' in b); H=max(b['bbox'][3] for b in B if 'bbox' in b)
    out=[]
    for b in B:
        if 'bbox' in b and re.search(pat,b.get('text',''),re.I|re.S):
            out.append((b['bbox'],W,H))
    return out
if __name__=='__main__':
    p=int(sys.argv[1]); pat=sys.argv[2]
    for bb,W,H in locate(p,pat): print(bb,W,H)
