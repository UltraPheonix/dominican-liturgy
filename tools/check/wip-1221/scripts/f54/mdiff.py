import json,sys
a=json.load(open(sys.argv[1])); b=json.load(open(sys.argv[2])); n=0
for k in sorted(set(a)|set(b)):
    if a.get(k)!=b.get(k):
        n+=1
        A,B=a[k]['paras'],b[k]['paras']
        for x in A:
            if x not in B: print(k,'-',x[:230])
        for x in B:
            if x not in A: print(k,'+',x[:230])
print(n,'days differ')
