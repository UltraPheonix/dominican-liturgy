import re,sys,collections
def parse(fn):
    g=open(fn).read().split('%%',1)[1]
    g=re.sub(r'<i>([NJSC]r?):</i>',lambda m:' @@'+m.group(1)+' ',g)
    g=re.sub(r'<[^>]+>','',g)
    voice='N'; out=[]  # list of (voice, syllables list, bar)
    cur=[]
    for tok in re.finditer(r'@@(\w+)|([^\s()]*)\(([^)]*)\)',g):
        if tok.group(1): voice=tok.group(1); continue
        t,n=tok.group(2),tok.group(3)
        if re.fullmatch(r'[,;:]+\d?|::|Z|z|c\d|cb\d|,_?\d?',n.strip()) or n.strip() in (',',';',':','::'):
            if n.strip() in ('Z','z') or re.fullmatch(r'c\d|cb\d',n.strip()): continue
            out.append((voice,cur,n.strip(),t)); cur=[]; continue
        if t=='' and n.strip()=='' : continue
        cur.append((t,n))
    return out
