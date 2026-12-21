import pickle,sys,re,collections,json
sys.path.insert(0,'.')
from load import *
P=pickle.load(open('pairs.pkl','rb'))
def strip(l):
    l=re.sub(r'^⟦\w*⟧','',l); l=re.sub(r'<[^>]+>|\u2060|⟨\w+⟩','',l); return l.strip()
res={}
for rite in ('1954','1909'):
    sh=load(rite)[2]; out=[]
    for k,v in P[rite].items():
        la=expand(v['la'],sh); en=expand(v['en'],sh)
        if len(la)!=len(en): continue
        for i,(a,b) in enumerate(zip(la,en)):
            if not re.match(r'^<r>(℟|Ant)',a): continue
            sa,sb=strip(a),strip(b)
            if ' * ' not in sa or ' * ' not in sb or len(sa)<60: continue
            fa=sa.index(' * ')/len(sa); fb=sb.index(' * ')/len(sb)
            # tail fraction
            ta=1-fa; tb=1-fb
            if abs(fa-fb)>0.3:
                out.append((k,i,round(fa,2),round(fb,2),sa[:100],sb[:100],[x[0] for x in v['at']]))
    res[rite]=out
    keys={o[0] for o in out}
    fut={o[0] for o in out if any(d>='2026-12-21' for d in o[6])}
    print(rite,len(out),'pairs',len(keys),'future-date pairs',len(fut))
pickle.dump(res,open('star.pkl','wb'))
for o in sorted(res['1954'],key=lambda o:-abs(o[2]-o[3]))[:25]: print(o[0],o[1],o[2],o[3],o[4][:70],'||',o[5][:70],o[6][:2])
