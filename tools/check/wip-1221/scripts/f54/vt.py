import json,sys
W=1750
for n in map(int,sys.argv[1:]):
    d=json.load(open('/tmp/m25/vision_martyrologium_1925/p%04d.json'%n)); xs=[x['box'] for x in d]; mid=max(b[2] for b in xs)/2 if xs else 0
    mid=(min(b[0] for b in xs)+max(b[0]+b[2] for b in xs))/2
    for side in (0,1):
        L=sorted([x for x in d if (x['box'][0]+ x['box'][2]/2>mid)==bool(side)],key=lambda x:x['box'][1])
        print('=====',n,'LR'[side]); print('\n'.join(x['text'] for x in L))
