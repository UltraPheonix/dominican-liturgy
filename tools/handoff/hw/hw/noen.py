"""chants on the Holy Week page that have no English beside them"""
import json,re,sys; sys.path.insert(0,'/tmp/wt-push2/tools/hw39'); from sung import fold,sung,chunks
s=open('/tmp/wt-push2/data/holyweek_text.js',encoding='utf-8').read(); J=json.JSONDecoder().raw_decode(s[s.index('{'):])[0]; D='/tmp/wt-push2/gabc'
def w(B,where):
    T=[''.join(fold(x) for x in chunks(b['la'])) for b in B if b['t'] in 'TR']
    for i,b in enumerate(B):
        if b.get('blocks'): w(b['blocks'],where+'/'+b['la'][:26]); continue
        if b['t']!='G' or b.get('pp'): continue
        S=sung(D,b['id'])
        if not any(len(t)>4 and (t[:14] in S or S[:14] in t) for t in T): print(where,b['id'],(b.get('n') or '')[:60],'|',S[:50])
for r in J:
    for d in J[r]:
        for sec in J[r][d]: w(sec['blocks'],r+' '+d+' '+sec['la'][:14])
