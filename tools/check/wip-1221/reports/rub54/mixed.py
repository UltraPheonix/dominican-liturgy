import json,re,datetime as D
from collections import defaultdict
W='/tmp/wt-qc/data/office/'; C=json.load(open(W+'common.json'))
def cat(k):
    k=re.sub(r'pdf \d+(?:[-–, ]+\d+)*','pdf',k)
    if re.search(r'missing from the scan|covered in the scan|has the ends of these lines|text of the 1909|1909 text',k): return 'A 1909 text (1924 page missing from the scan)'
    if re.search(r'which we do not have; the text of 1909|the text of 1909',k): return 'A 1909 text (other)'
    if re.search(r'19(11|13|16)(?!\))',re.sub(r'(pdf|scan)s? [\d\-–, ]+|p\. \d+\*?|pp\. [\d\*\-– ]+','',k)): return 'O Ordo 1913/1916, Completorium 1911, Processionarium 1913'
    if re.search(r'corrected from the Breviary of 1909|Breviar(y|ies) of 1909.{0,40}(print|ha)',k): return 'C 1924 misprint corrected from 1909'
    if re.search(r'as in the Breviary of 1909',k): return 'P only a full stop from 1909'
    if re.search(r'\b1909\b',k): return 'X other mention of 1909'
    if re.search(r'\b1962\b',k): return 'N 1962 Breviary'
    if re.search(r'Divinum',k): return 'D Divinum Officium'
    return None
rows=[];cnt=defaultdict(lambda:defaultdict(set))
d=D.date(2026,11,1)
while d<=D.date(2027,12,31):
    j=json.load(open(W+d.strftime('%Y/%m-%d.json')))
    if j.get('src')=='b24a':
        K=j.get('k',{})
        for h,rs in j['h'].items():
            hd=''
            for r in rs:
                t=j['b'].get(r[0]) or C.get(r[0]) or (C.get('b') or {}).get(r[0]) or ''
                m=re.search(r'<h>(.*?)</h>',str(t)); hd=m.group(1) if m else hd
                k=K.get(r[0]) or K.get(r[1] if len(r)>1 else '') 
                if not k: continue
                c=cat(k)
                if c:
                    tx=re.sub(r'⟦\w*⟧|<h>.*?</h>|<[^>]+>','','\n'.join(q for q in str(t).split('\n') if '⟨' not in q and 'Jube' not in q)).replace('\n',' ').strip()
                    rows.append((str(d),h,hd,c,tx[:90],k[:300])); cnt[c][re.sub(r'\d+','#',k)[:90] if c[0] in 'XO' else ''].add(str(d))
    d+=D.timedelta(1)
open('mixed.tsv','w').write('date\tHour\tpart\tkind\ttext\tcitation in the day file\n'+''.join('\t'.join(x.replace('\t',' ') for x in r)+'\n' for r in rows))
for c in sorted(cnt):
    n=sum(1 for r in rows if r[3]==c); ds=sorted({r[0] for r in rows if r[3]==c}); print(c,n,'rows',len(ds),'days'); 
    if c[0] in 'XO': 
        for k,v in list(cnt[c].items())[:15]: print('    ',len(v),sorted(v)[:3],k)
