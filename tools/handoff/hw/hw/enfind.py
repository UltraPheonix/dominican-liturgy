import re,json,glob,sys; sys.path.insert(0,'/tmp/wt-push2/tools/hw39'); from sung import fold
W='/tmp/wt-push2/'
ids=['op-mand-%02d'%i for i in range(1,14)]+['op-abl-r%02d'%i for i in range(1,11)]+['op-abl-a%02d'%i for i in range(1,33)]
def text(i):
    b=open(W+'gabc/%s.gabc'%i,encoding='utf-8').read().partition('%%')[2]; b=re.sub(r"<sp>'?(ae|oe)</sp>",lambda m:{'ae':'ǽ' if "'" in m[0] else 'æ','oe':'œ'}[m[1]],b); b=re.sub(r'<v>.*?</v>','',b); b=re.sub(r'\([^)]*\)','',b); b=re.sub(r'<[^>]+>','',b); return re.sub(r'\s+',' ',b).strip()
LAT={i:text(i) for i in ids}
# the Office: rows of Latin and English
idx={}
for base in ('office','office1909'):
    C=json.load(open(W+'data/%s/common.json'%base)); C=C.get('b',C)
    for f in sorted(glob.glob(W+'data/%s/202*/*.json'%base)):
        D=json.load(open(f)); B=D.get('b') or {}
        for h,R in D['h'].items():
            for r in R:
                if len(r)<2: continue
                la=(B.get(r[0]) or C.get(r[0]) or '').split('\n'); en=(B.get(r[1]) or C.get(r[1]) or '').split('\n')
                if len(la)==len(en):
                    for a,e in zip(la,en):
                        a=re.sub(r'<[^>]+>','',a); k=fold(a)
                        if len(k)>25 and e.strip(): idx.setdefault(k,(a,re.sub(r'<[^>]+>','',e),f[-15:-5]+base))
print(len(idx))
out={}
for i,l in LAT.items():
    k=fold(re.sub(r'V/\.|R/\.','',l)); hit=[(x,v) for x,v in idx.items() if x[:30]==k[:30] or k[:34] in x]
    print('\n##',i,l)
    for x,v in hit[:3]: print('   ',v[2],'|',v[0][:260],'\n      =',v[1][:420])
