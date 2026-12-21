import json,os,re,unicodedata,datetime
def n(s):
    s=''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if not unicodedata.combining(c)).replace('æ','ae').replace('œ','oe').replace('j','i')
    return re.sub(r'[^a-z ]','',s)
B={x['date']:x for x in json.load(open('m39.json'))['res']}
rows=[]
d=datetime.date(2026,11,1)
while d<=datetime.date(2027,12,31):
    f='/tmp/wt-qc/data/office/%d/%02d-%02d.json'%(d.year,d.month,d.day)
    o=json.load(open(f)); t=o['t'][0] if o.get('t') else ''
    name,_,rank=t.partition(' ~ ')
    x=B[d.isoformat()]; of=x.get('office') or {}
    mt=of.get('t') or x.get('la') or ''; mr=(of.get('rank') or '')
    rows.append((d.isoformat(),name,rank,x.get('key'),mt,mr,x.get('rank')))
    d+=datetime.timedelta(days=1)
def toks(s): return [w[:5] for w in n(s).split() if len(w)>=4 and w not in('sancti','sanctae','confessoris','virginis','apostoli','martyris','dominica','festum','beatae','beati')]
bad=[]
for r in rows:
    a=set(toks(r[1])); b=set(toks(r[4]))
    rk=lambda s:('TD1' if 'I classis' in s and 'Totum' in s and 'II' not in s.split('Totum')[-1].split('classis')[0] else s)
    ok = bool(a&b) or not a or not b
    if not ok: bad.append(r)
print(len(rows),len(bad))
for r in bad: print(r[0],'| OFFICE:',r[1][:50],'/',r[2],'| MASS:',r[3],r[4][:45],'/',r[5],'/',r[6])
json.dump(rows,open('cmp_rows.json','w'))
