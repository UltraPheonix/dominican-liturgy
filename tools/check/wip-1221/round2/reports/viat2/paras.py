import re
def paras(f):
    """[(pages, text)] : paragraphs of a raw file, joined over the page breaks"""
    out=[]; pg=None; cont=False
    for l in open(f,encoding='utf-8').read().split('\n'):
        m=re.match(r'## (\d+)$',l)
        if m:
            pg=int(m.group(1)); cont=bool(out) and (out[-1][1].endswith(' ') or bool(re.search(r'[a-zæœáéíóúý]-$',out[-1][1]))); continue
        if not l.strip(): continue
        if cont:
            t=out[-1][1]; t=t[:-1] if t.endswith('-') else t; out[-1]=(out[-1][0]+[pg],t+l); cont=False
        else: out.append(([pg],l))
    return out
if __name__=='__main__':
    import sys
    for i,(p,t) in enumerate(paras(sys.argv[1])): print(i,p,t[:70],'...',t[-25:])
