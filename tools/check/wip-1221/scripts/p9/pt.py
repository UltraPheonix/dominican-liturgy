import json,sys
B=json.load(open('/tmp/p9/rub/blocks.json'))
for i,b in enumerate(B):
    if b['pg']==int(sys.argv[1]) or b.get('pg2')==int(sys.argv[1]): print(i, b['t'])
