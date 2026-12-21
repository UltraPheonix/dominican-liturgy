import sys,re
sys.path.insert(0,'/tmp/qc/out/part09a')
from load import *
# key facts: one line per row, no choir notes, trimmed
SKIP=('Conclusio','Salve Regina','Ante Matutinum','Incipit','Te Deum','Martyrologium','Ad Pretiosa','Commemoratio defunctorum')
def key(d,hs,w=95,notes=True):
    D=load(d);print('=====',d,datetime.date.fromisoformat(d).strftime('%a'),title(D))
    for h in hs:
        print('##',h)
        for i,r in enumerate(D['h'].get(h,[])):
            L=lines(txt(D,r[0]));hd=head(L) or ''
            if hd in SKIP: print(' [%d] (%s)'%(i,hd)) if hd in('Te Deum',) else None; continue
            out=[]
            for f,l in L:
                if 'c' in f or 'a' in f or f in('s','l','n'): continue
                if l.startswith('§') : continue
                if re.match(r'^(Glória Patri|Sicut erat|Orémus\.|Deo grátias|Tu autem, Dómine)',l): continue
                if re.match(r'^<r>℟\.</r> (Amen|Deo grátias)',l): continue
                l=re.sub(r'<r>(.*?)</r>',r'\1',l);l=re.sub(r'<h>(.*?)</h>',r'#\1#',l);l=re.sub(r'<br>','/',l)
                if '<n>' in l:
                    if not notes: continue
                    l=re.sub(r'<n>(.*?)</n>',r'(\1)',l)
                if l.strip(): out.append(('{%s}'%f if f else '')+l[:w])
            if hd=='Hymnus' or hd.startswith('Hymnus'):
                st=' '.join(l for f,l in L if 'c' not in f).split('  ')
                body=[l for f,l in L if l.strip() and not f and '<' not in l[:3]]
                out=['#Hymnus# '+(body[0][:60] if body else ''),'…ULT: '+(re.sub('<br>','/',body[-2])[:110] if len(body)>1 else '')]
            print(' [%d] '%i+' | '.join(out))
if __name__=='__main__':
    hs=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else H
    for d in sys.argv[1].split(','): key(d,hs,int(sys.argv[3]) if len(sys.argv)>3 else 95)
