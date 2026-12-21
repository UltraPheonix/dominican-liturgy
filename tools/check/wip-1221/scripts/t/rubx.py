"""Extract every particular rubric of the three volumes: page, heading path, text -> /tmp/qc/part/BOOK.jsonl"""
import json,re,os,sys
os.makedirs('/tmp/qc/part',exist_ok=True)
def lj(p):
    s=open(p).read()
    try: return json.loads(s,strict=False)
    except Exception: return [dict(category=m.group(1),text=m.group(2).replace('\\n','\n')) for m in re.finditer(r'"category": ?"([^"]*)", ?"text": ?"((?:[^"\\]|\\.)*)"',s)]
VB=r'(dicatur|dicantur|dicitur|dicuntur|dicetur|dicentur|fiat|fiant|fit|fiunt|fiet|omittitur|omittuntur|omittatur|omittantur|omisso|omissa|legatur|legantur|leguntur|legitur|sumatur|sumantur|sumuntur|transfer\w*|celebr[ae]tur|repet[ae]tur|repetantur|flect\w*|inclin\w*|incipi[ta]\w*|terminatur|mutatur|mutantur|servetur|serventur|signetur|signatur|notatur|notatum|habet|ponitur|addatur|additur)'
KEY=re.compile(r'(?i)(¶|\bnisi\b|\bsi (vero|autem|dominica|festum|hoc|in|non|fuerit|infra)|\bquando\b|\bMemoria (de|fiat|pro)|\bMemoriæ\b|ut supra|ut in |ut infra|ut ad |ut heri|ut notat|\bpag\.|\bRubric|\bTempore Pasch|\bExtra Temp|\bT\. ?P\.|prout|quotidie|deinceps|usque ad )')
def rubric(t):
    w=t.split()
    if '¶' in t: return True
    return bool(re.search(r'\b'+VB+r'\b',t) and KEY.search(t))
for b,src in (('1924','/home/claude/b1924/breviarium_1924/p%04d.json'),('1909.1','/tmp/w09/breviarium_1909_v1/p%04d.json'),('1909.2','/tmp/w09/breviarium_1909_v2/p%04d.json')):
    out=[]; head=['']*2
    for n in range(75,1700):
        p=src%n
        if not os.path.exists(p): continue
        for x in lj(p):
            t=(x.get('text') or '').strip(); c=x.get('category','')
            if not t: continue
            if c in('Section-header','Title','Page-header') or re.match(r'^(DIE|FERIA|DOMINICA|SABBATO|IN FESTO|IN OCTAVA|AD |IN [IV]+\.? NOCT)',t):
                T=re.sub(r'[#\s]+',' ',t).strip()
                if c=='Page-header': 
                    if len(T)>6: head[0]=T[:70]
                else: head[1]=T[:60]
            # split at sentences only for very long mixed blocks
            parts=re.split(r'(?=¶)|\n(?=¶)',t) if '¶' in t else [t]
            for q in parts:
                q=re.sub(r'\s*\n\s*',' ',q).strip()
                if len(q)<12: continue
                if rubric(q) and (len(q)<1300 or '¶' in q): out.append(dict(p=n,h=head[0],s=head[1],t=q))
    json.dump(out,open('/tmp/qc/part/%s.json'%b,'w'),ensure_ascii=False,indent=0)
    print(b,len(out),'rubrics on',len({o['p'] for o in out}),'pages;',sum(len(o['t']) for o in out),'chars')
