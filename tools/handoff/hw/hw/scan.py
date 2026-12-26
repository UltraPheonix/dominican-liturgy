import re,json,glob
s=open('data/passion_en.js',encoding='utf-8').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
st=open('data/en_stress.js',encoding='utf-8').read(); st2=open('data/en_stress_of.js',encoding='utf-8').read()
W=set(re.findall(r"[\"']?([a-z']+)[\"']?\s*:",st+st2))|set(re.findall(r"[a-z']+",st.lower()+st2.lower()))
seen=set(); odd={}
for k in ('mt','mt59','mc','mc59','lc','lc59','jo'):
    for b in D[k]['blocks']:
        if b['t']=='R' or b['id'] in seen: continue
        seen.add(b['id'])
        g=open('gabc/%s.gabc'%b['id'],encoding='utf-8').read().split('%%\n')[1]
        if re.match(r'\(c\d\) \([;:,]',g): print('BAR FIRST',b['id'],g[:40])
        t=re.sub(r'\(([^)]*)\)',lambda m:'' if not re.fullmatch(r'[,;:]+',m[1]) else '|'+m[1]+'|',g); t=re.sub(r'<sc>(.)\.</sc>',r'{\1}',t); t=re.sub(r'\s+',' ',t)
        for q in (r'““|””|["\']',r' [.,;:!?](?!\|)',r'[a-z] (?:\|[^|]*\| )?(?:The|And|Then|He|But|When) ',r'[.!?][”’]* (?:\|[^|]*\| )?[a-z]',r'\|::\| [^{✠A-Z“‘ ]',r'[a-zA-Z]\|',r'--|\{[^csNSC]'):
            for m in re.finditer(q,t): print(b['id'][13:],repr(m[0]),'…',t[max(0,m.start()-50):m.end()+40])
        for w in re.findall(r"[A-Za-z’'-]+",re.sub(r'\|[^|]*\||\{.\}','',t)):
            w=w.lower().replace('’',"'").strip("'-")
            for x in w.split('-'):
                if x and x not in W and x.rstrip("s").rstrip("'") not in W: odd.setdefault(x,b['id'][13:])
print(odd)
