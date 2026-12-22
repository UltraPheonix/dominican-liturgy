from lib import *
import sys
def cl(L): return re.sub(r'<[^>]+>','',re.sub(r'<br>',' ',L)).strip()
def sk(s):
    D=day(s); print('#####',s,'; '.join(D['t']))
    for h in D['h']:
        if h=='Defunctorum': continue
        out=[]; sec=''; got=0; lastA=''
        for r in D['h'][h]:
            for L in T(D,r[0]).split('\n'):
                if re.match(r'⟦\w+⟧',L) or '<n>' in L or L.startswith('§') or not L.strip(): continue
                q=cl(L)
                if L.startswith('<h>'):
                    sec=q; got=0
                    if re.search('Memoria|Preces|Symbol|Te Deum|Comm',q) and 'Defunct' not in q: out.append('\n   ['+q[:60]+']')
                    continue
                if sec in('Incipit','Conclusio','Martyrologium','Ad Pretiosa','Commemoratio Defunctorum','Confiteor','Preces','Te Deum','Salve Regina','Canticum: Magnificat','Canticum: Benedictus') and not (sec.startswith('Canticum:') and L.startswith('<r>Ant')): continue
                n=26
                if sec=='Hymnus' and not L.startswith('<r>'):
                    if got==0: out.append('Hy:'+q[:22])
                    got+=1; continue
                if L.startswith('<r>Ant.'):
                    k=q[5:5+n]
                    if k!=lastA and not (sec=='Invitatorium' and got): out.append('A:'+k)
                    lastA=k; got+=1; continue
                if sec=='Invitatorium': continue
                if re.match('<r>(Psalmus|Cantic)',L): out.append(q.replace('Psalmus ','P')[:14]); continue
                if L.startswith('<r>℟.'):
                    if got==0 and 'Amen' not in q: out.append('R:'+q[3:22])
                    got+=1; continue
                if L.startswith('<r>℣.'):
                    if sec not in('Responsorium',) and not sec.startswith('Resp') and 'indúcas' not in q and 'Dóminus vob' not in q and 'exáudi or' not in q: out.append('V:'+q[3:22]); got=1
                    continue
                if L.startswith('<r>'):
                    if 'Benedictio' in q: continue
                    out.append('('+q[:34]+')'); got=0; continue
                if q.startswith('Glória Patri') or q.startswith('Sicut erat') or q=='Orémus.': continue
                if got==0: out.append('«'+q[:24]+'»'); got=1
        print('=',h[:5],' '.join(out))
for s in sys.argv[1:]: sk(s)
