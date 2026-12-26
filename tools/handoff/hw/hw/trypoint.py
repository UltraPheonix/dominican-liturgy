import sys,re,json; sys.path.insert(0,'/tmp/wt-push2/tools/passion')
import en_point as P
s=open('/tmp/wt-push2/data/passion_en.js',encoding='utf-8').read(); D=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]
def load(k): return [('R',b['en']) if b['t']=='R' else ('G',open('/tmp/wt-push2/gabc/%s.gabc'%b['id'],encoding='utf-8').read().split('%%\n')[1].strip()) for b in D[k]['blocks']]
import collections
for k in sys.argv[1:]:
    log=[]; P.like_matthew(load(k),log); print('==',k,collections.Counter((a,b,c) for a,b,c,*_ in log).most_common(40))
    json.dump(log,open('/tmp/qc/hw/log_%s.json'%k,'w'))
