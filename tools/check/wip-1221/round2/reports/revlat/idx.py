"""index of the Latin of both Offices in /tmp/wt-push2/data: idx.pkl {office:{date:{hour:[(id,text)]}}}"""
import json,glob,pickle,sys
W=sys.argv[1] if len(sys.argv)>1 else '/tmp/wt-push2'
out={}
for r,b in (('1954','office'),('1909','office1909')):
    C=json.load(open('%s/data/%s/common.json'%(W,b))); o=out[r]={}; intern={}
    for f in sorted(glob.glob('%s/data/%s/20??/*.json'%(W,b))):
        d=json.load(open(f)); dt=f[-15:-11]+'-'+f[-10:-5]; B=d.get('b') or {}; P=d.get('p') or {}
        o[dt]={h:[(x[0],intern.setdefault(x[0],B.get(x[0]) or P.get(x[0]) or C.get(x[0]) or '')) for x in rows if x and x[0]] for h,rows in d['h'].items()}
pickle.dump(out,open('/tmp/qc/out/revlat/w/'+(sys.argv[2] if len(sys.argv)>2 else 'idx.pkl'),'wb'))
print({r:(len(v),min(v),max(v)) for r,v in out.items()})
