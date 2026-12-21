import json,re,sys,datetime
rite=sys.argv[1]; a=datetime.date.fromisoformat(sys.argv[2]); b=datetime.date.fromisoformat(sys.argv[3])
base='data/office' if rite=='1954' else 'data/office1909'
C=json.load(open(base+'/common.json'))
d=a
while d<=b:
    try: D=json.load(open('%s/%d/%s.json'%(base,d.year,d.strftime('%m-%d'))))
    except Exception: d+=datetime.timedelta(1); continue
    B=D['b']; T=lambda r:(B.get(r[0]) or D.get('p',{}).get(r[0]) or C.get(r[0]) or '')
    def heads(h): return [re.sub(r'<[^>]+>','',m) for r in D['h'].get(h,[]) for m in re.findall(r'<h>([^<]*(?:Memoria|Commemoratio|Preces|Te Deum|Suffragium)[^<]*)</h>',T(r))]
    mat=' '.join(T(r) for r in D['h'].get('Matutinum',[]))
    td='TeDeum' if 'Te Deum laudámus' in mat else '-'
    nles=len(re.findall(r'<h>Lectio ',mat))
    prep=sum(T(r).count('præparatione') for h in D['h'] for r in D['h'][h])
    print(d, D['t'][0][:60], '| L%d'%nles, td, '| V:', heads('Vespera'), '| L:', heads('Laudes'), '| P:', [x for x in heads('Prima')], ('PREP %d'%prep if prep else ''))
    d+=datetime.timedelta(1)
