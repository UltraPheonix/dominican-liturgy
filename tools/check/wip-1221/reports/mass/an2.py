import json,collections,datetime
def easter(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;h=(19*a+b-d-g+15)%30;i=c//4;k=c%4;l=(32+2*e+2*i-h-k)%7;m=(a+11*h+22*l)//451
    mo=(h+l-7*m+114)//31;da=(h+l-7*m+114)%31+1;return datetime.date(y,mo,da)
for cal in ('60','39'):
    R=json.load(open('m%s.json'%cal))['res']
    print('=========== cal',cal)
    grp=collections.defaultdict(list)
    for x in R:
        if not x.get('key'): continue
        d=datetime.date.fromisoformat(x['date']); E=easter(d.year); f=(d-E).days
        sun=d.weekday()==6
        p=x['parts']
        sig=(x['gloria'],x['credo'],x['pref'],x['dismiss'],x['color'],x['rank'] if False else '', p['gr']>0,p['al']>0,p['tr']>0,p['se']>0,sun)
        grp[x['key']].append((x['date'],sig,x))
        sept=-63<=f<0
        if sept and p['al'] and x['key'] not in('Quad6s',): print('AL in sept/lent',x['date'],x['key'])
        if 0<=f<=56 and p['gr'] and not p['al']: print('Pasch gradual no all',x['date'],x['key'])
        if 0<=f<=56 and p['tr']: print('Pasch tract',x['date'],x['key'])
        if sun and not x['credo'] and not x['requiem']: print('Sunday no credo',x['date'],x['key'],x['la'][:30])
        if sun and not x['gloria'] and not (sept or (d.month==12 and d.day<25) or (d.month==11 and d.day>=27)) : print('Sunday no gloria',x['date'],x['key'])
        if x['requiem'] and x['gloria']: print('requiem gloria',x['date'])
        if x['dismiss']=='ite' and not x['gloria'] and not x['requiem']: print('ite w/o gloria',x['date'],x['key'])
        if x['dismiss']=='ben' and x['gloria']: print('ben with gloria',x['date'],x['key'])
        if x['color']=='violet' and x['gloria'] and not x['key'].startswith(('Quad6s','Pasc6s')): print('violet+gloria',x['date'],x['key'])
        if x['color'] in('white','red','green') and not x['gloria'] and not x['requiem'] and not sept and not (d.month==12 and d.day<25 and d.day>0) and x['key'] not in ('Litaniis',): print('colored no gloria',x['date'],x['key'],x['color'],x['rank'])
        if x['color']=='' : print('no colour',x['date'],x['key'])
        if not x['pref'] and x['key']!='Quad6f': print('no preface',x['date'],x['key'])
    for k,v in grp.items():
        sigs=collections.Counter(s for _,s,_ in v)
        if len(sigs)>1 and len(v)>1:
            # print differing
            base=sigs.most_common(1)[0][0]
            for dt,s,x in v:
                if s!=base and s[:-1]!=base[:-1]:
                    print('VARY',k,dt,'diff:',[ (i,a,b) for i,(a,b) in enumerate(zip(s,base)) if a!=b], 'rank',x['rank'])
