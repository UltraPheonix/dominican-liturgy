"""gp.py RANGE WORDS…: a phrase in the pages (prior or a+altera), read C, columns kept; the text around it"""
import sys,json,re,os; sys.path.insert(0,'/tmp/wt-push2/tools/office/o62/read'); from rd import fold
a,b=(sys.argv[1].lstrip('a').split('-')+[None])[:2]; v='altera' if sys.argv[1][0]=='a' else 'prior'; b=b or a; q=fold(' '.join(sys.argv[2:])).lower()
for p in range(int(a),int(b)+1):
    for s in (0,1):
        f='/tmp/w62/c/%s_%03d_%d.json'%(v,p,s)
        if not os.path.exists(f): continue
        t=' '.join(w[0] for g in json.load(open(f)) for w in g if isinstance(w,list)); t=t.replace('- ',''); k=fold(t).lower(); i=k.find(q)
        while i>=0: print(v[0],p,s,'…',t[max(0,i-200):i+320]); print(); i=k.find(q,i+400)
