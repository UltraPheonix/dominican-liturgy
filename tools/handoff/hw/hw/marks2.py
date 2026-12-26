import pickle,sys,difflib,re
sys.path.insert(0,'/tmp/qc/hw'); from plat import *
def join(P):   # join words broken at line ends
    out=[];i=0
    while i<len(P):
        w=P[i]
        if w[1].endswith('\xad') or re.search(r'[a-z]-$',w[1]):
            if i+1<len(P):
                n=P[i+1]; out.append((w[0]+n[0],w[1]+n[1],w[2],w[3],w[4],w[5],w[6])); i+=2; continue
        out.append(w); i+=1
    return out
if __name__=="__main__":
  for c in D:
      P=join(pickle.load(open('/tmp/qc/hw/marks_%s.pkl'%c,'rb'))); 
      # tokens that are only the mark itself: single letters C,S,G or rubbish
      Q=[]; pend=False
      for w in P:
          raw=re.sub(r'\W','',w[1]); single=(len(w[0])<=1 and w[1].strip() not in('a','e','o','A','E','O','0')) or w[1] in('►I*','►£<','*','£')
          if single:
              if w[6] or w[5] or raw in('C','S','G','c','s'): pend=raw or 'x'
              continue
          if not w[0]: continue
          Q.append([w[0],w[1],w[2],bool(w[5]) or pend,pend]); pend=False
      B=find(D[c][0]); T=[];mk=None
      for b in B:
          if b['t']!='T' or b.get('pp')=='title': continue
          for x in text(b['la']).split():
              if x.startswith('⟦'): mk=x[1]; continue
              if N(x): T.append([N(x),x,mk]); mk=None
      sm=difflib.SequenceMatcher(None,[t[0] for t in T],[q[0] for q in Q],autojunk=False); A={}
      for a,b,n in sm.get_matching_blocks():
          for k in range(n): A[a+k]=b+k
      no=[];ex=[];un=0;ok=0
      for i,t in enumerate(T):
          ctx=' '.join((x[2] and '⟨%s⟩ '%x[2] or '')+x[1] for x in T[max(0,i-3):i+4])
          if i not in A:
              if t[2]: un+=1; no.append(('?',ctx))
              continue
          q=Q[A[i]]
          if t[2] and q[3]: ok+=1; 
          elif t[2]: no.append((q[2],ctx))
          elif q[3]: ex.append((q[2],q[4],ctx))
          if t[2] in('C','S') and q[4] in('C','S') and t[2]!=q[4]: print('   OTHER LETTER',q[2],q[4],ctx)
      print('###',c,'words',len(T),'aligned',len(A),'marks seen on the page',ok,'| ours not seen',len(no),'| page only',len(ex))
      for x in no: print('   ours, page not seen:',x)
      for x in ex: print('   page, not ours:',x)
