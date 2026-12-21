# length ratio English/Latin of each lesson, chapter, prayer, responsory part on the 17 days: outliers show mismatched English
import json,re,sys,datetime,statistics
W='/tmp/wt-qc/data/office/'; C=json.load(open(W+'common.json'))
d=datetime.date(2026,12,21); rows=[]; seen=set()
strip=lambda t:re.sub(r'<[^>]+>|⟦\w+⟧|⟨[^⟩]*⟩','',t)
while d<=datetime.date(2027,1,6):
    D=json.load(open(W+f'{d.year}/{d:%m-%d}.json')); B=D.get('b') or {}; P=D.get('p') or {}
    g=lambda i:B.get(i) or P.get(i) or C.get(i) or ''
    for h,rs in D['h'].items():
        for i,r in enumerate(rs):
            if len(r)<2 or tuple(r[:2]) in seen: continue
            seen.add(tuple(r[:2])); la=g(r[0]).split('\n'); en=g(r[1]).split('\n')
            if len(la)!=len(en): 
                if len([x for x in la if x.strip()])!=len([x for x in en if x.strip()]): print('LINES',d,h[:4],i,len(la),len(en),strip(la[0])[:40]); 
                continue
            for a,b in zip(la,en):
                a,b=strip(a),strip(b)
                if len(a)>45: rows.append((len(b)/len(a),str(d),h[:4],i,a[:70],b[:70],len(a),len(b)))
    d+=datetime.timedelta(1)
rows.sort(); print(len(rows),statistics.median(x[0] for x in rows))
for x in rows[:30]+rows[-45:]: print('%.2f %s %s%d %d/%d | %s | %s'%(x[0],x[1],x[2],x[3],x[6],x[7],x[4],x[5]))
