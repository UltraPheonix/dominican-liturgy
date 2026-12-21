import datetime
from tab import load,hour,secs
d=datetime.date(2026,11,1); prev=None
def last(L): 
    return [x for x in L if x.startswith('HYM')]
while d<=datetime.date(2027,12,31):
    r=load(str(d))
    rb=hour(r,'P').get('Responsorium breve',[])
    v=[x for x in rb if x.startswith('℣.') and 'Glória' not in x]
    al='A' if any('Allelúia' in x for x in rb) else '-'
    al+='A' if any('Allelúia' in x for x in hour(r,'T').get('Responsorium breve',[])) else '-'
    hy=[]
    for h in 'PTSNC':
        for k,b in hour(r,h).items():
            if k.startswith('Hymnus'):
                hy+= [x.split('//')[-1].strip()[:44] for x in b if x.startswith('HYM')]
    s=(v[0][3:40] if v else '-')
    print(d,d.strftime('%a'),al,'|',s,'|',' ; '.join(dict.fromkeys(hy)),'|',r['t'][:60]); d+=datetime.timedelta(1)
