import json,collections,datetime
for cal in ('60','39'):
    R=json.load(open('m%s.json'%cal))['res']
    print('=========== cal',cal)
    grp=collections.defaultdict(list)
    for x in R:
        if not x.get('key'): continue
        d=datetime.date.fromisoformat(x['date']); p=x['parts']
        sig=(x['gloria'],x['credo'],x['pref'],x['dismiss'],x['color'],p['gr']>0,p['al']>0,p['tr']>0,p['se']>0)
        grp[(x['key'],d.weekday()==6,x['rank'])].append((x['date'],sig))
    for k,v in sorted(grp.items()):
        c=collections.Counter(s for _,s in v)
        if len(c)>1:
            base=c.most_common(1)[0][0]
            for dt,s in v:
                if s!=base: print(k,dt,[(i,a,b) for i,(a,b) in enumerate(zip(s,base)) if a!=b])
