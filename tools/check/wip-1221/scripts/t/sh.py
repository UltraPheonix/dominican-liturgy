import json,sys,re,glob
rite,date,hs=sys.argv[1:4]; w=int(sys.argv[4]) if len(sys.argv)>4 else 150
import os; os.chdir('/tmp/wt-push2'); f=[x for x in glob.glob('data/%s/%s/*.json'%('office1909' if rite=='1909' else 'office',date[:4])) if x[-15:-5].replace('/','-')==date or x.endswith(date+'.json')][0]
d=json.load(open(f)); C=json.load(open('data/office1909/common.json')); B=d.get('b') or {}
for h in hs.split(','):
    print('###',h)
    for r in d['h'][h]: print('--'); print('\n'.join(x[:w] for x in B.get(r[0],C.get(r[0],'')).split('\n')))
