import json,re,sys
sys.path.insert(0,'/tmp/omr36'); import asm
T={'1':1074,'2':1075,'3':1076,'4a':1077,'4b':1078,'5':1079,'6a':1080,'6b':1081,'7':1083}
K=lambda s: asm.nfd(s)
P=json.load(open('/tmp/wt-push2/tools/chant/pieces/pieces_a1.json')); P=P if isinstance(P,list) else P['pieces']
P2=json.load(open('/tmp/wt-push2/tools/chant/pieces/pieces_a2b.json')); P2=P2 if isinstance(P2,list) else P2['pieces']
def syl(g):
    g=re.sub(r'<[^>]*>','',g); o=[];lt=''
    for t,n in re.findall(r'([^()]*)\(([^)]*)\)',g):
        if re.match(r'^[cf]b?\d$',n): continue
        m=re.sub('[^a-m]','',re.sub('[a-m]x','',n.lower())); k=K(t)
        if not k and not m: continue
        if k or not o: o.append([k,m])
        else: o[-1][1]+=m
    return o
def seq(g):
    """(letters so far, notes)"""
    n=0;o=[]
    for k,m in syl(g):
        o.append((n,k,m)); n+=len(k)
    return o
if __name__=='__main__':
    import difflib
    for n,i in T.items():
        a=syl(open(f'/tmp/wt-push2/data/chant/op/Venite-{n}.gabc').read()); g=P[i]['gabc'] if n!='6b' else P2[1005]['gabc']; b=syl(g)
        if b[0][0].startswith('en') or b[0][0]=='e': b[0][0]='u'+b[0][0]
        A=[ '%s:%s'%tuple(x) for x in a]; B=['%s:%s'%tuple(x) for x in b]
        sm=difflib.SequenceMatcher(None,A,B,autojunk=False); d=[(a_,A[i1:i2],B[j1:j2]) for a_,i1,i2,j1,j2 in sm.get_opcodes() if a_!='equal']
        print('==',n,len(A),len(B),'differences',len(d))
        for x in d: print('  ',' '.join(x[1]),' | ',' '.join(x[2]))
    print('######## notes only')
    for n,i in T.items():
        a=syl(open(f'/tmp/wt-push2/data/chant/op/Venite-{n}.gabc').read()); g=P[i]['gabc'] if n!='6b' else P2[1005]['gabc']; b=syl(g)
        sa=''.join(x[1] for x in a); sb=''.join(x[1] for x in b); at=[k for k,(q,m) in enumerate(a) for _ in m]
        sm=difflib.SequenceMatcher(None,sa,sb,autojunk=False); d=[(sa[i1:i2],sb[j1:j2],i1) for a_,i1,i2,j1,j2 in sm.get_opcodes() if a_!='equal']
        print('==',n,len(sa),len(sb)); 
        for x,y,i1 in d: q=at[min(i1,len(at)-1)]; print('   %s>%s @ %s'%(x or '-',y or '-',' '.join('%s:%s'%tuple(z) for z in a[max(0,q-2):q+3])))
