from lib import *
import sys
def sk(s):
    D=day(s); print('#####',s,'; '.join(D['t']))
    for h in D['h']:
        if h=='Defunctorum': continue
        out=[]; last=None; nextinc=False
        for r in D['h'][h]:
            for L in T(D,r[0]).split('\n'):
                F=re.match(r'⟦(\w+)⟧',L); 
                if F: continue
                if '<n>' in L or L.startswith('§') or not L.strip(): continue
                p=re.sub(r'<br>',' ',L); q=re.sub(r'<[^>]+>','',p).strip()
                if L.startswith('<h>'): out.append('\n   ['+q[:46]+']'); nextinc=True; continue
                if L.startswith('<r>Ant.'): 
                    k=q[:46]
                    if k!=last: out.append('A:'+k[5:46]); last=k
                    nextinc=False; continue
                if L.startswith('<r>Psalmus') or L.startswith('<r>Cantic') : out.append(q.replace('Psalmus','Ps')[:26]); nextinc=False; continue
                if L.startswith('<r>℟.') : out.append('R:'+q[3:28]); nextinc=False; continue
                if L.startswith('<r>℣.') : out.append('V:'+q[3:24]); nextinc=False; continue
                if L.startswith('<r>'): out.append('('+q[:44]+')'); nextinc=True; continue
                if q.startswith('Glória Patri') or q.startswith('Sicut erat') or q=='Orémus.' or 'Deus in adj' in q: continue
                if nextinc or len(q)>60: out.append('«'+q[:38]+'»'); nextinc=False
        t=' | '.join(out); 
        for z in ('R:Deo grátias. | ','R:Amen. | ','V:Dóminus vobíscum. | R:Et cum spíritu tuo. | ','V:Dómine exáudi oratión | R:Et clamor meus ad te vé | '): t=t.replace(z,'')
        print(' ==',h,t)
for s in sys.argv[1:]: sk(s)
