# the rule for the double Allelúia (1954), day Hours and Compline, against the site
import json,re,sys,collections
sys.path.insert(0,'/tmp/f54')
E=json.load(open('/tmp/f54/o26.json'))+json.load(open('/tmp/f54/o27.json')); E+= [x for x in json.load(open('/tmp/f54/o28.json')) if x['date']=='2028-01-01']
D={d['date']:d for d in E}; import datetime
nxt=lambda x:(datetime.date.fromisoformat(x)+datetime.timedelta(1)).isoformat()
def rule(o,sept):
    if sept: return False,'Septuagesima'
    if o['cls'] in('SUN','SUN1','SUN2'): return False,'Sunday'
    if o['cls'] in ('TD','TD1','TD2'): return True,'TD'
    if o['cls'] in ('INOCT','OCTD') and o['grade'] in ('solemnis','solemnissima'): return True,'octave '+o['grade']
    if o['inSolemnOctave']: return True,'within a solemn octave'
    return False,''
W=sys.argv[1]
CC=json.load(open(W+'/data/office/common.json'))
def rows(date,h):
    d=json.load(open(W+'/data/office/%s/%s.json'%(date[:4],date[5:]))); return [(d.get('b') or {}).get(r[0]) or CC.get(r[0],'') for r in d['h'].get(h,[])]
bad=collections.defaultdict(list); cnt=collections.Counter()
import os
for x in sorted(D):
    if not('2026-11-01'<=x<='2027-12-31'): continue
    o=D[x]; s=o['season']
    if s=='pasch' or '2026-12-24'<=x<='2027-01-13' or x>='2027-12-24': continue
    for h,rx in (('Prima','Jesu Christe'),('Tertia',''),('Sexta',''),('Nona','')):
        want,why=rule(o,s in('sept','quad','pass')); t=[a for a in rows(x,h) if a.startswith('<h>Responsorium breve')]
        if not t: cnt['none '+h]+=1; continue
        has='Allelúia, allelúia' in t[0]; cnt[(h,want,has)]+=1
        if has!=want: bad[h].append((x,o['title'] or o['key'],o['cls'],o['grade'],want,why))
    ev=D[nxt(x)] if o['vesperae']['of']=='next' else o
    sept=s in('sept','quad','pass') or ev['season'] in ('sept','quad','pass') or ev['season']=='pasch'
    want,why=rule(ev,sept); t=[a for a in rows(x,'Completorium') if a.startswith('<h>Responsorium breve')]
    if not t: cnt['none C']+=1; continue
    has='llelúia' in t[0]; cnt[('Compl',want,has)]+=1
    if has!=want: bad['Completorium'].append((x,ev['title'] or ev['key'],ev['cls'],ev['grade'],want,why))
if __name__=='__main__':
    for k,v in cnt.items(): print(k,v)
    for h,v in bad.items():
        print('==',h,len(v))
        for r in v[:400 if len(sys.argv)>2 else 14]: print('  ',*r)
