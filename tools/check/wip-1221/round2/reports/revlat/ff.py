"""ff.py OFFICE 'text' : where it stands (dates, hour, id)"""
import pickle,sys
I=pickle.load(open('/tmp/qc/out/revlat/w/idx.pkl','rb'))
def find(r,s):
    return [(d,h,i,t.count(s)) for d,H in sorted(I[r].items()) for h,rows in H.items() for i,t in rows if s in t]
if __name__=='__main__':
    for s in sys.argv[2:]:
        F=find(sys.argv[1],s); print(repr(s),len(F),[(x[0],x[1],x[2],x[3]) for x in F[:12]])
