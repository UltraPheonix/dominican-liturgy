# every ℣. in a responsory (1954 or 1909) whose verse ends at a colon/comma or without a stop, or whose ℟. after it does not come from the responsory
import json,glob,re,sys,collections
R=sys.argv[1]; W=R+'/data/'+sys.argv[2]+'/'
C=json.load(open(W+'common.json')); seen=collections.OrderedDict()
st=lambda t:re.sub(r'<[^>]+>|⟦\w+⟧|⟨[^⟩]*⟩','',t)
for f in sorted(glob.glob(W+'202*/*.json')):
    D=json.load(open(f)); B=D.get('b') or {}; g=lambda i:B.get(i) or C.get(i) or ''
    for h,rs in D['h'].items():
        for i,r in enumerate(rs):
            t=g(r[0])
            if '<h>Responsorium' not in t: continue
            L=[x for x in t.split('\n') if re.match(r'^(⟦\w+⟧)?<r>[℣℟]',x)]
            for a,b in zip(L,L[1:]+['']):
                if '℣' in a[:12] and re.search(r'[:,;]\s*$|[a-zé]\s*$',st(a)): seen.setdefault((st(a),st(b)),[]).append(f[-15:-5]+' '+h[:4]+str(i))
for k,v in seen.items(): print(len(v),v[0],'|',k[0][-110:],'|',k[1][:120])
