# edit.py NAME 'old=>new' ... : exact replacements in newb/NAME.gabc
import sys
p='/tmp/qc/out/revproc/newb/%s.gabc'%sys.argv[1]; t=open(p,encoding='utf8').read()
for a in sys.argv[2:]:
    o,n=a.split('=>'); assert t.count(o)==1,(o,t.count(o)); t=t.replace(o,n)
open(p,'w',encoding='utf8').write(t); print(sys.argv[1],'ok')
