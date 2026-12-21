import re,glob,os,sys
SK=('Jube','Dómine lábia','Et os meum','Deus in adjutórium','Dómine ad adjuvándum','Et ne nos indúcas','Sed líbera nos','Glória Patri, et Fílio, *','Sicut erat in','Dóminus vobíscum','Et cum spíritu','Dómine exáudi oratiónem meam','Et clamor meus ad te','Orémus','Deo grátias','Amen.')
def dig(date,w=70):
    s=open('d/%s.txt'%date).read(); out=[s.split('\n')[0]]
    for p in s.split('######')[1:]:
        h,_,b=p.partition('\n'); H=h[0]; H={'Matutinum':'M','Laudes':'L','Prima':'P','Tertia':'T','Sexta':'S','Nona':'N','Vespera':'V','Completorium':'C'}[h]
        head=''; hym=[]; seen=set()
        def flush():
            nonlocal hym
            if hym:
                st=[]; 
                for l in hym:
                    if l.startswith(' ') and st: st[-1].append(l.strip())
                    else: st.append([l.strip()])
                out.append('%s HYM [%d] %s // %s'%(H,len(st),' / '.join(x[0] for x in st[:1]),' // '.join(x[0]+' '+x[1] if len(x)>1 else x[0] for x in st[-3:]))); hym=[]
        concl=False; prevant=None
        for l in b.split('\n'):
            if l=='=' or not l: continue
            m=re.match(r'⟦([a-z]*)⟧',l); f=m.group(1) if m else ''; l=l[m.end():] if m else l
            if 'c' in f or 'f' in f or 'n' in f or '⟨' in l or 's' in f or 'l' in f: continue
            hh=re.findall(r'<h>(.*?)</h>',l)
            if hh:
                flush(); head=hh[-1]; out.append('%s ## %s'%(H,head)); rest=re.sub(r'<h>.*?</h>','',l)
                if not rest.strip(): continue
                l=rest
            t=re.sub(r'<[^>]*>','',l)
            if head.startswith('Hymnus') and not re.match(r'<[rn]>',l):
                if t.strip()=='Amen.': continue
                hym.append(t); continue
            else: flush()
            if head.startswith('Canticum Te Deum') : continue
            if l.startswith('<n>'): out.append('%s {%s}'%(H,t[:300])); continue
            t1=re.sub(r'^(℣\.|℟\.)\s*','',t)
            if any(t1.startswith(k) for k in SK) and not t.startswith('Ant'): continue
            if t.startswith('Ant.'):
                if t==prevant: prevant=None; continue
                prevant=t
            if t.startswith('§'): continue
            out.append('%s %s'%(H,t[:w]))
        flush()
    return out
if __name__=='__main__':
    for f in sorted(glob.glob('d/*.txt')):
        d=os.path.basename(f)[:-4]; open('g/%s.txt'%d,'w').write('\n'.join(dig(d))+'\n')
