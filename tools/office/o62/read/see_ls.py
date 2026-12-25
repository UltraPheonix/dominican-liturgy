import json,sys,re
# ls.py DATE N [en]: lesson N of the draft in full; ls.py -s 'words' : search the checked Offices for a line holding these words (Latin | English)
B='/tmp/w62/draft/'
if sys.argv[1]!='-s':
    C=json.load(open(B+'common.json')); d=sys.argv[1]; D=json.load(open(B+d[:4]+'/'+d[5:]+'.json')); g=lambda k:D['b'].get(k) or C.get(k) or ''
    for r in D['h']['Matutinum']:
        a=g(r[0]).split('\n'); e=g(r[1]).split('\n')
        if a[0]=='<h>Lectio %s</h>'%['i','ii','iii','iv','v','vi','vii','viii','ix'][int(sys.argv[2])-1]:
            for x,y in zip(a[4:],e[4:]): 
                if x=='<h>Te Deum</h>': break
                if x.strip(): print('L',re.sub('<[^>]*>','',x)); print('E',re.sub('<[^>]*>','',y))
else:
    import glob,unicodedata
    f=lambda t:re.sub('[^a-z ]','',''.join(c for c in unicodedata.normalize('NFD',t.lower().replace('æ','ae').replace('œ','oe').replace('j','i')) if not unicodedata.combining(c)))
    W='/tmp/wt-push2/data/'; seen=set(); Q=[f(q.replace('ǽ','æ')) for q in sys.argv[2:]]
    for o in ('office','office1909'):
        C=json.load(open(W+o+'/common.json')); C=C.get('b',C)
        for p in sorted(glob.glob(W+o+'/2027/*.json')):
            D=json.load(open(p)); B_=D.get('b') or {}
            for h,R in D['h'].items():
                for r in R:
                    if len(r)<2: continue
                    A=(B_.get(r[0]) or C.get(r[0]) or '').split('\n'); E=(B_.get(r[1]) or C.get(r[1]) or '').split('\n')
                    if len(A)!=len(E): continue
                    for x,y in zip(A,E):
                        fx=f(x.replace('ǽ','æ'))
                        for q in Q:
                            if q in fx and (q,y) not in seen: seen.add((q,y)); print('%s %s %s\n  L %s\n  E %s'%(o[6:] or '54',p[-10:-5],h,re.sub('<[^>]*>','',x)[:900],re.sub('<[^>]*>','',y)[:1100]))
