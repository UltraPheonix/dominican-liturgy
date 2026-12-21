import sys,json,re,pickle,difflib,collections
sys.dont_write_bytecode=True
sys.path.insert(0,'/tmp/wt-qc/tools/chant')
import match_offices as m
P=pickle.load(open('P.pkl','rb')); r=json.load(open('tie.json'))
def words(g):
    g=g.split('%%',1)[-1]; g=re.sub(r'%[^\n]*','',g); g=re.sub(r'<sp>(.*?)</sp>',lambda x:m.SP.get(x.group(1),''),g)
    g=re.sub(r'<i>([aeiouæœ]m?)</i>',r'\1',g); g=re.sub(r'\([^)]*\)','',g); g=re.sub(r'<[^>]*>|[{}\[\]]',' ',g)
    return g.split()
out=[]
for x in r['MISMATCH']:
    k=x['key']; 
    full=[kk for kk in P if kk.startswith(k)]
    kk=full[0] if full else k
    t=P[kk][2]; 
    i=x['id'].split('~')[0]
    gg=m.mended(i,open('/tmp/wt-qc/data/chant/op/'+i.split('!')[0]+'.gabc').read())
    if '~' in x['id']: gg=m.NAME.sub(x['id'].split('~')[1],gg)
    A=[m.K(w) for w in re.findall(r'\S+',t)]; B=words(gg)
    a=[m.Y(m.K(w)) for w in re.findall(r'\S+',t)]; b=[m.Y(m.K(w)) for w in B]
    s=difflib.SequenceMatcher(None,a,b,False)
    d=[(' '.join(re.findall(r'\S+',t)[i1:i2]),' '.join(B[j1:j2])) for tag,i1,i2,j1,j2 in s.get_opcodes() if tag!='equal']
    out.append((x['kind'],x['id'],x['first'][5:],d))
    print(x['kind'],x['id'],x['first'][-15:-5],d[:3])
json.dump(out,open('wd.json','w'),ensure_ascii=False)
