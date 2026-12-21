import json,re,sys,datetime
sys.path.insert(0,'/tmp/f09')
B={'live':'/tmp/wt-f09/data/office1909','head':'/tmp/wt-qc/data/office1909'}; C={k:json.load(open(b+'/common.json')) for k,b in B.items()}
def txt(k,d,h):
    D=json.load(open(B[k]+'/%s/%s.json'%(d[:4],d[5:]))); return '\n'.join((D.get('b') or {}).get(r[0]) or C[k].get(r[0],'') for r in D['h'].get(h,[]))
def al(k,d,h):
    m=re.search(r'<r>℟\.br\.</r> ([^\n]*)',txt(k,d,h)); return None if not m else bool(re.search('Allel[uú][ij]a',m.group(1)))
def ex(s):
    out=[]; y=None; mo=None; prev=None
    for t in re.split(r',\s*',s.strip().rstrip('.')):
        a=t.split('..'); r=[]
        for x in a:
            p=x.split('-')
            if len(p)==3: y,mo,dd=p
            elif len(p)==2: mo,dd=p
            else: dd=p[0]
            r.append(datetime.date(int(y),int(mo),int(dd)))
        d=r[0]
        while d<=r[-1]: out.append(d.isoformat()); d+=datetime.timedelta(1)
    return set(out)
T=ex('2026-11-03..07, 11-11, 11-15, 12-09, 12-14, 12-21, 2027-01-11, 01-17, 01-20..23, 05-25..26, 06-07, 06-11, 06-15, 06-24, 07-01, 07-03..05, 07-14, 07-25..26, 08-07..10, 08-16..21, 08-24, 08-28..09-04, 09-15, 09-21, 09-30, 10-05..11, 10-18, 10-21, 10-28, 10-30, 11-03..07, 11-11, 11-15, 12-06, 12-09, 12-11, 12-13..14, 12-21')
P=ex('2026-11-01, 11-03..09, 11-11, 11-15, 11-21, 11-25, 11-30, 12-08..12, 12-14..15, 12-18, 12-21, 12-25..27, 12-29..2027-01-01, 01-05..13, 01-15, 01-17, 01-20..23, 05-23..26, 06-04, 06-06..07, 06-11, 06-15, 06-24, 06-29..07-06, 07-09, 07-14, 07-16, 07-22, 07-25..26, 08-04..11, 08-15..22, 08-24, 08-28..09-04, 09-08, 09-14..15, 09-21, 09-24, 09-29..30, 10-02..11, 10-15, 10-18, 10-21, 10-24, 10-28, 10-30, 11-01, 11-03..09, 11-11, 11-15, 11-21, 11-25, 11-30, 12-06, 12-08..11, 12-13..15, 12-18, 12-21, 12-25..27, 12-29..31')
K=ex('2026-11-01..11, 11-14..15, 11-20..21, 11-24..25, 11-29..30, 12-07..11, 12-13..15, 12-17..18, 12-20..21, 12-24..2027-01-17, 01-19..22, 04-03..06-07, 06-10..11, 06-14..15, 06-23..24, 06-28..07-06, 07-08..09, 07-13..16, 07-21..22, 07-24..26, 08-03..11, 08-14..24, 08-27..09-04, 09-07..08, 09-13..15, 09-20..21, 09-23..24, 09-28..10-11, 10-14..15, 10-17..18, 10-20..21, 10-23..24, 10-27..11-11, 11-14..15, 11-20..21, 11-24..25, 11-29..30, 12-05..15, 12-17..18, 12-20..21, 12-24..31')
d=datetime.date(2026,11,1); days=[]
while d<=datetime.date(2027,12,31): days.append(d.isoformat()); d+=datetime.timedelta(1)
for h in ('Tertia','Sexta','Nona','Prima'):
    ch={x for x in days if al('live',x,h) and not al('head',x,h)}; W=P if h=='Prima' else T
    print(h,len(ch),'rub09',len(W),'only mine',sorted(ch-W),'only rub09',sorted(W-ch))
c={x for x in days if al('live',x,'Completorium')}
print('Compl',len(c),len(K),'only mine',sorted(c-K),'only rub09',sorted(K-c))
