import json,glob,os,re,pickle,itertools
R='/tmp/wt-qc/data/'
def load(rite):
    base=R+('office/' if rite=='1954' else 'office1909/')
    common={}
    if os.path.exists(base+'common.json'): common=json.load(open(base+'common.json'))
    sh={}
    for f in glob.glob(base+'psalter/[0-9]*.json'):
        sh[os.path.basename(f)[:2]]=json.load(open(f))
    return base,common,sh
def expand(text,sh):
    out=[]
    for l in text.split('\n'):
        if l[:1]!='§': out.append(l); continue
        k=l[1:]; s=sh.get(k[:2],{}).get(k,'')
        for v in s.split('\n'):
            out.append('\u2060'+v if v and not re.match(r'^[<§]',v) else v)
    return out
def roleok(f,st):
    for c in f:
        if (c=='c' and st['alone']) or (c=='a' and not st['alone']) or (c=='s' and not st['priest']) or (c=='l' and st['priest']) or (c=='f' and not st['full']) or (c=='n' and st['next']): return False
    return True
def roles(lines,st):
    if not any(l[:1]=='⟦' for l in lines): return lines
    o=[]
    for l in lines:
        m=re.match(r'^⟦(\w*)⟧',l)
        if m and not roleok(m.group(1),st): continue
        l=re.sub(r'^⟦\w*⟧','',l)
        if not st['full']: l=re.sub(r' ⟨\w+⟩','',l,count=1)
        o.append(l)
    return o
def cell(text,sh,st):
    lines=roles(expand(text,sh),st); head=''
    if lines and lines[0].startswith('<h>'):
        head=re.sub(r'</?h>','',lines.pop(0)).strip()
    while lines and not lines[0].strip(): lines.pop(0)
    while lines and not lines[-1].strip(): lines.pop()
    return head,lines
STS=[dict(alone=a,priest=p,full=f,next=n) for a in (0,1) for p in (0,1) for f in (0,1) for n in (0,1)]
