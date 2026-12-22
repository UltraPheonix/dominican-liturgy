# every line taken from a Breviary, against the machine text of its page (accents, commas and all); prints what differs
import json,re,subprocess,difflib
W='/tmp/wt-chap/data/rites/'; C={}
def page(b,n):
    if (b,n) not in C:
        t=subprocess.run(['python3','/tmp/qc/t/q.py','page',b,str(n)],capture_output=True,text=True).stdout
        t='\n'.join(re.sub(r'^\[[^\]]*\] ?','',l) for l in t.split('\n') if not l.startswith('[Page-h')); C[b,n]=re.sub(r'\s+',' ',re.sub(r'(\w)-\s*\n?\s*(?=\w)',r'\1',t))
    return C[b,n]
tok=lambda s: re.findall(r"[^\W\d_]+|[,;:.?!]",s)
seen=set()
for r in ('chapter','gencap','election','visit','refectory'):
    d=json.load(open(W+r+'.json'))
    for ed,e in d['editions'].items():
        for p in e['parts']:
            for l in p['lines']:
                m=re.match(r'Breviarium (1909|1924).*\(pdf (\d+)',l['src'])
                if not m or l['k'] in('H2','O'): continue
                la=l['la']
                la=re.sub(r'\[\[[^|]*\|(.*?)\]\]','',la); la=re.sub(r'\{([^{}|]*)\|[^{}]*\}',r'\1',re.sub(r'\[\+[^\]]*\]','',la)).replace('⁎','').replace('*','').replace('✠','')
                key=(m.group(1),m.group(2),la)
                if key in seen: continue
                seen.add(key); b='1909.1' if m.group(1)=='1909' else '1924'; n=int(m.group(2))
                T=tok(page(b,n)+' '+page(b,n+1)); A=tok(la)
                low=lambda x:[w.lower() for w in x]
                sm=difflib.SequenceMatcher(None,low(T),low(A),autojunk=False)
                bl=[x for x in sm.get_matching_blocks() if x.size]
                if not bl: print(r,ed,p['id'],'NOT FOUND',la[:80]); continue
                best=max(bl,key=lambda x:x.size); s=max(0,best.a-best.b); w=T[s:s+len(A)+2]
                df=[(' '.join(w[i:j]),' '.join(A[k:q])) for op,i,j,k,q in difflib.SequenceMatcher(None,low(w),low(A),autojunk=False).get_opcodes() if op!='equal' and not(op=='delete' and i>=len(A)-2)]
                if df: print(r,ed,p['id'],m.group(2),'|',la[:46],'|',df[:7])
