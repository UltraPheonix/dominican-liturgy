import json,sys
ed=sys.argv[1]
B={'13':'vision_1913_Processionarium_Cormier','30':'vision_1930_Processionarium'}[ed]
for a in sys.argv[2:]:
    p=int(a)
    f=p+16 if ed=='13' else ((p if p%2==0 else p-1)+26)//2
    d=json.load(open(f'/home/claude/rites/vision/{B}/p{f:04d}.json'))
    if ed=='30':
        W=max(x['box'][0]+x['box'][2] for x in d); mid=W/2+20
        d=[x for x in d if (x['box'][0]<mid-40)==(p%2==0)]
    d.sort(key=lambda x:x['box'][1]); print(f'--- {ed} p.{p}')
    for x in d: print(x['text'])
