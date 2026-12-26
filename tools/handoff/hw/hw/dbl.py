"""lines whose Latin stands in full beside a chant: is it sung there?"""
import json,re,sys; sys.path.insert(0,'/tmp/wt-push2/tools/hw39'); from sung import fold,sung,chunks
s=open('/tmp/wt-push2/data/holyweek_text.js',encoding='utf-8').read(); J=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]; D='/tmp/wt-push2/gabc'
import difflib
def w(B,where):
    for i,b in enumerate(B):
        if b.get('blocks'): w(b['blocks'],where+'/'+b['la'][:20])
        if b['t']!='T' or b.get('s') or b.get('pp'): continue
        near=[B[k] for k in range(max(0,i-4),min(len(B),i+5)) if B[k]['t']=='G']
        c=''.join(fold(x) for x in chunks(b['la']))
        if len(c)<8: continue
        best=None
        for g in near:
            S=sung(D,g['id']); k=S.find(c[:14])
            m=sum(x.size for x in difflib.SequenceMatcher(None,c,S,autojunk=False).get_matching_blocks() if x.size>4)/len(c)
            if best is None or m>best[0]: best=(m,g['id'])
        if best and best[0]>.6: print(where,'%.2f'%best[0],best[1],'|',b['la'][:110],'...',b['la'][-50:])
for r in J:
    for d in J[r]:
        for sec in J[r][d]: w(sec['blocks'],r+' '+d+' '+sec['la'][:14])
