# what the book prints under AD I./II. VESPERAS: antiphon on the psalms, chapter, hymn, versicle, Magnificat antiphon (vol 1)
import json,re,os,sys
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
last='';on=0
for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
    p='/tmp/w09/breviarium_1909_v1/p%04d.json'%n
    if not os.path.exists(p): continue
    B=[re.sub(r'\s+',' ',re.sub(r'-\n','',x.get('text') or '')) for x in lj(p)]
    for i,t in enumerate(B):
        t=re.sub(r'^#+ ','',t)
        if re.match(r'-?DIE [XVIJ]+\. ?[A-Z]+',t) and len(t)<90: last=t
        m=re.match(r'(AD|IN) (I|II|1|UTR)[A-Z]*\.? VESP',t)
        if m: on=14; print('\n%d %s | %s :'%(n,last[:44],t[:20]),end=' '); continue
        if on:
            on-=1
            if re.match(r'(AD (MATUT|LAUD|COMPL|UTRUM|PRIM)|DIE |PER OCT|IN OCT)',t): on=0; continue
            if re.search(r'Super Psalmos|Capitulum|Hymnus|Magnificat',t): print('{'+t[:135]+'}',end=' ')
            elif re.match(r'Hymnus',B[i-1].strip('# ')) : print('<'+t[:32]+'>',end=' ')
