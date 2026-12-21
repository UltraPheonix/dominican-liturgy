import sys; sys.path.insert(0,'/tmp/wt-f54/tools/office/b24')
import sancti24 as S
u=S.CM('VNM')['u']; print({k:len(v) for k,v in u.items()}); 
for k in ('head','v1','mat'): print(k,[b['t'][:60] for b in u.get(k,[])][:14])
C=S.CM('VNM')['C']
for k in ('v1_hymn','mat_hymn','v2_hymn','laud_hymn'): print(k,C.get(k) and (C[k].get('l'),C[k].get('pg'),C[k].get('note')))
