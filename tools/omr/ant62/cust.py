# the custos at the end of each row against the first note of the next
import json,glob,collections,sys
R=[]
for f in sorted(glob.glob(sys.argv[2]+'/r*.json')): R+=json.load(open(f))
C=collections.Counter(); bad=[]
for a,b in zip(R,R[1:]):
    if a['at'][0]!=b['at'][0] or b['at'][1]-a['at'][1]>1: continue
    if not a['custos']: 
        C['no custos, ends with ::' if a['bars'] and a['x1']-a['bars'][-1][0]<60 and a['bars'][-1][1]>2.5 else 'no custos']+=1; 
        if not(a['bars'] and a['x1']-a['bars'][-1][0]<60 and a['bars'][-1][1]>2.5): bad.append(('nocust',a['at']))
        continue
    if not b['H']: C['next row empty']+=1; bad.append(('empty',b['at'])); continue
    ca,cb=a['clef'],b['clef']
    if not ca or not cb: C['no clef']+=1; bad.append(('clef',a['at'] if not ca else b['at'])); continue
    sh=round((cb[1]-ca[1]))*2 if ca[0]==cb[0] else None
    if sh is None: C['clef kind differs']+=1; bad.append(('kind',a['at'],b['at'])); continue
    d=b['H'][0]['r']-sh-a['custos'][0]; C['agree' if d==0 else 'differ']+=1
    if d: bad.append(('differ %d'%d,a['at'],b['at']))
print(len(R),C); 
for x in bad[:int(sys.argv[1]) if len(sys.argv)>1 else 30]: print(*x)
