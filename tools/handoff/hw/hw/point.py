"""the endings of the three voices on English words, as Joseph's Matthew has them (Processionarium O.P. 1913, pp. 435-440).
point(voice, kind, S, first, hint) -> {index: notes} for the syllables that leave the reciting note, or None
  S: the stress of each syllable; kind: 'med' | 'fin' | 'q' | 'toS' | 'toX'"""
def last(S,maxp,hi=None):
    n=len(S)
    for i in range(n-1,-1,-1):
        if S[i]:
            if n-1-i<=maxp: return i
            break
    return n-1
def prev(S,A):
    for i in range(A-1,-1,-1):
        if S[i]: return i
    return None
def point(v,kind,S,first=False,hint=None):
    n=len(S); N={}
    def put(i,x):
        if i>=0: N[i]=x
    if v=='c':
        if kind=='med':
            A=last(S,4); put(A-2,'g'); put(A-1,'f')
            for i in range(A,n): N[i]='h'
            return N,A
        if kind=='fin':
            A=last(S,3)
            if n-1-A==0 and n>=2 and S[n-2]: A=n-2                      # two stresses together: SAME WAY = gf ed
            elif n-1-A==0 and hint is not None and hint<n-1 and S[hint] and n-1-hint<=3: A=hint
            p=n-1-A
            if A>=2: put(A-2,'e'); put(A-1,'f')
            elif A==1: put(0,'hef')
            if p==0: put(A,'gxgvFED')
            elif p==1: put(A,'gxgf'); put(A+1,'ed')
            elif p==2: put(A,'gxgf'); put(A+1,'e'); put(A+2,'d')
            elif p==3: put(A,'gxg'); put(A+1,'f'); put(A+2,'e'); put(A+3,'d')
            else: put(A,'gxg'); put(A+1,'f'); put(A+2,'e'); [put(i,'d') for i in range(A+3,n)]
            return N,A
        if kind=='toS':
            A=last(S,3); p=n-1-A
            if p==0: put(A,'hd')
            else:
                put(A,'h'); [put(i,'d') for i in range(A+1,n)]
            if A>=1: put(A-1,'i')
            return N,A
        if kind=='toX':
            A=last(S,2); P=prev(S,A)
            if P is None and n-1-A>=1 and A>=1 or (P is None and n-1-A==2): 
                # "he SAID to them": the earlier note on SAID, the ending on "them"
                P,A=A,n-1
            p=n-1-A
            if P is None: P=max(0,A-1) if A>0 else None
            if P is not None:
                adj=(A-P==1); x=('g','gih') if adj else ('g','gi')
                put(P,('hgih' if adj else 'hgi') if (P==0) else ('gxgih' if adj else 'gxgi'))
            put(A,'gvFEgvFE' if p else 'gvFEgvFE ef')
            for i in range(A+1,n): put(i,'ef' if i==n-1 else 'e')
            return N,A
    if v=='x':
        if kind=='med':
            A=last(S,2); p=n-1-A; put(A-2,'d'); put(A-1,'e')
            if p==0: put(A,'gxfgf')
            else: put(A,'gxfg'); [put(i,'f') for i in range(A+1,n)]
            return N,A
        if kind=='fin':
            A=last(S,2); p=n-1-A; put(A-2,'f'); put(A-1,'gxg')
            if p==0: put(A,'fvEDC ed')
            else: put(A,'fvEDCe'); [put(i,'d') for i in range(A+1,n)]
            return N,A
        if kind=='q':
            A=last(S,2)
            if A==n-1: put(n-3,'b'); put(n-2,'d'); put(n-1,'ef')
            else:
                put(A-1,'b'); [put(i,'d') for i in range(A,n-1)]; put(n-1,'ef')
            return N,A
    if v=='s':
        if kind=='med':
            A=last(S,3); put(A-2,'h'); put(A-1,'g'); [put(i,'i') for i in range(A,n)]
            return N,A
        if kind=='fin':
            A=last(S,3)
            if n-1-A==0 and n>=4 and S[n-3] and not S[n-2]: A=n-3        # S u S: PRICE of BLOOD
            p=n-1-A; P=prev(S,A)
            if P is None and A>0: P=A-1 if A<2 else max(0,A-2)
            adj=P is not None and A-P==1
            if P is not None:
                put(P,'jh' if adj else 'j'); [put(i,'h') for i in range(P+1,A)]
            if p==0: put(A,'ivHGF')
            elif p==1: put(A,('ih')); put(A+1,'gf')
            elif p==2: put(A,'i'); put(A+1,'h'); put(A+2,'gf')
            else: put(A,'i'); [put(i,'h') for i in range(A+1,n-2)]; put(n-2,'g'); put(n-1,'f')
            return N,A
        if kind=='q':
            A=last(S,2); p=n-1-A; 
            put(A-2,'h'); put(A-1,'f')
            if A==1: put(0,'ihf' if False else 'ih'); 
            if p==0: put(A,'gji')
            else: [put(i,'g') for i in range(A,n-1)]; put(n-1,'ji')
            return N,A
