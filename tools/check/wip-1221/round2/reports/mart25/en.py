import json,re,sys
sys.path.insert(0,'/tmp/wt-mart/tools/office')
import unicodedata
def key(x):
    return re.sub(r'\s+',' ',re.sub(r'[^a-z ]',' ',''.join(c for c in unicodedata.normalize('NFD',x.lower().replace('æ','ae').replace('ǽ','ae').replace('œ','oe').replace('j','i')) if not unicodedata.combining(c)))).strip()
S='/tmp/claude-0/s/397270239298/scratchpad/'
E=json.load(open('/tmp/wt-live/tools/office/b24/en24.json'))['lines'] if __import__('os').path.exists('/tmp/wt-live/tools/office/b24/en24.json') else json.load(open('/tmp/wt-mart/tools/office/b24/en24.json'))['lines']
O=json.load(open(S+'orig.json')); N=json.load(open('/tmp/wt-mart/tools/office/mart25/mart1925.json'))
miss0=[(k,p) for k in O for p in O[k]['paras'] for q in re.split(r'(⟪.*?⟫)',p) if q.strip() and not q.strip().startswith('⟪') and 't|'+key(q.strip()) not in E]
print('without English before:',len(miss0)); 
for k,p in miss0[:12]: print('  ',k,p[:90])
import difflib
for k in N:
    old=set(O[k]['paras'])
    for p in N[k]['paras']:
        if p in old: continue
        for q in re.split(r'(⟪.*?⟫)',p):
            q=q.strip()
            if q and not q.startswith('⟪') and 't|'+key(q) not in E:
                m=max(O[k]['paras'],key=lambda o:difflib.SequenceMatcher(None,o,p,autojunk=False).ratio()); e=E.get('t|'+key(m))
                print('##',k,p); print('   was:',m if len(sys.argv)>1 else ''); print('   en:',(e or {}).get('en'))
