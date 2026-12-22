# bh.py PAGE:STAFF ... : bar strokes with extent (positions: 1 bottom line, 3, 5, 7 top line)
import os,sys; os.environ['BH']='1'
av=sys.argv[1:]; sys.argv=['x']
exec(open('ov.py').read().rsplit('run(sys.argv',1)[0])
for a in av:
    p,s=map(int,a.split(':')); g=page(p).astype(float); L=staves(g)[s]; hs,_=H.heads(g,L)
    print(a,[(int(x)//2,k) for x,k,w,v in hs if isinstance(k,str)])
