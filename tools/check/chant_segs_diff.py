import json,collections,sys
S='/tmp/claude-0/s/397270239298/scratchpad/'
def d(a,b):
    A,B=json.load(open(S+a)),json.load(open(S+b)); lost=collections.Counter(); gain=collections.Counter(); ex={}
    for k in A:
        for h in A[k]:
            x,y=collections.Counter(A[k][h]),collections.Counter(B[k].get(h,[]))
            for q,n in (x-y).items(): lost[(h,q[:70])]+=n; ex.setdefault((h,q[:70]),k)
            for q,n in (y-x).items(): gain[(h,q[:70])]+=n; ex.setdefault((h,q[:70]),k)
    print(a,'->',b,'lost',sum(lost.values()),'gained',sum(gain.values()))
    for n,c in (('LOST',lost),('GAIN',gain)):
        for q,m in c.most_common(int(sys.argv[1]) if len(sys.argv)>1 else 12): print('  ',n,m,q,ex[q])
if __name__=='__main__': d('s15_54.json','s20_54.json'); d('s15_09.json','s20_09.json')
