#!/usr/bin/env python3
# compact reading view: c.py DATE HOURS [full] [live]
import sys,re,s,json,os
SEEN=json.load(open('seen.json')) if os.path.exists('seen.json') else {}
DV='{s}℣. Dóminus vobíscum.|{s}℟. Et cum spíritu tuo.|{l}℣. Dómine exáudi oratiónem meam.|{l}℟. Et clamor meus ad te véniat.'
INC='℣. Deus in adjutórium meum inténde.|℟. Dómine ad adjuvándum me festína.|{a}Qui privatim recitat, ad Glória Patri et ad nomina Jesu, Maríæ et Domínici caput inclinat. ⟨748⟩|GP.sicut'
a=sys.argv[1:]; D=s.load('live' if 'live' in a else 'new',a[0]); full='full' in a
TE='Te Deum laud'
print('TITLE',D.get('t'))
def comp(h):
    R=s.rows(D,h); out=[]; last=''
    for i,(la,en) in enumerate(R):
        L=la.split('\n'); o=[]
        for x in L:
            fl=''
            m=re.match(r'⟦(\w+)⟧',x)
            if m: fl=m.group(1)
            y=re.sub(r'^⟦\w+⟧','',x)
            if fl in('c','cf','f') and y.startswith('<n>'):
                if not full and 'Lectio' not in y and 'ut supra' not in y: continue
            if y.startswith('Glória Patri, et Fílio, * et Sp'): o.append('GP*'); continue
            if y.startswith('Sicut erat in princípio, et nunc, et semper, *'): continue
            if y.startswith('Glória Patri, et Fílio, et Spirítui Sancto. Sicut'): o.append('GP.sicut'); continue
            if 'Jube domne' in y or 'Jube Dómine' in y or y=='<r>℟.</r> Deo grátias.' and h=='Matutinum': continue
            if y=='Tu autem, Dómine, miserére nostri.': o.append('TuAutem'); continue
            y=re.sub(r'<h>(.*?)</h>',r'## \1',y); y=re.sub(r'</?[rn]>','',y).replace('<br>','/')
            if y.startswith('Ant. ') and y==last: o.append('Ant.='); continue
            if y.startswith('Ant. '): last=y
            if len(y)>700 and not full: y=y[:330]+' [...%d...] '%len(y)+y[-120:]
            o.append((('{%s}'%fl) if fl else '')+y)
        t='|'.join(o)
        if 'Te Deum laudámus' in t and not full: t='TE DEUM(%d lines)'%len(L)
        key=t
        t=t.replace(DV,'DV').replace(INC,'INC')
        if len(t)>90:
            if key in SEEN and 'noseen' not in a: t='=SEEN %s: %s'%(SEEN[key],t[:70].replace('|',' '))
            else: SEEN.setdefault(key,'%s %s[%d]'%(a[0][5:],h[:4],i))
        out.append('[%d] %s'%(i,t))
    return '\n'.join(out)
for h in a[1].split(','):
    print('######',h); print(comp(h))

json.dump(SEEN,open('seen.json','w'),ensure_ascii=False)
