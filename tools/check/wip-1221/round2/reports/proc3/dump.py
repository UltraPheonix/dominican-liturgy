import json,sys
b=sys.argv[1]
for n in map(int,sys.argv[2:]):
    if b=='1913': f='/home/claude/rites/vision/vision_1913_Processionarium_Cormier/p%04d.json'%(n+16)
    elif b=='1930': f='/home/claude/rites/vision/vision_1930_Processionarium/p%04d.json'%n
    else: f='/home/claude/rites/vision/vision_1869_Caeremoniale_juxta_ritum_OP_IA_Google_copy2/p%04d.json'%n
    d=json.load(open(f)); print('=====',b,n)
    for t in d: print(t['text'])
