import sys,re
W=int(sys.argv[3]) if len(sys.argv)>3 else 90
hs=sys.argv[2].split(',') if len(sys.argv)>2 else None
A={'M':'Matutinum','L':'Laudes','P':'Prima','T':'Tertia','S':'Sexta','N':'Nona','V':'Vespera','C':'Completorium'}
hs=[A.get(h,h) for h in hs] if hs else list(A.values())
s=open('/tmp/qc/out/part54c/d/%s.txt'%sys.argv[1]).read()
print(s.split('\n')[0])
for p in s.split('######')[1:]:
    h,_,b=p.partition('\n')
    if h not in hs: continue
    print('######',h)
    for l in b.split('\n'):
        if l=='=' or not l: continue
        m=re.match(r'⟦([a-z]*)⟧',l); f=m.group(1) if m else ''; l=l[m.end():] if m else l
        if l.startswith('<n>') and ('⟨' in l or 'f' in f): continue
        if '⟨' in l and 'c' in f: continue
        l=re.sub(r'<h>(.*?)</h>',r'## \1',l); l=re.sub(r'<n>(.*?)</n>',r'{\1}',l); l=re.sub(r'<[^>]*>','',l)
        w=max(W,400) if l.startswith('{') else W
        print((f+':' if f else '')+l[:w])
