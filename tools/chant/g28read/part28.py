import sys; sys.path[:0]=['/tmp/qc/g28','/tmp/qc/fl']; from al28 import *; M=M28()
def part(name,rx,key,clef,span=2):
    b=open('/tmp/wt-push2/gabc/op-g28-%s.gabc'%name,encoding='utf-8').read().partition('%%')[2]
    for m in re.finditer(rx,b,re.S):
        open('/tmp/qc/g28/v.gabc','w',encoding='utf-8').write('name:x;\n%%%%\n(%s) '%clef+m[0]); r=run('/tmp/qc/g28/v.gabc',key,M,span); B=r['b']; T=[t for t in r['T'] if t[0]=='n']
        print(name,round(r['q'],2),len(T),m[0][:26].replace('\n',' '),[B[max(0,t[2]-8):t[2]]+'['+B[t[2]]+']'+B[t[2]+1:t[2]+5] for i,t in enumerate(T) if r['R'][i] is None])
class S(dict):
    def __getitem__(s,k): return (3,k)
    def __contains__(s,k): return True
part('ky-IX-ite',r'I\(j.*?est\.\(c\)',(143,'*'),'c4'); part('ky-IX-ite',r'De\(j.*?as\.\(c\)',(143,'*'),'c4')
part('ky-VI-ite',r'I\(g\).*?est\.\(g\)',(136,'*'),'c4'); part('ky-VI-ite',r'De\(g\).*?as\.\(g\)',(136,'*'),'c4'); part('ky-VI-ite',r'Be\(g\).*?no\.\(g\)',(136,'*'),'c4')
part('ky-X-ite',r'I\(g.*?est\.\(d\)',(149,'*'),'c3'); part('ky-X-ite',r'De\(g.*?as\.\(d\)',(149,'*'),'c3')
part('ky-III-agnus',r'A\(d\)gnus.*?\(::\) A\(i',(129,'*'),'c4',1); part('ky-III-agnus',r'A\(ixdh.*?bis\.\(d\)',(129,'*'),'c4',1); part('ky-III-agnus',r'A\(d\)gnus\(f>\) De\(dce\)i,\(e\) \(;.*',(129,'*'),'c4',1)
part('ky-IV-kyrie',r'.+?\(::\)[^(]*',(129,'*'),'c4',2)
part('ky-VIII-kyrie',r'[^()]*\([^c].+?\(::\)[^(]*',(136,'*'),'c4',2)
part('pent0s-al2',r'Lo\(cd.*',(255,''),'c4'); part('pent0s-al2',r'Al\(dc.*?ia\.\(h\)',(255,''),'c4')
part('pent0s-al3',r'Fa\(h\).*',(257,''),'c4'); part('pent0s-al3',r'Al\(c\).*?ia\.\(g\)',(257,''),'c4')
part('pent0s-al4',r'Ve\(fg.*',(249,''),'f3'); part('pent0s-al4',r'Al\(ef.*?ia\.\(f\)',(249,''),'f3')
part('pent0s-al5',r'Al\(e\)le.*?ia\.\(e\)',(265,''),'c3'); part('pent0s-al5',r'\(e/fef.*',(265,''),'c3')
part('ky-V-kyrie',r'.+?\(::\)[^(]*',(130,'*'),'c4',2)
