# endings of the English settings by voice, to see what does not follow the Dominican tones
import sys,re,glob,collections
W='/tmp/wt-push2/gabc/'
for k in ('mt','lc','jo'):
    T=collections.defaultdict(lambda: collections.defaultdict(list))
    for f in sorted(glob.glob(W+'op-passio-en-%s-*.gabc'%k),key=lambda g:int(g.split('-')[-1][:-5])):
        b=open(f,encoding='utf-8').read().split('%%',1)[1]; clef=None;v='?';cur=[]
        for m in re.finditer(r'([^()]*)\(([^)]*)\)',b):
            t,n=m[1],m[2]; mk=re.search(r'<sc>([a-z])\.</sc>|(✠)',t)
            if re.fullmatch(r'[cf]b?[1-4]',n): clef=n; continue
            if mk: v=mk[1] or 'X'
            if re.fullmatch(r'[,;:]+\d?',n):
                if cur:
                    ten={('c','c3'):'h',('X','c3'):'e',('s','c3'):'k',('s','c2'):'i',('?','c4'):'h'}.get((v,clef),'h')
                    L=[re.sub('[a-m]x','',x[1]).replace('v','') for x in cur]; off=[j for j in range(max(1 if len(L)>5 else 0,len(L)-8),len(L)) if L[j]!=ten]
                    T[(v,clef,n[0]*len(n) if n else '')][' '.join(L[off[0]:]) if off else '(tenor)'].append((f[-10:-5],''.join(x[0] for x in cur)[-44:]))
                cur=[]
            elif n: cur.append((re.sub(r'<[^>]*>','',t),n))
    print('#####',k)
    for c in sorted(T):
        print(' ==',c,sum(len(x) for x in T[c].values()))
        for p,L in sorted(T[c].items(),key=lambda x:-len(x[1])): print('    %3d %-40s %s|%s'%(len(L),p,L[0][0],L[0][1]))
