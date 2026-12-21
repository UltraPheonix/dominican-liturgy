import al,collections,json,re,os,pickle
Kr=collections.Counter(); Kv=collections.Counter(); Knr=collections.Counter(); Knv=collections.Counter()
for p in range(1,2193):
    for kind,K,KN in (('r',Kr,Knr),('v',Kv,Knv)):
        W,N=al.page(kind,p)
        for w,n in zip(W,N): K[al.lo(w)]+=1; KN[n]+=1
    al._cache.clear()
pickle.dump((Kr,Kv,Knr,Knv),open('corpus.pkl','wb'))
print(len(Kr),len(Kv),sum(Kr.values()),sum(Kv.values()))
