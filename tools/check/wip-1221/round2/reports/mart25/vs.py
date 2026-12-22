from sheets import *; from vflags import vf
import pickle
ALLK=sorted(T,key=lambda k:(k<'12-23',k)); 
A=[f for k in ALLK if not '12-23'<=k<='12-30' for f in vf(k) if not(f['v'].lower()==f['a'].lower().strip('⟪⟫'))]
A.sort(key=lambda f:(f['k']<'12-23',f['k']))
pickle.dump(A,open('vf.pkl','wb')); print(len(A)); print(make(A,'vv'))
