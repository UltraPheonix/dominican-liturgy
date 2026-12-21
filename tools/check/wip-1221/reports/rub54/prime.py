from mat import *
runs=[]
for d in dates():
    x=day(d)
    if x.src!='b24a': continue
    b=dict()
    for hd,ls in blocks(x,'Prima'): b.setdefault(hd,ls)
    rb=b.get('Responsorium breve',[])
    v=[re.sub('</?r>','',l) for f,l in rb if l.startswith('<r>℣')]
    r=[re.sub('</?r>','',l) for f,l in rb if l.startswith('<r>℟')]
    k=((v[0][3:40] if v else 'NONE'),'ALL' if r and 'llel' in r[0] else '-', b.get('Capitulum',[('','')])[0][1].replace('<r>','').replace('</r>','')[:14], 'SYMB' if 'Symbolum Athanasianum' in b else '', 'PRECES' if 'Preces' in b else '','L' if 'Lectio de Regula' in b else 'E' if ('Evangelium' in b or 'Lectio de Evangelio' in b) else 'Lx' if 'Lectio' in b else '?')
    if runs and runs[-1][0][:3]==k[:3] and runs[-1][2]+T1==d: runs[-1][2]=d
    else: runs.append([k,d,d])
if __name__=='__main__':
    for k,a,b in runs: print(str(a)[2:],str(b)[5:],day(a).title[:28],cls(a),k[:3])
