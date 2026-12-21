import re
CAPS={'JOSEPH':'Joseph','PLACUIT':'Placuit','DIXIT':'Dixit','OMNIUM':'Omnium','PROFECTO':'Profecto','MANIFESTUM':'Manifestum','ANTIQUA':'Antiqua','QUAMQUAM':'Quamquam','IN':'In'}
def clean(s):
    s=re.sub(r'\s+([:;?!])',r'\1',s); s=re.sub(r'(\w)- (\w)',r'\1\2',s); s=s.replace(' ##','').strip()
    s=re.sub(r'\s*Tu autem\.\.\.$','',s)
    m=re.match(r'([A-ZÆŒ]{2,})(.*)',s)
    if m and m.group(1) in CAPS: s=CAPS[m.group(1)]+m.group(2)
    s=re.sub(r'^Manifestumest','Manifestum est',s)
    return s.strip()
def resp(s):
    s=clean(s)
    a,rest=re.split(r'\s*\*\s*',s,1)
    b,rest=rest.split(' V. ',1)
    v,rest=rest.split(' — ',1)
    if ' Glória. ' in rest: r1,r2=rest.split(' Glória. ',1)
    else: r1,r2=rest,False
    return [a.strip(),b.strip(),[v.strip()],[r1.strip(),r2.strip() if r2 else False]]
def ants(s):
    s=clean(s); parts=[p.strip() for p in re.split(r'Aña\.\s*',s) if p.strip()]
    last=parts[-1]; a3,vr=last.split(' V. ',1); v1,v2=vr.split(' R. ',1)
    return parts[:-1]+[a3.strip()], [v1.strip(), v2.strip()]
