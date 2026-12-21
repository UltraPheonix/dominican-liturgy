import json,glob,re,itertools,collections,sys,os
W='/tmp/wt-qc/'
HOURS=['Matutinum','Laudes','Prima','Tertia','Sexta','Nona','Vespera','Completorium']
RITES={'1954':'data/office/','1909':'data/office1909/'}
def ok(f,alone,priest,full,nxt):
    for c in f:
        if (c=='c' and alone) or (c=='a' and not alone) or (c=='s' and not priest) or (c=='l' and priest) or (c=='f' and not full) or (c=='n' and nxt): return False
    return True
FL=re.compile(r'^⟦(\w*)⟧')
CAER=re.compile(r' ⟨\w+⟩')
def load_shards(base):
    sh={}
    for f in glob.glob(W+base+'psalter/*.json'):
        sh[os.path.basename(f)[:2]]=json.load(open(f))
    return sh
def expand(text,sh,miss):
    out=[]
    for l in text.split('\n'):
        if l[:1]!='§': out.append(l);continue
        k=l[1:]; s=sh.get(k[:2],{}).get(k)
        if s is None: miss.append(k); s=''
        for v in s.split('\n'):
            out.append('\u2060'+v if v and not re.match(r'^[<§]',v) else v)
    return out
def cell(id,day,common,sh,flags,miss):
    raw=(day['b'].get(id) if id in day['b'] else common.get(id,'')) if id else ''
    lines=expand(raw,sh,miss)
    alone,priest,full,nxt=flags
    res=[]
    for l in lines:
        m=FL.match(l)
        if m and not ok(m.group(1),alone,priest,full,nxt): continue
        l=FL.sub('',l)
        if not full: l=CAER.sub('',l,count=1)
        res.append(l)
    head=''
    if res and res[0].startswith('<h>'):
        head=re.sub(r'</?h>','',res.pop(0)).strip()
    while res and not res[0].strip(): res.pop(0)
    while res and not res[-1].strip(): res.pop()
    return head,res,raw
