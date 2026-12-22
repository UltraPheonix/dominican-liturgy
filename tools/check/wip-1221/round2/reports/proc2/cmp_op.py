# notes of the sa_* files against the files the site has of the same pieces (letters of the notes only), and against the heads read from the page
import re,sqlite3,sys,difflib,os
sys.path.insert(0,'/tmp/wt-proc2/tools/proc')
R='/tmp/wt-proc2/'
def body(p): return open(p,encoding='utf8').read().split('%%')[-1]
def toks(g):
    out=[]
    for t,n in re.findall(r'([^()]*)\(([^)]*)\)',g):
        if re.fullmatch(r'\s*[cf]b?\d\s*',n): continue
        n=re.sub(r'\[[^\]]*\]','',n); n=re.sub(r'[a-m][xy#]','',n)
        for x in re.findall(r'[a-mA-M]',re.sub(r';\d',';',n)): out.append(x.lower())
    return out
def cut(g,*marks):
    for m in marks:
        i=g.find(m)
        if i>0: g=g[:i]
    return g
OP=dict(dominicus='4696',petrus='5373',joannes='5824',pius='6387',antoninus='5548',thomas='5310',vincentius='5968',hyacinthus='5363',raymundus='6531',ludovicus='5168',catharina='6587',rosa='4943',agnes='6678',ricci='6018',
 vosestis='6716',beati='6750',gloriosus='5106',hicest='4941',laverunt='6297',gaudent='5590',sancte='6075',confessor='7239',regnum='6544',ista='6853',fallax='Nc155c',congregati='J2-255-2',veni='18467')
c=sqlite3.connect('/tmp/r54/W2/tools/gregobase/gb.sqlite')
for k,o in OP.items():
    a=body(R+'tools/proc/gabc/sa_%s.gabc'%k)
    b=c.execute('select gabc from gregobase_chants where id=18467').fetchone()[0] if o=='18467' else body(R+'data/chant/op/%s.gabc'%o)
    if k in ('dominicus','petrus','joannes','pius','antoninus','thomas','vincentius','hyacinthus','raymundus','ludovicus','catharina','rosa','agnes','ricci'): a=a.split(' 2. ')[0]; b=re.split(r'2\.\s*\(',b)[0]
    b=cut(b,'<i>T. P.','<i>T.P.','Gló(','<i>Extra')
    x,y=toks(a),toks(b)
    d=[(op,''.join(x[max(0,i1-3):i1])+'['+''.join(x[i1:i2])+']',''.join(y[max(0,j1-3):j1])+'['+''.join(y[j1:j2])+']') for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,x,y,False).get_opcodes() if op!='equal']
    print(k,o,len(x),len(y),d if d else 'same')
