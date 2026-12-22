import json,re,glob,sys
W='/tmp/wt-qc'
for rite,base in (('1954','office'),('1909','office1909')):
    b0=W+'/data/'+base
    C=json.load(open(b0+'/common.json')) if rite=='1909' else {}
    out=open('d%s.tsv'%rite,'w',encoding='utf-8')
    T=open('t%s.tsv'%rite,'w',encoding='utf-8')
    for f in sorted(glob.glob(b0+'/20??/*.json')):
        date=f[-15:-5].replace('/','-'); D=json.load(open(f)); B=D.get('b') or {}; P=D.get('p') or {}
        T.write('%s\t%s\t%s\n'%(date,' / '.join(D.get('t') or []),D.get('src')))
        for h,rows in D['h'].items():
            for i,r in enumerate(rows):
                t=B.get(r[0]) or P.get(r[0]) or C.get(r[0]) or '?'+r[0]
                e=(B.get(r[1]) or P.get(r[1]) or C.get(r[1]) or '') if len(r)>1 and r[1] else ''
                E=e.split('\n')
                for j,l in enumerate(t.split('\n')):
                    m=re.match(r'⟦(\w*)⟧',l); fl=m.group(1) if m else ''; x=l[m.end():] if m else l
                    en=E[j] if j<len(E) and '⟨' in l else ''
                    out.write('%s\t%s\t%d\t%d\t%s\t%s\t%s\n'%(date,h,i,j,fl,x.replace('\t',' '),re.sub(r'^⟦\w*⟧','',en).replace('\t',' ')))
    out.close()
