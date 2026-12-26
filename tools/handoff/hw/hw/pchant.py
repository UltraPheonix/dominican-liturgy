"""every phrase of the sung Passions, its ending by class of ending: which shapes occur, how often, and an example (made without the generator's code)"""
import re,sys,glob,collections,unicodedata
sys.path.insert(0,'/tmp/qc/hw'); from plat import W,D,find
def syl(i):
    b=open(W+'gabc/%s.gabc'%i,encoding='utf-8').read().split('%%',1)[1]
    b=re.sub(r"<sp>'(ae|oe)</sp>",lambda m:{'ae':'ǽ','oe':'œ́'}[m[1]],b); b=re.sub(r'<sp>(ae|oe)</sp>',lambda m:{'ae':'æ','oe':'œ'}[m[1]],b)
    b=re.sub(r'<sc>([^<]*)</sc>',lambda m:'⟦%s⟧'%m[1].strip('.').upper(),b).replace('✠','⟦X⟧')
    out=[]; start=True
    for m in re.finditer(r'([^()]*)\(([^)]*)\)',b):
        t,n=m[1],m[2]; mk=re.search(r'⟦(.)⟧',t); t2=re.sub(r'⟦.⟧','',t)
        if mk: out.append(('V',mk[1]))
        if re.fullmatch(r'c[b]?[1-4]|f[1-4]',n): out.append(('K',n)); continue
        if re.fullmatch(r'[,;:]+\d?',n): out.append(('B',n)); 
        elif n=='' : pass
        else: out.append(('S',re.sub(r'<[^>]*>','',t2),n))
    return out
if __name__=='__main__':
    tab=collections.defaultdict(lambda: collections.defaultdict(list))
    for c,(k,bk) in D.items():
        S=[]
        for b in find(k):
            if b['t']=='G' and not b['id'].endswith('-00'): S+= [x+(b['id'],) for x in syl(b['id'])]
        # phrases
        v=None;cl=None;cur=[]
        P=[]
        for x in S:
            if x[0]=='V':
                if cur: P.append((v,cl,cur,'(turn)'));cur=[]
                v=x[1]
            elif x[0]=='K': cl=x[1]
            elif x[0]=='B':
                if cur: P.append((v,cl,cur,x[1])); cur=[]
            else: cur.append(x)
        for i,(v,cl,cur,bar) in enumerate(P):
            nv=P[i+1][0] if i+1<len(P) else 'END'; txt=''.join(x[1] for x in cur).strip(); ten={'C':'h','X':'e','S':'i'}[v]
            if cl in('cb2','c2') and v=='X': ten='g'
            # words -> accents: last accented syllable
            sy=[]
            for x in cur:
                t=x[1]; new=t.startswith(' ') or not sy
                sy.append([t.strip(),re.sub('[a-m]x','',x[2]),new,x[2]])
            wd=[];
            for s in sy:
                if s[2]: wd.append([s])
                else: wd[-1].append(s)
            for w in wd:
                ac=[j for j,s in enumerate(w) if re.search('[áéíóúýǽ]|\u0301',unicodedata.normalize('NFC',s[0]))]
                for j,s in enumerate(w): s.append(1 if (ac and j==ac[-1]) or (not ac and len(w)==2 and j==0) else (2 if len(w)==1 else 0))
            # tail: from the last run of tenor
            last=[(('´' if s[4]==1 else '°' if s[4]==2 else '')+s[1]) for s in sy]
            # from the first syllable off the tenor in the last twelve; the head of a phrase (incipit, re-intonation) apart
            off=[n for n in range(len(last)) if last[n].strip('´°')!=ten]
            off=[n for n in off if n>=len(last)-12 and not (n==0 and len(last)>4)]
            tail=' '.join(last[off[0]:]) if off else '(tenor)'
            q=sy[-1][0][-1:] if sy[-1][0] else ''; stop=re.search(r'[.,:;?!]',sy[-1][0][-3:]); 
            cls='%s %s→%s %s %s'%(cl,v,nv if nv!=v else '·',(stop[0] if stop else '-'),bar)
            tab[cls][tail].append((cur[0][3][10:],txt[-46:]))
    for cls in sorted(tab,key=lambda c:(c.split()[1],c)):
        n=sum(len(x) for x in tab[cls].values()); print('=====',cls,n)
        for t,L in sorted(tab[cls].items(),key=lambda x:-len(x[1])): print('  %3d  %-46s %s | %s'%(len(L),t,L[0][0],L[0][1]))
