# en.py LATIN-BEGINNING ... : the English the site has for a Latin line (rites json, processions, offices' common files by block pairing)
import json,sys,re,glob,unicodedata
W='/tmp/wt-chap/'
def pl(s): return re.sub(r'[^a-z ]','',''.join(c for c in unicodedata.normalize('NFD',re.sub(r'<[^>]*>|\[\+|\]|\*','',s)) if not unicodedata.combining(c)).lower().replace('æ','ae').replace('œ','oe').replace('j','i')).strip()
Q=[pl(x) for x in sys.argv[1:]]
got={q:[] for q in Q}
for f in glob.glob(W+'data/rites/*.json'):
    try: d=json.load(open(f))
    except: continue
    if 'editions' not in d: continue
    for e in d['editions'].values():
        for p in e['parts']:
            for l in p['lines']:
                a=pl(l.get('la',''))
                for q in Q:
                    if a.startswith(q) and l['en'] not in [x[1] for x in got[q]]: got[q].append((f.split('/')[-1],l['en']))
S=json.load(open(W+'data/office1909/common.json'))
def split(b): return [re.sub(r'^(⟦[a-z]+⟧)|<[^>]*>[^<]*</[^>]*>','',x).strip() for x in b.split('\n')]
import itertools
keys=None
for day in ('2027-01-12','2027-02-21','2027-03-09','2027-05-15','2027-05-16','2027-05-18','2027-07-02','2027-08-02','2027-08-04','2027-10-02','2027-08-10','2027-01-17','2027-01-18'):
    try: o=json.load(open(W+'data/office1909/2027/%s.json'%day))
    except Exception as ex:
        continue
    def walk(x):
        if isinstance(x,dict):
            for k,v in x.items(): walk(v)
        elif isinstance(x,list):
            if len(x)>=2 and all(isinstance(z,str) for z in x[:2]):
                a,b=[S.get(z,z) for z in x[:2]]
                A,B=split(a),split(b)
                if len(A)==len(B) and A!=B:
                    for u,v in zip(A,B):
                        for q in Q:
                            if pl(u).startswith(q) and v not in [z[1] for z in got[q]]: got[q].append((day,v))
            for z in x: walk(z)
    walk(o)
for q in Q:
    print('##',q)
    for f,v in got[q][:3]: print('  ',f,':',v[:700])
