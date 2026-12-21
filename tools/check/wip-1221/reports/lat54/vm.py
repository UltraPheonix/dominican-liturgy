import json,re,datetime,difflib,unicodedata,sys,csv
M=dict((d,a) for d,a,s in json.load(open('mart_site.json')))
meta=json.load(open('/tmp/m25/meta.json'))
def nf(w): return unicodedata.normalize('NFC',w)
def vwords(p):
    try: L=json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%p))
    except Exception: return []
    ws=[]
    for l in L:
        t=l['text']
        ws+=re.findall(r"[^\W\d_]+",nf(t))
    return ws
def tw(p):
    ws=[]
    try:
        for r in csv.reader(open('/tmp/m25/t/p%04d.tsv'%p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE):
            if len(r)>=12 and r[0]=='5': ws+=re.findall(r"[^\W\d_]+",nf(r[11]))
    except Exception: pass
    return ws
def run(dts):
    out=[]
    for dt in dts:
        d=datetime.date.fromisoformat(dt.replace('/','-'))+datetime.timedelta(1); k=d.strftime('%m-%d')
        p=meta[k][0]
        a=M[dt]; sw=[]
        for l in a.split('\n')[1:]:
            t=re.sub(r'<[^>]+>|⟦[^⟧]*⟧|⟨\d+\w*⟩','',l)
            if t.startswith(('℣','℟')): continue
            sw+=re.findall(r"[^\W\d_]+",nf(t))
        vw=vwords(p-1)+vwords(p)+vwords(p+1)
        # for each site word, need an exact match somewhere in vw in sequence: use difflib on bare
        vs=set(vw)
        bad=[w for w in sw if w not in vs and w.lower() not in vs]
        out.append((dt,k,p,len(sw),bad))
    return out
if __name__=='__main__':
    days=sorted(x for x in M if '2026/12-22'<=x<='2027/01-13' and x[:4]!='2028')
    for r in run(days): print(r[0],r[1],r[2],r[3],len(r[4]),r[4][:40])
