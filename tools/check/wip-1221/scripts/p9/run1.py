import json,sys; sys.path.insert(0,'/tmp/p9'); from cmp import *
D=json.load(open('/tmp/p9/parsed.json'))
for day,X in D.items():
    print('=====',day)
    for kind,items in (('ant',list(enumerate(X['ants'],1))),('les',list(X['lessons'].items())),('resp',list(X['resp'].items()))):
        for i,t in items:
            if not t: print(' ',kind,i,'EMPTY'); continue
            r=find(t); print(' ',kind,i,len(t),round(r[0],2),(r[1] or '')[:40],r[3])
