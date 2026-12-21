import json,re,glob,difflib,unicodedata
J=json.load(open('/tmp/p9/rub/rubricae_generales_1924.json'))
mine={}
for s in J['sections']:
    if s['num']: mine[s['num']]=' '.join(p['text'] for p in s['paras'])
tok=lambda s: re.findall(r"[A-Za-zÀ-ÿæœÆŒǽ\[\]…]+|\d+",s)
tot=0;dif=[]
for f in sorted(glob.glob('/tmp/wt-merge/tools/office/rubrics/text/1924-*.txt')):
    sec=f.split('1924-')[1][:-4]
    L=open(f).read().split('\n'); la=[]
    for i,l in enumerate(L):
        if re.match(r'^\[[^\]]*\|',l) and i+1<len(L): la.append(L[i+1])
    d=' '.join(la); m=mine.get(sec,'')
    a=tok(m); b=tok(d); tot+=len(b)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal': dif.append((sec,tag,' '.join(a[i1:i2])[:60],' '.join(b[j1:j2])[:60],' '.join(a[max(0,i1-3):i1])))
print('duet words',tot,'diffs',len(dif))
for x in dif: print(x)
