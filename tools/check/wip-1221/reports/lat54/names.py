import json,glob,re,unicodedata,collections
def bare(w): return ''.join(c for c in unicodedata.normalize('NFD',w) if not unicodedata.combining(c)).lower()
fs=sorted(glob.glob('/tmp/wt-qc/data/office/20*/*.json'))
pat=re.compile(r'\b(?:beát[íiaeoæ]\w*|sanct[íiaeoæ]\w*|beáto|sancto)\s+([A-ZÁÉÍÓÚ][\wáéíóúæœǽ]+(?:\s+(?:de|a|ab|ex)\s+[A-ZÁÉÍÓÚ][\wáéíóúæœǽ]+)?)')
bad=[]; n=0
for f in fs:
    d=json.load(open(f))
    if d.get('src')!='b24a': continue
    dt=f[-15:-5]
    head=' '.join(d['t'])+' '+' '.join(re.sub(r'<[^>]+>','',d['b'].get(r[0],'')).split('\n')[0] for h in d['h'].values() for r in h)
    hb=bare(head)
    for h,rows in d['h'].items():
        for r in rows:
            s=d['b'].get(r[0],'')
            if 'Orémus' not in s: continue
            m=s.split('Orémus')[-1]
            names=pat.findall(m)
            for nm in names:
                n+=1
                tok=bare(nm.split()[0])
                if tok[:5] not in hb: bad.append((dt,h,nm,d['t'][0][:50]))
print(n,len(bad))
c=collections.Counter(b[2] for b in bad); print(c.most_common(60))
json.dump(bad,open('names_bad.json','w'),ensure_ascii=False)
